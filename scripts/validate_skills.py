"""Validate skill packages in a checkout and their review-only evaluation cases."""

import argparse
import json
import re
import sys
import gzip
from pathlib import Path, PurePosixPath
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ai_rules.domain.skill_metadata import parse_skill_metadata, valid_skill_name

RUNTIME_SKILLS = ("andino-workflow", "ai-codebase-rescue", "skripsi-skill", "focus", "search-first", "council", "natural-writing")
EVAL_SKILLS = RUNTIME_SKILLS
FAMILIES = ('andino-workflow', 'threejs-skills')
LINK = re.compile(r"(?<!!)\[[^]]*\]\(([^)]+)\)")


def threejs_names(inventory):
    return frozenset({'threejs-skills'} | {item['name'] for item in inventory['skills']})


THREEJS_INVENTORY = 'src/ai_rules/verification/data/threejs_inventory.json'
THREEJS_SKILLS = threejs_names(json.loads((ROOT / THREEJS_INVENTORY).read_text(encoding='utf-8')))
BINARY_SUFFIXES = {'.png', '.jpg', '.webp', '.bin', '.exr', '.glb', '.wasm', '.gz'}
THREEJS_SUFFIXES = BINARY_SUFFIXES | {'.md', '.ts', '.js', '.mjs', '.cjs', '.py', '.sh', '.swift',
    '.json', '.yaml', '.txt', '.glsl', '.wgsl', '.frag', '.vert', '.html', '.css'}


def binary_error(name, data):
    suffix = PurePosixPath(name).suffix.lower()
    signatures = {'.png': b'\x89PNG\r\n\x1a\n', '.jpg': b'\xff\xd8\xff',
                  '.exr': b'\x76\x2f\x31\x01', '.wasm': b'\x00asm\x01\x00\x00\x00',
                  '.glb': b'glTF\x02\x00\x00\x00', '.gz': b'\x1f\x8b'}
    if not data:
        return 'empty binary resource'
    if suffix in signatures and not data.startswith(signatures[suffix]):
        return 'invalid binary signature'
    if suffix == '.glb' and (len(data) < 12 or int.from_bytes(data[8:12], 'little') != len(data)):
        return 'invalid GLB length'
    if suffix == '.webp' and (data[:4] != b'RIFF' or data[8:12] != b'WEBP'):
        return 'invalid WebP signature'
    if suffix == '.gz':
        try:
            gzip.decompress(data)
        except (OSError, EOFError):
            return 'invalid gzip data'
    return None


def markdown_prose(text):
    """Exclude fenced examples whose displayed links belong to a template."""
    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line.rstrip('\r\n'))
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return ''.join(lines)


