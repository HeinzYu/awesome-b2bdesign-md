"""Generate AI-consumable DESIGN.md files from structured entries (v2).

v2 adds: token snapshots, anti-patterns, brand injection.

Usage:
    python scripts/generate_design_md.py --all
    python scripts/generate_design_md.py --id ibm-carbon-design-system
    python scripts/generate_design_md.py --id ibm-carbon-design-system --brand-primary "#FF5A5F"

Requires: pyyaml (pip install pyyaml)
"""

import argparse
import colorsys
import os
import sys
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional

import yaml


@dataclass(frozen=True)
class Entry:
    entry_id: str
    name: str
    owner: str
    website: str
    region: str
    version: str
    scenarios: List[str]
    highlights: List[str]
    resources: Dict[str, str]
    implementation: Dict[str, object] = field(default_factory=dict)
    tokens: Dict[str, object] = field(default_factory=dict)
    anti_patterns: List[str] = field(default_factory=list)
    brand_injection_points: List[Dict[str, str]] = field(default_factory=list)


def read_text(p: str) -> str:
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def parse_frontmatter(text: str) -> Dict[str, object]:
    if not text.startswith("---"):
        raise ValueError("missing frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("malformed frontmatter")
    return yaml.safe_load(parts[1]) or {}


def load_entry(root: str, entry_id: str) -> Entry:
    fp = os.path.join(root, "entries", entry_id, "design.md")
    fm = parse_frontmatter(read_text(fp))
    return Entry(
        entry_id=str(fm.get("id") or entry_id),
        name=str(fm.get("name") or entry_id),
        owner=str(fm.get("owner") or ""),
        website=str(fm.get("website") or ""),
        region=str(fm.get("region") or ""),
        version=str(fm.get("version") or ""),
        scenarios=fm.get("scenarios") if isinstance(fm.get("scenarios"), list) else [],
        highlights=fm.get("highlights") if isinstance(fm.get("highlights"), list) else [],
        resources=fm.get("resources") if isinstance(fm.get("resources"), dict) else {},
        implementation=fm.get("implementation") if isinstance(fm.get("implementation"), dict) else {},
        tokens=fm.get("tokens") if isinstance(fm.get("tokens"), dict) else {},
        anti_patterns=fm.get("anti_patterns") if isinstance(fm.get("anti_patterns"), list) else [],
        brand_injection_points=fm.get("brand_injection_points") if isinstance(fm.get("brand_injection_points"), list) else [],
    )


# --- Brand injection helpers ---

def hex_to_hsl(hex_color: str):
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 8:
        hex_color = hex_color[:6]
    r, g, b = int(hex_color[0:2], 16) / 255, int(hex_color[2:4], 16) / 255, int(hex_color[4:6], 16) / 255
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h, s, l


def hsl_to_hex(h, s, l) -> str:
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"


def derive_brand_palette(primary_hex: str) -> Dict[str, str]:
    h, s, l = hex_to_hsl(primary_hex)
    return {
        "brand": primary_hex,
        "brand_hover": hsl_to_hex(h, s, max(0, l - 0.10)),
        "brand_active": hsl_to_hex(h, s, max(0, l - 0.20)),
        "brand_light_bg": hsl_to_hex(h, s * 0.15, 0.95),
        "brand_focus": primary_hex,
        "link": primary_hex,
        "link_hover": hsl_to_hex(h, s, max(0, l - 0.10)),
    }


# --- Renderer ---

def render_design_md(entry: Entry, brand_overrides: Optional[Dict[str, str]] = None) -> str:
    impl = entry.implementation
    framework = str(impl.get("framework") or "unknown")
    npm = impl.get("npm") if isinstance(impl.get("npm"), list) else []
    notes = impl.get("notes") if isinstance(impl.get("notes"), list) else []
    tokens = entry.tokens
    colors = tokens.get("colors", {}) if isinstance(tokens.get("colors"), dict) else {}
    typography = tokens.get("typography", {}) if isinstance(tokens.get("typography"), dict) else {}
    spacing = tokens.get("spacing", {}) if isinstance(tokens.get("spacing"), dict) else {}
    radius = tokens.get("radius", {}) if isinstance(tokens.get("radius"), dict) else {}
    shadows = tokens.get("shadows", []) if isinstance(tokens.get("shadows"), list) else []
    breakpoints = tokens.get("breakpoints", []) if isinstance(tokens.get("breakpoints"), list) else []

    # Apply brand injection
    brand_applied = False
    if brand_overrides and brand_overrides.get("brand_primary"):
        palette = derive_brand_palette(brand_overrides["brand_primary"])
        colors = dict(colors)
        colors.update(palette)
        brand_applied = True
    if brand_overrides and brand_overrides.get("font_family"):
        typography = dict(typography)
        typography["font_family"] = brand_overrides["font_family"]
        brand_applied = True
    if brand_overrides and brand_overrides.get("radius"):
        radius = dict(radius)
        radius["default"] = brand_overrides["radius"]
        brand_applied = True

    has_tokens = bool(colors or typography or spacing)

    lines: List[str] = []

    # Header
    lines.append(f"# DESIGN.md — {entry.name}")
    if entry.version:
        lines.append(f"<!-- Pinned to {entry.name} v{entry.version} -->")
    lines.append("")

    # Metadata
    lines.append("## Metadata")
    lines.append(f"- id: {entry.entry_id}")
    lines.append(f"- owner: {entry.owner}")
    lines.append(f"- region: {entry.region}")
    if entry.version:
        lines.append(f"- version: {entry.version}")
    lines.append(f"- website: {entry.website}")
    lines.append(f"- last_generated: {date.today().isoformat()}")
    if brand_applied:
        lines.append(f"- brand_injection: APPLIED (primary={brand_overrides.get('brand_primary', 'custom')})")
    lines.append("")

    # Implementation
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

    # === TOKEN SECTIONS (v2) ===
    if has_tokens:
        # Colors
        if colors:
            lines.append("## 1. Color Tokens / 色彩")
            lines.append("")
            lines.append("Use these EXACT values. Do not approximate or substitute.")
            lines.append("")
            lines.append("| Token | Value | Usage |")
            lines.append("|---|---|---|")
            usage_map = {
                "brand": "Primary buttons, active states",
                "brand_hover": "Button/link hover",
                "brand_active": "Button pressed",
                "background": "Page background",
                "layer_01": "Card/panel background",
                "layer_02": "Nested surface",
                "field": "Input fields background",
                "text_primary": "Headings, body text",
                "text_secondary": "Secondary text",
                "text_helper": "Helper/caption text",
                "text_placeholder": "Placeholder text",
                "text_on_color": "Text on brand/dark bg",
                "icon_primary": "Primary icons",
                "icon_secondary": "Secondary icons",
                "border_subtle": "Subtle borders, dividers",
                "border_strong": "Emphasis borders",
                "focus": "Focus ring",
                "overlay": "Modal overlay",
                "shadow": "Shadow base color",
                "support_error": "Error states",
                "support_success": "Success states",
                "support_warning": "Warning states",
                "support_info": "Info states",
                "link": "Links",
                "link_hover": "Link hover",
                "link_visited": "Visited links",
            }
            for k, v in colors.items():
                usage = usage_map.get(k, "")
                lines.append(f"| `{k}` | `{v}` | {usage} |")
            lines.append("")

        # Typography
        if typography:
            lines.append("## 2. Typography / 排版")
            lines.append("")
            if typography.get("font_family"):
                lines.append(f"- **Body font**: `{typography['font_family']}`")
            if typography.get("font_mono"):
                lines.append(f"- **Mono font**: `{typography['font_mono']}`")
            scale = typography.get("scale", [])
            if scale:
                lines.append("")
                lines.append("| Token | Size | Line Height | Weight | Letter Spacing |")
                lines.append("|---|---|---|---|---|")
                for t in scale:
                    if isinstance(t, dict):
                        lines.append(f"| {t.get('name','')} | {t.get('size','')} | {t.get('line_height','')} | {t.get('weight','')} | {t.get('letter_spacing','')} |")
            lines.append("")

        # Spacing
        if spacing:
            lines.append("## 3. Spacing / 间距")
            lines.append("")
            if spacing.get("base"):
                lines.append(f"Base unit: **{spacing['base']}**")
            scale = spacing.get("scale", [])
            if scale:
                lines.append("")
                lines.append("| Token | Value |")
                lines.append("|---|---|")
                for s in scale:
                    if isinstance(s, dict):
                        lines.append(f"| `{s.get('token','')}` | {s.get('value','')} |")
            lines.append("")

        # Radius
        if radius:
            lines.append("## 4. Border Radius / 圆角")
            lines.append("")
            lines.append(f"- Default: **{radius.get('default', 'unknown')}**")
            if radius.get("circle"):
                lines.append(f"- Circle: {radius['circle']}")
            if radius.get("note"):
                lines.append(f"- Note: {radius['note']}")
            lines.append("")

        # Shadows
        if shadows:
            lines.append("## 5. Elevation & Shadows / 阴影")
            lines.append("")
            lines.append("| Token | Value |")
            lines.append("|---|---|")
            for s in shadows:
                if isinstance(s, dict):
                    lines.append(f"| `{s.get('token','')}` | `{s.get('value','')}` |")
            lines.append("")

        # Breakpoints
        if breakpoints:
            lines.append("## 6. Breakpoints & Grid / 断点")
            lines.append("")
            lines.append("| Breakpoint | Min Width | Columns | Margin |")
            lines.append("|---|---|---|---|")
            for bp in breakpoints:
                if isinstance(bp, dict):
                    lines.append(f"| {bp.get('name','')} | {bp.get('min_width','')} | {bp.get('columns','')} | {bp.get('margin','')} |")
            lines.append("")
    else:
        # Fallback for v1 entries without tokens
        lines.append("## 1. Visual Theme / 视觉主题")
        lines.append("")
        base = ", ".join(entry.highlights) or "enterprise-grade design system"
        scene = ", ".join(entry.scenarios) or "B2B / SaaS"
        lines.append(f"{entry.name} targets {scene}: {base}.")
        lines.append("Use the official component library and token system as the SINGLE source of truth.")
        lines.append("")

    # Anti-patterns
    if entry.anti_patterns:
        lines.append("## 7. Anti-Patterns / 禁止事项")
        lines.append("")
        lines.append("The following are COMMON AI MISTAKES with this system. NEVER do these:")
        lines.append("")
        for ap in entry.anti_patterns:
            lines.append(f"- ❌ {ap}")
        lines.append("")

    # Do's and Don'ts (always present)
    lines.append("## 8. Do's and Don'ts / 规范")
    lines.append("")
    lines.append("### Do")
    lines.append("- Assemble UI from official components; keep default spacing / radius / border consistent.")
    lines.append("- Reference token values from this file for ALL colors, sizes, and shadows.")
    lines.append("- Check official spec / token / theme capabilities before extending.")
    lines.append("")
    lines.append("### Don't")
    lines.append("- Do not mix multiple UI systems (e.g. Tailwind + component library redrawing controls).")
    lines.append("- Do not override component internal classes for cosmetic changes.")
    lines.append("- Do not hardcode values that differ from the tokens listed above.")
    lines.append("")

    # Component resources
    components_url = entry.resources.get("components", "")
    tokens_url = entry.resources.get("tokens", "")
    lines.append("## 9. References / 参考")
    lines.append("")
    if components_url and components_url != "unknown":
        lines.append(f"- Components: {components_url}")
    if tokens_url and tokens_url != "unknown":
        lines.append(f"- Token docs: {tokens_url}")
    lines.append(f"- Website: {entry.website}")
    lines.append("")

    # Agent prompt guide
    lines.append("## 10. Agent Prompt Guide / AI 使用指引")
    lines.append("")
    lines.append("Copy this file to your project root as `DESIGN.md`, then tell your AI:")
    lines.append("")
    lines.append('> "Build me a page that strictly follows DESIGN.md. '
                 'Use ONLY the token values and components specified. '
                 'Do not invent custom UI primitives or approximate colors."')
    lines.append("")
    lines.append("For stronger constraints:")
    lines.append("")
    lines.append(f'> "Only use {entry.name} components. All colors must match the hex values in DESIGN.md exactly. '
                 'All spacing must use the listed token values. Do not use Tailwind utility classes for colors or spacing."')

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


FORMAT_FILES = {
    "design-md": "DESIGN.md",
    "cursorrules": ".cursorrules",
    "agents-md": "AGENTS.md",
}


def wrap_cursorrules(content: str, entry: Entry) -> str:
    """Wrap content in .cursorrules plain-instruction style."""
    preamble = (
        f"You are building UI for a project that uses {entry.name} "
        f"(v{entry.version}). " if entry.version else
        f"You are building UI for a project that uses {entry.name}. "
    )
    preamble += (
        "STRICTLY follow the design tokens and constraints below. "
        "Do not deviate. Do not approximate colors. Do not invent custom components.\n\n"
    )
    return preamble + content


def wrap_agents_md(content: str, entry: Entry) -> str:
    """Wrap content in AGENTS.md agent-instruction style."""
    preamble = (
        f"# AGENTS.md — {entry.name} Design Constraints\n\n"
        f"This project uses **{entry.name}**"
        + (f" v{entry.version}" if entry.version else "")
        + " as its design system.\n\n"
        "## Rules for AI Agents\n\n"
        "1. ALL UI must use the official component library specified below.\n"
        "2. ALL colors, spacing, typography, and shadows must match the token values EXACTLY.\n"
        "3. NEVER invent custom UI primitives or approximate design values.\n"
        "4. Check the Anti-Patterns section — these are known AI mistakes to avoid.\n\n"
        "---\n\n"
    )
    return preamble + content


def main():
    parser = argparse.ArgumentParser(description="Generate DESIGN.md from entries/ (v2)")
    parser.add_argument("--root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    parser.add_argument("--out", default="design-md")
    parser.add_argument("--id", dest="entry_id")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--format", dest="fmt", choices=["design-md", "cursorrules", "agents-md"],
                        default="design-md", help="Output format (default: design-md)")
    # Brand injection
    parser.add_argument("--brand-primary", dest="brand_primary", help="Brand primary color hex (e.g. #FF5A5F)")
    parser.add_argument("--brand-font", dest="brand_font", help="Brand font-family override")
    parser.add_argument("--brand-radius", dest="brand_radius", help="Border radius override (e.g. 8px)")
    args = parser.parse_args()

    root = args.root
    out_root = os.path.join(root, args.out)
    out_filename = FORMAT_FILES[args.fmt]

    if args.all:
        ids = list_entry_ids(root)
    elif args.entry_id:
        ids = [args.entry_id]
    else:
        parser.error("use --all or --id <name>")
        return 2

    # Build brand overrides
    brand_overrides = None
    if args.brand_primary or args.brand_font or args.brand_radius:
        brand_overrides = {}
        if args.brand_primary:
            brand_overrides["brand_primary"] = args.brand_primary
        if args.brand_font:
            brand_overrides["font_family"] = args.brand_font
        if args.brand_radius:
            brand_overrides["radius"] = args.brand_radius

    if brand_overrides and args.all:
        print("WARNING: brand injection applies to all entries", file=sys.stderr)

    for entry_id in ids:
        entry = load_entry(root, entry_id)
        content = render_design_md(entry, brand_overrides)

        # Apply format wrapper
        if args.fmt == "cursorrules":
            content = wrap_cursorrules(content, entry)
        elif args.fmt == "agents-md":
            content = wrap_agents_md(content, entry)

        out_dir = os.path.join(out_root, entry.entry_id)
        ensure_dir(out_dir)
        write_if_changed(os.path.join(out_dir, out_filename), content)

    suffix = f" (brand: {args.brand_primary})" if args.brand_primary else ""
    print(f"OK: generated {len(ids)} {out_filename} files in {args.out}/{suffix}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
