"""Metadata shared by package checks and native skill registration."""

import re

FIELD = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):[ \t]+(.+)$")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def valid_skill_name(name: str) -> bool:
    return 1 <= len(name) <= 64 and NAME.fullmatch(name) is not None


def parse_skill_metadata(body: str, expected_name: str) -> tuple[dict[str, str], list[str]]:
    """Check the installed name and the two fields supported by every first-party skill."""
    if not body.startswith("---\n"):
        return {}, [f"{expected_name}: missing YAML frontmatter"]
    frontmatter, end, _ = body.partition("\n---\n")
    if not end:
        return {}, [f"{expected_name}: unterminated YAML frontmatter"]

    errors = []
    fields = {}
    for line in frontmatter.splitlines()[1:]:
        match = FIELD.fullmatch(line)
        if not match or match[1] in fields:
            errors.append(f"{expected_name}: invalid or duplicate frontmatter field: {line}")
            continue
        if match[1] not in {"name", "description"}:
            errors.append(f"{expected_name}: unexpected frontmatter field: {match[1]}")
            continue
        # Runtime packages use plain scalar YAML only. Reject syntax this
        # dependency-free parser cannot validate instead of accepting it.
        value = match[2].strip()
        if (value.startswith(("[", "{", "'", '"', "|", ">", "&", "*", "!", "#"))
                or ": " in value or "\t" in value or " #" in value
                or value.lower() in ("null", "~", "true", "false", "yes", "no", "on", "off")
                or re.fullmatch(r"[+-]?(?:[0-9][0-9._eE+-]*|\.(?:inf|nan))", value, re.I)):
            errors.append(f"{expected_name}: unsupported frontmatter scalar: {line}")
            continue
        fields[match[1]] = value
    if fields.get("name") != expected_name:
        errors.append(f"{expected_name}: wrong or missing name")
    name = fields.get("name", "")
    if not valid_skill_name(name):
        errors.append(f"{expected_name}: invalid portable name (1-64 lowercase alphanumeric/hyphens)")
    if not fields.get("description"):
        errors.append(f"{expected_name}: missing description")
    elif len(fields["description"]) > 1024:
        errors.append(f"{expected_name}: description exceeds 1024 characters")
    return fields, errors