def package_files(files, expected_name, modes=None, *, threejs_skills=THREEJS_SKILLS):
    errors = []
    threejs = expected_name in threejs_skills
    files = dict(files)
    if expected_name == 'threejs-skills':
        for member in sorted(threejs_skills - {'threejs-skills'}):
            prefix = f'skills/{member}/'
            child = {p[len(prefix):]: value for p, value in files.items() if p.startswith(prefix)}
            child_modes = {p[len(prefix):]: value for p, value in (modes or {}).items() if p.startswith(prefix)}
            guide = child.pop('GUIDE.md', None)
            if guide is None:
                errors.append(f'{member}: missing internal GUIDE.md')
            else:
                child['SKILL.md'] = guide
                child_modes['SKILL.md'] = child_modes.pop('GUIDE.md', '100644')
                # Validate member metadata and support paths with its local guide identity.
                child = {p: v.replace('](GUIDE.md)', '](SKILL.md)') if isinstance(v, str) else v for p, v in child.items()}
                errors.extend(package_files(child, member, child_modes, threejs_skills=threejs_skills))
    if expected_name in FAMILIES:
        # Codex lists every SKILL.md below a skills folder; setup creates the native one.
        errors.extend(f'{expected_name}: nested native SKILL.md is forbidden: {name}'
                      for name in files if name.endswith('/SKILL.md'))
    for name, content in files.items():
        if PurePosixPath(name).suffix.lower() in BINARY_SUFFIXES:
            if not isinstance(content, bytes):
                errors.append(f'{expected_name}:{name}: binary resource must be bytes')
            elif problem := binary_error(name, content):
                errors.append(f'{expected_name}:{name}: {problem}')
        elif isinstance(content, bytes):
            try:
                files[name] = content.decode('utf-8').replace('\r\n', '\n')
            except UnicodeDecodeError:
                errors.append(f'{expected_name}:{name}: invalid UTF-8 text')
                files[name] = ''
    member = expected_name in threejs_skills - {'threejs-skills'}
    if member and 'README.md' in files:
        errors.append(f'{expected_name}: a family member has no README; describe it in GUIDE.md')
    elif not member and "README.md" not in files:
        errors.append(f"{expected_name}: missing README.md")
    if expected_name == 'andino-workflow':
        folded = [name.casefold() for name in files]
        if len(folded) != len(set(folded)):
            errors.append('andino-workflow: case-insensitive runtime path collision')
    for name in files:
        portable_path = "\\" not in name and all(
            part and not part.startswith(".") for part in name.split("/")
        )
        allowed = portable_path and (name in ("README.md", "SKILL.md") or (
            name.startswith("references/") and name.endswith(".md")
        ) or (
            expected_name == "skripsi-skill"
            and name.startswith("assets/") and name.endswith(".md")
        ) or (
            # Only Natural Writing ships this standalone checker.
            expected_name == "natural-writing" and name == "scripts/check.py"
        ))
        if expected_name == 'andino-workflow':
            parts = name.split('/')
            safe = '\\' not in name and ':' not in name and all(
                part and not part.startswith('.') and not part.endswith((' ', '.'))
                and not any(ord(char) < 32 or char in '<>"|?*' for char in part)
                and not re.match(r'^(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)', part, re.I)
                for part in parts)
            method_resource = (len(parts) >= 3 and parts[0] == 'skills'
                               and valid_skill_name(parts[1])
                               and (parts[2:] == ['GUIDE.md'] or
                                    len(parts) >= 4 and parts[2] in {'references', 'resources', 'templates', 'examples'}
                                    and name.endswith('.md')))
            metadata = name == 'references/portfolio.json'
            workflow_resource = (name.startswith(('references/project-setup/',
                                                  'references/workflow-advice/'))
                                 and name.endswith('.md'))
            delegation_helper = (parts[:3] == ['skills', 'delegation', 'scripts']
                                 and len(parts) == 4 and parts[3] in {
                                     'delegation-workspace', 'delegation_workspace.py',
                                     'task-brief', 'task_brief.py',
                                     'review-package', 'review_package.py',
                                 })
            tickets_helper = (parts[:3] == ['skills', 'writing-tickets', 'scripts']
                              and len(parts) == 4
                              and parts[3] in {'ticket-graph', 'ticket_graph.py'})
            allowed = safe and (allowed or bool(method_resource) or metadata
                                or workflow_resource or delegation_helper
                                or tickets_helper)
            if parts[0] == 'references' and (parts[-1].casefold() == 'skill.md' or
                    len(parts) > 2 and parts[1] not in {'project-setup', 'workflow-advice'}):
                allowed = False
            if safe and len(parts) == 3 and parts[0] == 'skills' and parts[2] == 'GUIDE.md':
                member_name = f'andino-{parts[1]}'
                _, problems = parse_skill_metadata(files[name], member_name)
                errors.extend(problems)
        if threejs:
            scaffold_ignore = name == 'assets/threejs-vite-game/.gitignore'
            safe = '\\' not in name and ':' not in name and all(
                part and not part.startswith('.') and not part.endswith((' ', '.'))
                and not re.match(r'^(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)', part, re.I)
                for part in name.split('/'))
            allowed = allowed or scaffold_ignore or (
                safe and name.startswith(('references/', 'assets/', 'scripts/', 'examples/'))
                and PurePosixPath(name).suffix.lower() in THREEJS_SUFFIXES)
        if expected_name == 'threejs-skills' and name.startswith('skills/'):
            parts = name.split('/')
            # Member validators above enforce path, extension and resource safety.
            allowed = len(parts) > 2 and parts[1] in threejs_skills - {'threejs-skills'}
        if not allowed:
            errors.append(f"{expected_name}: unexpected runtime file: {name}")
        if modes and modes.get(name, "100644") not in ("100644", "100755"):
            errors.append(f"{expected_name}: non-regular runtime file: {name}")
    if "SKILL.md" not in files:
        return errors + [f"{expected_name}: missing SKILL.md"]
    _, problems = parse_skill_metadata(files["SKILL.md"], expected_name)
    errors.extend(problems)
    for name, content in files.items():
        if not name.endswith(".md"):
            continue
        prose = markdown_prose(content)
        links = re.findall(r'!?\[[^]]*\]\(([^)]+)\)', prose) if threejs or expected_name == 'andino-workflow' else LINK.findall(prose)
        for raw in links:
            target = unquote(raw.split("#", 1)[0].strip().split(" ", 1)[0])
            if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            if target.startswith('/') or '\\' in target:
                errors.append(f'{expected_name}:{name}: unsafe link: {raw}')
                continue
            resolved = PurePosixPath(name).parent.joinpath(target)
            parts = []
            for part in resolved.parts:
                if part == "..":
                    if parts:
                        parts.pop()
                    else:
                        errors.append(f"{expected_name}:{name}: link escapes package: {raw}")
                        break
                elif part != ".":
                    parts.append(part)
            else:
                if "/".join(parts) not in files:
                    errors.append(f"{expected_name}:{name}: broken link: {raw}")
                elif (expected_name == 'andino-workflow' and parts[:1] == ['skills']
                      and parts == [*name.split('/')[:2], 'GUIDE.md']):
                    errors.append(f"{expected_name}:{name}: {raw} breaks in the installed skill, "
                                  "where GUIDE.md is named SKILL.md; refer to the skill in words")
    return errors


