# Guard hook for destructive and publishing Git commands

A Claude Code `PreToolUse` hook that stops shell commands which push, hard-reset, clean
untracked files, force-delete branches or throw away local changes, before they run. Install it
only when the user asks for a guard, and only at the scope they name (default: this project).
It is a second line of defence: the agent still checks authority for every command.

## What it decides

| Command shape | Verdict |
| --- | --- |
| `git push` in any form, including `--force-with-lease` and `git -C <dir> push` | block |
| `git reset --hard`, `git reset --merge`, `git clean` with `-f` in any flag group | block |
| `git branch -D`, `--delete --force`, `-f`, `-M`; `git worktree remove --force` | block |
| `git checkout .`, `git checkout HEAD -- .`, `git restore .`; `checkout`/`switch` with `-f` | block |
| `git stash drop`/`clear`, `reflog expire`, `gc --prune`, `update-ref`, `filter-branch` | block |
| `--no-verify` (and `commit -n`); setting an `alias.*` or `core.hooksPath` | block |
| `gh pr merge`, `glab mr merge`, `gh repo sync`, a release, `gh api` with a write method, `glab mr create --push` | block |
| Any of these after `&&`, `;`, `|`, `then`, `do`, `!`, in `( )`, `{ }`, `$( )`, backticks or a heredoc fed to a shell, or behind `sudo`, `env`, `timeout`, `xargs`, `rtk`, `eval`, `iex`, `bash -lc`, `pwsh -Command`, `cmd /c` | block |
| A command line that mentions git and cannot be parsed; hook input that is not JSON or has no command | block |
| The same words as data: a commit message, a quoted string, a heredoc written to a file, a PowerShell here-string | allow |
| Everyday commands: `status`, `diff`, `log`, `commit`, `add`, `fetch`, `branch -d`, `checkout -b`, `restore --staged .`, `clean -n`, `worktree remove`, `gh pr view`, `gh pr create` | allow |

## Install (project scope)

1. Check the interpreter: run `python --version`, then `python3 --version` if the first fails. Use
   the name that prints a version 3.8 or later. If neither works, stop and tell the user the guard
   needs Python; do not fall back to a script that depends on `jq`.
2. Write the block below to `.claude/hooks/git_guard.py` in the project root.
3. Merge this entry into `.claude/settings.json` (create the file if it is missing). Keep every
   existing key: append to an existing `hooks.PreToolUse` list instead of replacing it, and leave
   `permissions` and other hook events as they are.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/git_guard.py\""
          }
        ]
      }
    ]
  }
}
```

   Replace `python` with the interpreter name from step 1. For the user's global scope, only when
   they ask for it, the same entry goes in `~/.claude/settings.json` with the script at
   `~/.claude/hooks/git_guard.py` and the command `python "$HOME/.claude/hooks/git_guard.py"`.
4. Verify by running it (next section). Commit the two files only when the user asks.

```python git-guard-hook
#!/usr/bin/env python3
"""Claude Code PreToolUse guard: block destructive or publishing git commands.

Exit 2 blocks the tool call and shows the reason to the agent; exit 0 lets it run. Input that
cannot be read, and a git command that cannot be parsed, are blocked (fail closed).
"""
import json
import re
import sys

SHELL_TOOLS = {"Bash", "PowerShell"}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh"}
POWERSHELLS = {"pwsh", "powershell"}
FORGES = {"gh", "glab"}
EVALS = {"eval", "iex", "invoke-expression"}
LAUNCHERS = {"start-process", "saps"}
KEYWORDS = {"if", "then", "elif", "else", "do", "while", "until", "!", "{", "}", "time"}
WRAPPERS = {"sudo", "doas", "env", "command", "builtin", "exec", "nohup", "nice", "timeout",
            "stdbuf", "xargs", "winpty", "rtk"}
RUNNERS = {"git", "cmd"} | EVALS | SHELLS | POWERSHELLS | FORGES
GIT_VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env"}
ALL_PATHS = {".", "./", ":/", ":/*", "*"}
MENTIONS = re.compile(r"\b(git|gh|glab)\b")
ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")


def block(reason):
    print(f"BLOCKED by the git guard hook: {reason}. Ask the user to run this command "
          "themselves, or to approve it in words for this task.", file=sys.stderr)
    sys.exit(2)


