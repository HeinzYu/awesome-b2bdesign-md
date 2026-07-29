"""Generate AI-consumable DESIGN.md files from structured entries.

Usage:
    python scripts/generate_design_md.py --all
    python scripts/generate_design_md.py --id ant-design

Requires: pyyaml (pip install pyyaml)
"""

import argparse
import os
import sys
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List

import yaml


@dataclass(frozen=True)
class Entry:
    entry_id: str
    name: str
    owner: str
    website: str
    region: str
    scenarios: List[str]
    highlights: List[str]
    resources: Dict[str, str]
    implementation: Dict[str, object] = field(default_factory=dict)


def read_text(p: str) -> str:
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def parse_frontmatter(text: str) -> Dict[str, object]:
    """Extract YAML frontmatter delimited by --- lines."""
    if not text.startswith("---"):
        raise ValueError("missing frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("malformed frontmatter")
    return yaml.safe_load(parts[1]) or {}


def load_entry(root: str, entry_id: str) -> Entry:
    fp = os.path.join(root, "entries", entry_id, "design.md")
    fm = parse_frontmatter(read_text(fp))
    resources = fm.get("resources") if isinstance(fm.get("resources"), dict) else {}
    scenarios = fm.get("scenarios") if isinstance(fm.get("scenarios"), list) else []
    highlights = fm.get("highlights") if isinstance(fm.get("highlights"), list) else []
    implementation = fm.get("implementation") if isinstance(fm.get("implementation"), dict) else {}
    return Entry(
        entry_id=str(fm.get("id") or entry_id),
        name=str(fm.get("name") or entry_id),
        owner=str(fm.get("owner") or ""),
        website=str(fm.get("website") or ""),
        region=str(fm.get("region") or ""),
        scenarios=[str(x) for x in scenarios],
        highlights=[str(x) for x in highlights],
        resources={str(k): str(v) for k, v in resources.items()},
        implementation=implementation,
    )


def render_design_md(entry: Entry) -> str:
    impl = entry.implementation
    framework = str(impl.get("framework") or "unknown")
    npm = impl.get("npm") if isinstance(impl.get("npm"), list) else []
    notes = impl.get("notes") if isinstance(impl.get("notes"), list) else []

    if not impl:
        print(f"WARNING: {entry.entry_id} has no implementation data", file=sys.stderr)

    tokens_url = entry.resources.get("tokens", "")
    spec_url = entry.resources.get("spec", "")
    components_url = entry.resources.get("components", "")

    lines: List[str] = []

    lines.append(f"# DESIGN.md — {entry.name}")
    lines.append("")
    lines.append("## Metadata")
    lines.append(f"- id: {entry.entry_id}")
    lines.append(f"- owner: {entry.owner}")
    lines.append(f"- region: {entry.region}")
    lines.append(f"- website: {entry.website}")
    lines.append(f"- last_generated: {date.today().isoformat()}")
    lines.append("")

    lines.append("## Implementation / 工程落地")
    lines.append(f"- Primary framework: {framework}")
    if npm:
        lines.append("- NPM packages:")
        for p in npm:
            lines.append(f"  - {p}")
    if notes:
        lines.append("- Non-negotiables / 硬性约束:")
        for n in notes:
            lines.append(f"  - {n}")
    lines.append("")

    base = ", ".join(entry.highlights) or "enterprise-grade visual & interaction paradigm"
    scene = ", ".join(entry.scenarios) or "B2B / SaaS / admin"
    lines.append("## 1. Visual Theme & Atmosphere / 视觉主题")
    lines.append("")
    lines.append(f"{entry.name} targets {scene}: {base}.")
    lines.append(
        "For pixel-perfect consistency, the official component library and token system "
        "are the SINGLE source of truth. Do not invent a second set of colors, type scales, "
        "radii, or shadows."
    )
    lines.append(
        f"\n{entry.name} 面向 {scene} 场景。"
        "为达到像素级一致，官方组件库与 Token 体系是唯一事实来源，"
        "不自行发明第二套颜色/字号/圆角/阴影。"
    )
    lines.append("")

    lines.append("## 2. Color Palette & Roles / 色彩")
    lines.append("")
    lines.append("- Never hardcode business colors; use the system's token/theme variables.")
    lines.append("- Brand extensions only via the official theming mechanism (Provider/Theme/Token).")
    if tokens_url and tokens_url != "unknown":
        lines.append(f"- Token entry / Token 入口: {tokens_url}")
    lines.append("")

    lines.append("## 3. Typography Rules / 排版")
    lines.append("")
    lines.append("- Follow the system's default type scale; do not override font-family per component.")
    if spec_url and spec_url != "unknown":
        lines.append(f"- Spec / 规范: {spec_url}")
    lines.append("")

    lines.append("## 4. Component Stylings / 组件")
    lines.append("")
    lines.append("- All base controls (button, input, form, table, modal, toast) MUST come from the official library.")
    lines.append("- Customize via official props/variants first; avoid overriding internal classes.")
    if components_url and components_url != "unknown":
        lines.append(f"- Components / 组件: {components_url}")
    lines.append("")

    lines.append("## 5. Layout Principles / 布局")
    lines.append("")
    lines.append("- Use the system's Grid/Layout/Space components where available.")
    lines.append("- Follow recommended density and alignment patterns (table density, form layout, header/sidebar).")
    lines.append("")

    lines.append("## 6. Depth & Elevation / 层级")
    lines.append("")
    lines.append("- Cards, overlays, and drawers follow the system's default shadow and radius scale.")
    lines.append("- Do not add custom 'fancier' shadows; keep consistent elevation language.")
    lines.append("")

    lines.append("## 7. Do's and Don'ts / 规范")
    lines.append("")
    lines.append("### Do")
    lines.append("- Assemble UI from official components; keep default spacing / radius / border consistent.")
    lines.append("- Check official spec / token / theme capabilities before extending.")
    lines.append("")
    lines.append("### Don't")
    lines.append("- Do not mix multiple UI systems (e.g. Tailwind + component library redrawing controls).")
    lines.append("- Do not override component internal classes for cosmetic changes.")
    lines.append("")

    lines.append("## 8. Responsive Behavior / 响应式")
    lines.append("")
    lines.append("- Follow the system's breakpoints and grid spec.")
    lines.append("- Maintain touch-target sizes and form usability on mobile.")
    lines.append("")

    lines.append("## 9. Agent Prompt Guide / AI 使用指引")
    lines.append("")
    lines.append("Copy this file to your project root as `DESIGN.md`, then tell your AI:")
    lines.append("")
    lines.append('> "Build me a page that looks like this DESIGN.md. '
                 'Use the official component library and tokens. '
                 'Do not invent custom UI primitives."')
    lines.append("")
    lines.append("For stronger constraints / 更强约束:")
    lines.append("")
    lines.append(f'> "Only use {entry.name} components; avoid custom CSS except layout spacing."')

    return "\n".join(lines) + "\n"


def ensure_dir(p: str):
    os.makedirs(p, exist_ok=True)


def write_if_changed(path: str, content: str) -> bool:
    if os.path.isfile(path):
        if read_text(path) == content:
            return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return True


def list_entry_ids(root: str) -> List[str]:
    entries_dir = os.path.join(root, "entries")
    if not os.path.isdir(entries_dir):
        return []
    return sorted(
        name for name in os.listdir(entries_dir)
        if os.path.isfile(os.path.join(entries_dir, name, "design.md"))
    )


def main():
    parser = argparse.ArgumentParser(description="Generate DESIGN.md from entries/")
    parser.add_argument("--root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    parser.add_argument("--out", default="design-md")
    parser.add_argument("--id", dest="entry_id")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    root = args.root
    out_root = os.path.join(root, args.out)

    if args.all:
        ids = list_entry_ids(root)
    elif args.entry_id:
        ids = [args.entry_id]
    else:
        parser.error("use --all or --id <name>")
        return 2

    for entry_id in ids:
        entry = load_entry(root, entry_id)
        out_dir = os.path.join(out_root, entry.entry_id)
        ensure_dir(out_dir)
        write_if_changed(os.path.join(out_dir, "DESIGN.md"), render_design_md(entry))

    print(f"OK: generated {len(ids)} DESIGN.md files in {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
