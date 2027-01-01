"""Native skill entry points backed by a single installed Three.js resource tree."""
from dataclasses import replace
from pathlib import Path

from ai_rules.domain.skill_metadata import parse_skill_metadata
from ai_rules.domain.models import Operation
from ai_rules.domain.statuses import ReconciliationAction, ReconciliationAssessment, TargetStatus
from ai_rules.hosts.invocation import invocation_body, invocation_paths
from ai_rules.release.family import FamilyPlan, exists


def entrypoint(guide):
    name = guide.parent.name
    text = guide.read_text(encoding="utf-8-sig")
    fields, errors = parse_skill_metadata(text, name)
    if errors or not name.startswith(("threejs-", "nixie-fx-")) or name == "threejs-skills":
        raise ValueError(f"Invalid Three.js method identity or metadata: {guide}")
    description = fields["description"]
    body = (
        f"---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n\n"
        f"Read [the {name} guide](../threejs-skills/skills/{name}/GUIDE.md) in full. "
        "Resolve all scripts, assets and references from the guide's directory. "
        "Use this method directly for the current request. For visual work, establish "
        "the target style and renderer first. Report the method used and observed checks. "
        "If the guide is missing or restricted, report it as unavailable and stop there.\n"
    )
    return body.encode("utf-8"), description


class ThreejsEntries(FamilyPlan):
    """Manage only the small sibling folders and commands. Setup owns the router itself."""
    family = "threejs-skills"

    def __init__(self, *args, command_hosts=(), **kwargs):
        self.command_hosts = command_hosts
        super().__init__(*args, **kwargs)

    def _collect(self):
        if self.remove:
            if self.inventory_path.exists() and self.inventory["artifacts"]:
                super()._collect()
            return
        for guide in sorted((self.bundle / "skills").glob("*/GUIDE.md")):
            body, description = entrypoint(guide)
            name = guide.parent.name
            for root in self.roots:
                if root.resolve() != self.root.resolve() and exists(root / name):
                    raise ValueError(f"Native member in another discovery root is preserved: {root / name}")
            self._artifact(self.root / name, body, name, "entrypoint")
            for host, selected in self.command_hosts:
                for path in invocation_paths(host, self.scope, name, self.project):
                    if not selected and str(path) not in self.inventory["artifacts"]:
                        continue
                    command = invocation_body(host, self.scope, name, self.project,
                                              description_text=description)
                    self._artifact(path, command.encode("utf-8"), name, "invocation")
        for path in self.inventory["artifacts"]:
            if Path(path) not in self.desired:
                raise ValueError(f"Missing previously installed Three.js entry, preserved: {path}")


def plan_entries(target, bundle, adapters, hosts, args):
    adapter = adapters[target.host_id]
    root = adapter.skill_target(target.scope, args.project_root)
    # Hosts sharing .agents/skills must plan the same set of command files.
    command_hosts = [(other, other.id in hosts) for other in adapters.values()
                     if other.skill_target(target.scope, args.project_root) == root]
    try:
        entries = ThreejsEntries(bundle, root, args.state_dir, adapter=adapter,
                                 scope=target.scope, project_root=args.project_root,
                                 command_hosts=command_hosts)
    except (ValueError, OSError) as exc:
        return replace(target, action=ReconciliationAction.BLOCK, status=TargetStatus.BLOCKED,
                       reason=str(exc), operations=())
    args._threejs_entries[target.host_id] = entries
    if not entries.changed or target.action != ReconciliationAction.NO_OP:
        return target
    reason = "Register missing Three.js specialist entry points"
    action = ReconciliationAction.RECONFIGURE
    operation = Operation(kind="register_skill_invocation", capability_id=target.capability_id,
                          host_id=target.host_id, scope=target.scope, action=action,
                          target=str(root), source="installed-skill", reason=reason, reversible=True)
    return replace(target, action=action, status=TargetStatus.PLANNED, reason=reason,
                   assessment=ReconciliationAssessment.RECONFIGURE_REQUIRED, operations=(operation,))
