import argparse
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional


FRONTMATTER_RE = re.compile(r"\A---\s*\n([\s\S]*?)\n---\s*\n", re.MULTILINE)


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
    m = FRONTMATTER_RE.search(text)
    if not m:
        raise ValueError("missing frontmatter")
    raw = m.group(1)
    out: Dict[str, object] = {}
    current_key: Optional[str] = None
    indent_level = 0  # track nesting depth

    for line in raw.splitlines():
        if not line.strip():
            continue

        # top-level key
        top_match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)", line)
        if top_match:
            k = top_match.group(1).strip()
            v = top_match.group(2).strip()
            current_key = k
            indent_level = 0
            if v == "":
                out[k] = {}
            else:
                out[k] = v
            continue

        if current_key is None:
            continue

        # list item: "  - value"
        list_match = re.match(r"^\s+-\s+(.*)", line)
        if list_match:
            val = list_match.group(1).strip()
            if not isinstance(out.get(current_key), list):
                out[current_key] = []
            out[current_key].append(val)
            continue

        # nested dict: "  key: value"
        nested_match = re.match(r"^\s{2}([a-zA-Z0-9_.@/-]+):\s*(.*)", line)
        if nested_match and isinstance(out.get(current_key), dict):
            nk = nested_match.group(1).strip()
            nv = nested_match.group(2).strip()
            if nv == "":
                out[current_key][nk] = {}
            else:
                out[current_key][nk] = nv
            continue

    return out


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
        print(f"WARNING: {entry.entry_id} has no implementation data in frontmatter", file=sys.stderr)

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
    lines.append("## Implementation (Pixel-Perfect Strategy)")
    lines.append(f"- Primary framework: {framework}")
    if npm:
        lines.append("- NPM packages:")
        for p in npm:
            lines.append(f"  - {p}")
    if notes:
        lines.append("- Non-negotiables:")
        for n in notes:
            lines.append(f"  - {n}")
    lines.append("")
    lines.append("## 1. Visual Theme & Atmosphere")
    lines.append("")
    base = "、".join([x for x in entry.highlights if x]) or "企业级产品视觉与交互范式"
    scene = "、".join([x for x in entry.scenarios if x]) or "B2B / SaaS / 中后台"
    lines.append(f"{entry.name} 的核心定位是面向 {scene} 的设计系统：{base}。")
    lines.append(
        "为了达到"像素级一致"，本项目的 UI 以该系统的官方组件/样式作为唯一事实来源："
        "优先使用其组件库与 Token 体系，不自行发明第二套颜色/字号/圆角/阴影。"
    )
    lines.append("")
    lines.append("## 2. Color Palette & Roles")
    lines.append("")
    lines.append("- 不直接硬编码业务色值；优先使用该系统的 Token/主题变量。")
    lines.append("- 如果需要品牌色扩展：只允许通过官方主题机制注入（Provider/Theme/Token 入口）。")
    if entry.resources.get("tokens") and entry.resources["tokens"] != "unknown":
        lines.append(f"- Token 入口：{entry.resources['tokens']}")
    lines.append("")
    lines.append("## 3. Typography Rules")
    lines.append("")
    lines.append("- 字体、字号、行高遵循系统默认排版体系；不要在局部组件里任意改 font-family。")
    if entry.resources.get("spec") and entry.resources["spec"] != "unknown":
        lines.append(f"- 规范入口：{entry.resources['spec']}")
    lines.append("")
    lines.append("## 4. Component Stylings")
    lines.append("")
    lines.append("- 所有基础控件（按钮/输入框/表单/表格/弹窗/提示）必须来自官方组件库。")
    lines.append("- 组件外观自定义优先使用官方 props/variants；避免覆盖内部 class。")
    if entry.resources.get("components") and entry.resources["components"] != "unknown":
        lines.append(f"- 组件入口：{entry.resources['components']}")
    lines.append("")
    lines.append("## 5. Layout Principles")
    lines.append("")
    lines.append("- 页面布局优先使用系统的 Grid/Layout/Space 组件（如存在）。")
    lines.append("- 信息密度与对齐方式遵循系统推荐模式（表格密度、表单布局、页头/侧边栏结构）。")
    lines.append("")
    lines.append("## 6. Depth & Elevation")
    lines.append("")
    lines.append("- 卡片、浮层、抽屉等层级遵循系统默认阴影与圆角。")
    lines.append("- 不自定义"更炫"的阴影；保持与系统一致的层级语言。")
    lines.append("")
    lines.append("## 7. Do's and Don'ts")
    lines.append("")
    lines.append("### Do")
    lines.append("- 用官方组件拼装界面，保持默认 spacing / radius / border 规则一致。")
    lines.append("- 需要定制时，先查官方规范/Token/主题能力，再决定是否扩展。")
    lines.append("")
    lines.append("### Don't")
    lines.append("- 不要混用多个 UI 体系（例如同时用 Tailwind + 组件库去重画控件）。")
    lines.append("- 不要通过覆盖组件内部 class 去做外观改造。")
    lines.append("")
    lines.append("## 8. Responsive Behavior")
    lines.append("")
    lines.append("- 响应式优先遵循系统断点与栅格规范。")
    lines.append("- 移动端保持可点区域与表单可用性，不缩小交互命中面积。")
    lines.append("")
    lines.append("## 9. Agent Prompt Guide")
    lines.append("")
    lines.append("复制本文件到你的项目根目录并命名为 `DESIGN.md`，然后对 AI 说：")
    lines.append("")
    lines.append('> \"Build me a page that looks like this DESIGN.md. Use the official component library and tokens. Do not invent custom UI primitives.\"')
    lines.append("")
    lines.append("如果需要更强约束，追加：")
    lines.append("")
    lines.append(f'- \"Only use {entry.name} components; avoid custom CSS except layout spacing.\"')
    return "\n".join(lines) + "\n"


def ensure_dir(p: str):
    os.makedirs(p, exist_ok=True)


def write_if_changed(path: str, content: str) -> bool:
    if os.path.isfile(path):
        existing = read_text(path)
        if existing == content:
            return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return True


def list_entry_ids(root: str) -> List[str]:
    entries_dir = os.path.join(root, "entries")
    if not os.path.isdir(entries_dir):
        return []
    out = []
    for name in sorted(os.listdir(entries_dir)):
        if os.path.isfile(os.path.join(entries_dir, name, "design.md")):
            out.append(name)
    return out


def main():
    parser = argparse.ArgumentParser()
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
        parser.error("use --all or --id")
        return 2

    for entry_id in ids:
        entry = load_entry(root, entry_id)
        out_dir = os.path.join(out_root, entry.entry_id)
        ensure_dir(out_dir)
        out_file = os.path.join(out_dir, "DESIGN.md")
        write_if_changed(out_file, render_design_md(entry))

    print(f"OK generated {len(ids)} DESIGN.md files in {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
