#!/usr/bin/env python3
"""Print a self-contained chat document generated from the canonical skill files."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAT_FILES = (
    "SKILL.md",
    "references/brief-quality-rules.md",
    "references/brief-schema.md",
    "references/change-request-protocol.md",
    "references/process-principles.md",
    "references/question-flow.md",
    "references/requirements.md",
)


def render():
    paths = [ROOT / name for name in CHAT_FILES]
    anchors = {path.resolve(): "source-" + str(path.relative_to(ROOT)).replace("/", "-").replace(".", "-") for path in paths}
    parts = ["# Brief Spark — instructions for your own AI\n",
             "Generated from the MIT Brief Spark source package. Prepare, review or revise the requester's brief. All required references are included; no other skill, agent, Python or mail connection is required.\n",
             "Supplier setup, internal qualification, pricing and commercial proposals are outside this package. Follow the user's requested language and format; state actual tool limits and never claim sending.\n"]
    for path in paths:
        source = path.read_text()
        if path.name == "SKILL.md":
            source = re.sub(r"\A---\n.*?\n---\n", "", source, count=1, flags=re.S)
        if path.suffix == ".md":
            def replace(match):
                label, target = match.groups()
                resolved = (path.parent / target).resolve()
                if resolved in anchors:
                    return f"[{label}](#{anchors[resolved]})"
                return match.group(0)
            source = re.sub(r"\[([^\]]+)\]\(([^)#]+)\)", replace, source)
        else:
            json.loads(source)
            source = "```json\n" + source.rstrip() + "\n```\n"
        parts += [f'\n<a id="{anchors[path.resolve()]}"></a>\n\n## Source: {path.relative_to(ROOT)}\n\n', source]
    parts += ["\n## License\n\n", (ROOT / "LICENSE").read_text()]
    return "\n".join(parts)


if __name__ == "__main__":
    print(render())