class Reader:
    """Split a shell command line into simple commands, substitutions and groups included."""

    def __init__(self, text, powershell=False):
        self.text, self.at = text.replace("\r\n", "\n"), 0
        self.powershell, self.escape = powershell, "`" if powershell else "\\"
        self.commands = []   # (words, bodies of the heredocs fed to the command)
        self.pending = []    # heredocs whose body starts after the next newline

    def until(self, mark):
        end = self.text.find(mark, self.at)
        if end < 0:
            raise ValueError(f"unterminated {mark}")
        part, self.at = self.text[self.at:end], end + len(mark)
        return part

    def substitution(self):
        """Read $(...) or `...` at the cursor; return False when there is none."""
        if self.text.startswith("$(", self.at):
            self.at += 2
            self.read(")")
            return True
        if self.escape == "\\" and self.text.startswith("`", self.at):
            self.at += 1
            self.nested(self.until("`"))
            return True
        return False

    def nested(self, text):
        inner = Reader(text)
        inner.read()
        self.commands += inner.commands

    def quoted(self, stop):
        """Read double-quoted text (or a heredoc body when stop is None)."""
        out = ""
        while self.at < len(self.text):
            char = self.text[self.at]
            if char == stop:
                self.at += 1
                return out
            if char == self.escape:
                out += self.text[self.at + 1:self.at + 2]
                self.at += 2
            elif self.substitution():
                out += "$()"
            else:
                out += char
                self.at += 1
        if stop:
            raise ValueError("unterminated quote")
        return out

    def expand(self, body):
        """Check the substitutions inside a heredoc or here-string body."""
        inner = Reader(body, self.powershell)
        inner.quoted(None)
        self.commands += inner.commands

    def heredocs(self):
        for mark, literal, bodies in self.pending:
            lines = []
            while self.at < len(self.text):
                end = self.text.find("\n", self.at)
                end = len(self.text) if end < 0 else end
                line, self.at = self.text[self.at:end], end + 1
                if line.strip() == mark:
                    break
                lines.append(line)
            body = "\n".join(lines)
            bodies.append(body)
            if not literal:
                self.expand(body)
        self.pending = []

    def read(self, stop=None):
        words, bodies, word = [], [], None
        text = self.text

        def end_word():
            nonlocal word
            if word is not None:
                words.append(word)
            word = None

        def end_command():
            nonlocal words, bodies
            end_word()
            if words:
                self.commands.append((words, bodies))
            words, bodies = [], []

        while self.at < len(text):
            char = text[self.at]
            if char == self.escape:
                if text[self.at + 1:self.at + 2] != "\n":
                    word = (word or "") + text[self.at + 1:self.at + 2]
                self.at += 2
            elif self.powershell and re.match(r"@['\"]\s*\n", text[self.at:]):
                quote, self.at = text[self.at + 1], text.index("\n", self.at)
                body = self.until("\n" + quote + "@")
                if quote == '"':
                    self.expand(body)
                word = (word or "") + body
            elif char == "'":
                self.at += 1
                word = (word or "") + self.until("'")
            elif char == '"':
                self.at += 1
                word = (word or "") + self.quoted('"')
            elif char in "$`" and self.substitution():
                word = (word or "") + "$()"
            elif char == "#" and word is None:
                end = text.find("\n", self.at)
                self.at = len(text) if end < 0 else end
            elif text.startswith("<<<", self.at):
                end_word()
                words.append("<<<")
                self.at += 3
            elif re.match(r"<<-?\s*['\"\\]?[\w.-]+", text[self.at:]):
                end_word()
                found = re.match(r"<<-?\s*(['\"\\]?)([\w.-]+)['\"]?", text[self.at:])
                self.pending.append((found.group(2), bool(found.group(1)), bodies))
                self.at += found.end()
            elif char == "\n":
                end_command()
                self.at += 1
                self.heredocs()
            elif char in ";&|":
                end_command()
                self.at += 1
            elif char == "(":
                end_command()
                self.at += 1
                self.read(")")
            elif char == ")":
                end_command()
                self.at += 1
                if stop:
                    return
            elif char.isspace() or char in "<>":
                end_word()
                self.at += 1
            else:
                word = (word or "") + char
                self.at += 1
        end_command()
        if stop:
            raise ValueError("unterminated substitution")