FOCUS_HEADINGS = ("## Activation and priority", "## Load the bundled language references",
                  "## Why the shape matters", "## Length budget", "## What to cut",
                  "## Shape rules", "## Honest verdicts", "## When to break the shape", "## Pre-send check")
FOCUS_MAX_WORDS = 2500
FOCUS_MIN_PAIRS = 8


def focus_contract(files):
    """Static shape contract for Focus: sections, size, paired examples, loading rule."""
    text = files.get("SKILL.md", "").replace("\r\n", "\n")
    parts = text.split("---", 2)
    body = parts[2] if text.startswith("---") and len(parts) == 3 else text
    errors = [f"focus: missing section {heading}" for heading in FOCUS_HEADINGS
              if not re.search(rf"^{re.escape(heading)}$", body, re.M)]
    words = len(body.split())
    if words > FOCUS_MAX_WORDS:
        errors.append(f"focus: SKILL.md body has {words} words (max {FOCUS_MAX_WORDS})")
    bad = len(re.findall(r"^\s*(?:[-*]\s*)?Bad:", body, re.M))
    good = len(re.findall(r"^\s*(?:[-*]\s*)?Good:", body, re.M))
    if bad < FOCUS_MIN_PAIRS or bad != good:
        errors.append(f"focus: expected at least {FOCUS_MIN_PAIRS} paired Bad/Good examples, found {bad}/{good}")
    if "read only the file for the" not in " ".join(body.split()):
        errors.append("focus: per-language reference loading rule missing")
    if "Restate state on multi-step work" not in body:
        errors.append("focus: restate-state rule missing")
    if any("ADHD" in line and "i-have-adhd" not in line for line in body.splitlines()):
        errors.append("focus: diagnosis wording outside the provenance line")
    return errors


def directory_files(root):
    files, modes = {}, {}
    if not root.is_dir():
        raise ValueError(f"missing package directory: {root}")
    def visit(directory):
        for path in directory.iterdir():
            # Python bytecode caches are gitignored and never committed or installed.
            if path == root / ".git" or path.name == "__pycache__" or path.suffix in (".pyc", ".pyo"):
                continue
            name = path.relative_to(root).as_posix()
            if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
                files[name], modes[name] = "", "120000"
            elif path.is_dir():
                visit(path)
            elif path.is_file():
                data = path.read_bytes()
                try:
                    content = data if path.suffix.lower() in BINARY_SUFFIXES else data.decode('utf-8').replace('\r\n', '\n')
                except UnicodeDecodeError:
                    content = data
                files[name], modes[name] = content, "100644"
            else:
                files[name], modes[name] = "", "unsupported"
    visit(root)
    return files, modes


def eval_cases(skill):
    path = ROOT / "evals" / f"{skill}.json"
    errors = []
    try:
        cases = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: {exc}"]
    if not isinstance(cases, list) or not cases:
        return [f"{path}: expected nonempty array"]
    ids = set()
    types = set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            errors.append(f"{path}:{index}: expected object")
            continue
        for key in ("id", "kind", "prompt", "expected", "forbidden"):
            if not isinstance(case.get(key), str) or not case[key].strip():
                errors.append(f"{path}:{index}: missing {key}")
        if isinstance(case.get("id"), str):
            if case["id"] in ids:
                errors.append(f"{path}:{index}: duplicate id")
            ids.add(case["id"])
        if isinstance(case.get("kind"), str):
            types.add(case["kind"])
        if case.get("kind") not in ("behavior", "negative-trigger"):
            errors.append(f"{path}:{index}: invalid kind")
    if not {"behavior", "negative-trigger"}.issubset(types):
        errors.append(f"{path}: both behavior and negative-trigger cases required")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=ROOT / "skills",
                        help="folder holding one directory per skill (default: skills/ in this checkout)")
    args = parser.parse_args()
    errors = []
    try:
        all_files, all_modes = directory_files(args.skills_dir / "threejs-skills")
        errors.extend(package_files(all_files, "threejs-skills", all_modes))
    except (ValueError, OSError) as exc:
        errors.append(str(exc))
    for skill in RUNTIME_SKILLS:
        try:
            files, modes = directory_files(args.skills_dir / skill)
            errors.extend(package_files(files, skill, modes))
            if skill == "focus":
                errors.extend(focus_contract(files))
        except (ValueError, OSError) as exc:
            errors.append(str(exc))
    for skill in EVAL_SKILLS:
        errors.extend(eval_cases(skill))
    if errors:
        print("FAIL: " + "\nFAIL: ".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(RUNTIME_SKILLS)} skill packages, metadata, relative links, and {len(EVAL_SKILLS)} eval schemas")
    print("Live behavioral evaluation: NOT VERIFIED")
    print(f"PASS: one Three.js router with {len(THREEJS_SKILLS)-1} specialist guides")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
