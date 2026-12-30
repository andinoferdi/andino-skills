"""Agent defaults (Layer 1): a managed working-defaults block in host instruction files."""
from .core import (
    END,
    LANGUAGES,
    START,
    STATE_FILE,
    DefaultsResult,
    DefaultsTarget,
    check,
    detect_mcp_servers,
    detect_skills,
    expand,
    format_result,
    missing_blocks,
    plan_targets,
    read_state,
    reconcile,
    remove,
    render_block,
)
from .text import DOMAIN_MAP, MCP_NOTES, MEMBER_MAP

__all__ = [
    "DOMAIN_MAP", "END", "LANGUAGES", "MCP_NOTES", "MEMBER_MAP", "START", "STATE_FILE", "DefaultsResult",
    "DefaultsTarget", "check", "detect_mcp_servers", "detect_skills", "expand", "format_result", "missing_blocks",
    "plan_targets", "read_state", "reconcile", "remove", "render_block",
]