def short_flags(args):
    return "".join(a[1:] for a in args if a.startswith("-") and not a.startswith("--"))


def skips_hooks(args):
    """True for --no-verify, or -n among commit's short options before a value option."""
    for arg in args:
        if arg == "--no-verify" or re.match(r"-[^-mFCctuS]*n", arg):
            return True
    return False


def git_reason(args):
    """Return why a git argument list is dangerous, or None when it may run."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        setting = args[i + 1].lower() if args[i] == "-c" and i + 1 < len(args) else ""
        if setting.startswith(("alias.", "core.hookspath")):
            return "a one-off alias or hook path hides what runs"
        i += 2 if args[i] in GIT_VALUE_OPTIONS else 1
    if i >= len(args):
        return None
    sub, rest = args[i], args[i + 1:]
    flags, short = set(rest), short_flags(rest)
    if sub == "push":
        return "push publishes commits"
    if "--no-verify" in flags or (sub == "commit" and skips_hooks(rest)):
        return "--no-verify skips the project's hooks"
    if sub == "reset" and flags & {"--hard", "--merge"}:
        return "reset --hard discards work"
    if sub == "clean" and ("--force" in flags or "f" in short):
        return "clean -f deletes untracked files"
    if sub == "branch" and ("--force" in flags or set("DfMC") & set(short)):
        return "forcing a branch deletion or move"
    if sub == "worktree" and rest[:1] == ["remove"] and ("--force" in flags or "f" in short):
        return "forcing a worktree removal deletes files that exist only there"
    if sub in ("checkout", "restore") and flags & ALL_PATHS:
        if not (sub == "restore" and "--staged" in flags and "--worktree" not in flags):
            return "discarding all local changes"
    if sub in ("checkout", "switch") and flags & {"-f", "--force", "--discard-changes"}:
        return "discarding local changes"
    if sub == "stash" and rest[:1] in (["drop"], ["clear"]):
        return "dropping stashed work"
    if sub in ("update-ref", "filter-branch", "filter-repo"):
        return f"{sub} rewrites history"
    if (sub == "reflog" and rest[:1] in (["expire"], ["delete"])) or (
            sub == "gc" and any(a.startswith("--prune") for a in rest)):
        return "removing the only way back to lost commits"
    if sub == "config":
        names = [n for n, a in enumerate(rest) if a.lower().startswith(("alias.", "core.hookspath"))]
        if names and names[0] + 1 < len(rest):
            return "an alias or hook path set here would get past this guard"
    return None


def forge_reason(tool, args):
    """Return why a gh or glab call publishes or deletes, or None."""
    plain, i = [], 0
    while i < len(args):
        if args[i] in ("-R", "--repo"):
            i += 1
        elif not args[i].startswith("-"):
            plain.append(args[i])
        i += 1
    pair = tuple(plain[:2])
    if pair in {("pr", "merge"), ("mr", "merge"), ("mr", "accept")}:
        return "merging publishes commits"
    if pair in {("repo", "sync"), ("repo", "delete"), ("release", "create"), ("release", "delete")}:
        return f"{tool} {' '.join(pair)} changes the remote"
    if tool == "glab" and pair == ("mr", "create") and {"--push", "--fill", "-f"} & set(args):
        return "glab pushes the branch here"
    if plain[:1] == ["api"]:
        joined = " ".join(args)
        method = re.search(r"(?:^|\s)(?:-X|--method)[ =]?(\w+)", joined)
        writes = method.group(1).upper() != "GET" if method else any(
            re.match(r"(-f|-F|--field|--raw-field|--input)", a) for a in args)
        if "graphql" in plain[1:2]:
            writes = "mutation" in joined
        if writes:
            return "an API call that writes to the remote"
    return None


def name_of(word):
    return re.sub(r"\.exe$", "", word.replace("\\", "/").rsplit("/", 1)[-1].lower())


def unwrap(words):
    """Drop shell keywords, assignments and wrappers in front of the real command."""
    i, wrapped = 0, False
    while i < len(words):
        word = words[i]
        if word.startswith("$") and words[i + 1:i + 2] == ["="]:
            i += 1
        elif name_of(word) in WRAPPERS:
            wrapped = True
        elif not (word in KEYWORDS or ASSIGNMENT.match(word)):
            if not wrapped or name_of(word) in RUNNERS:
                break
            after_option = words[i - 1].startswith("-")
            if not (word.startswith("-") or after_option or re.fullmatch(r"[\d.]+[smhd]?", word)
                    or word in ("proxy", "bypass")):
                break
        i += 1
    return words[i:]


def check(command, powershell=False, depth=0):
    if depth > 5:
        block("shell nesting is too deep to check")
    reader = Reader(command, powershell)
    try:
        reader.read()
    except ValueError:
        if MENTIONS.search(command):
            block("a command that mentions git could not be parsed")
        return
    for words, bodies in reader.commands:
        words = unwrap(words)
        if not words:
            continue
        head, rest = name_of(words[0]), words[1:]
        reason = None
        if head in EVALS:
            check(" ".join(rest), powershell, depth + 1)
        elif head in LAUNCHERS:
            check(" ".join(a for a in rest if not a.startswith("-")), powershell, depth + 1)
        elif head in SHELLS:
            scripts = bodies + [rest[i + 1] for i, a in enumerate(rest[:-1])
                                if a == "<<<" or re.fullmatch(r"-[A-Za-z]*c", a)]
            for script in scripts:
                check(script, False, depth + 1)
        elif head in POWERSHELLS:
            lower = [a.lower() for a in rest]
            if {"-e", "-ec", "-enc", "-encodedcommand"} & set(lower):
                reason = "an encoded command cannot be checked"
            for i, word in enumerate(lower):
                if word in ("-c", "-command"):
                    check(" ".join(rest[i + 1:]), True, depth + 1)
                    break
        elif head == "cmd":
            check(" ".join(a for a in rest if not a.startswith("/")), False, depth + 1)
        elif head == "git":
            reason = git_reason(rest)
        elif head in FORGES:
            reason = forge_reason(head, rest)
        if reason:
            block(f"{reason} ({' '.join(words)[:160]})")


def main():
    try:
        data = json.loads(sys.stdin.read())
    except (ValueError, UnicodeDecodeError):
        block("the hook input is not JSON")
    if not isinstance(data, dict) or not isinstance(data.get("tool_name"), str):
        block("the hook input has no tool name")
    if data["tool_name"] not in SHELL_TOOLS:
        sys.exit(0)
    tool_input = data.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str):
        block("the hook input has no command")
    check(command, data["tool_name"] == "PowerShell")
    sys.exit(0)


if __name__ == "__main__":
    main()
```

## Verify by running it

From the project root, feed it payloads and read the exit code (2 blocks, 0 allows). In Bash:

```bash
for c in "git push origin main" "git -C . push" "echo ok && git push" "git reset --hard" \
         "git clean -fd" "git branch -D old" "git checkout ." "git restore ." \
         "(git push)" "timeout 9 git push" "gh pr merge 5" "git worktree remove -f x" \
         "git status" "git commit -m save" "git branch -d done"; do
  printf '{"tool_name":"Bash","tool_input":{"command":"%s"}}' "$c" \
    | python .claude/hooks/git_guard.py 2>/dev/null; echo "$? $c"
done
echo 'not json {' | python .claude/hooks/git_guard.py 2>/dev/null; echo "$? malformed"
```

Expected: `2` for the first twelve lines and for `malformed`, `0` for `git status`, `git commit`
and `git branch -d`. Put the observed table in the reply. A row that differs means the guard is
not ready: fix it before reporting it installed.

## What it cannot catch

- Scripts, Makefile targets and Git aliases that already exist and run git internally; text piped
  into a shell (`echo ... | bash`); `find -exec`.
- Tools other than Bash and PowerShell (an MCP server that pushes), and commands a user runs
  outside Claude Code.
- A user or project setting that disables hooks.

Say these limits in the reply. The barrier an agent cannot talk its way past is on the server:
recommend branch protection (or a protected branch rule) for the branches that matter. Permission
deny rules (`"deny": ["Bash(git push:*)"]`) can sit beside the hook as a second layer; they match
command prefixes only, so they are not a replacement for it.
