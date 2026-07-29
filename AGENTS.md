# AGENTS.md — Design System Constraint Generator

You are in a repo that generates **DESIGN.md** files — hard constraints that force AI coding tools to follow a specific enterprise design system + brand identity.

## What This Repo Does

Turns structured design system data (tokens, components, anti-patterns) into a single markdown file that, when placed in a project root, makes AI coding agents produce pixel-accurate UI instead of generic approximations.

## When to Use This

- User says "use [Ant Design / Carbon / Fluent / ...] for my project"
- User says "inject our brand into [design system]"
- User wants AI-generated UI to strictly follow an enterprise component library
- User asks for a .cursorrules / AGENTS.md / DESIGN.md for their project

## Workflow

### Step 1: Identify the design system

Available systems are in `entries/`. List them:

```bash
ls entries/
```

Each entry has a `design.md` with YAML frontmatter containing tokens, implementation specs, and anti-patterns.

### Step 2: Generate DESIGN.md

```bash
# Basic — use system defaults
python scripts/generate_design_md.py --id <system-id>

# With brand injection
python scripts/generate_design_md.py --id <system-id> \
  --brand-primary "#FF5A5F" \
  --brand-radius "8px" \
  --brand-font "'Noto Sans SC', sans-serif"
```

Output lands in `design-md/<system-id>/DESIGN.md`.

### Step 3: Deliver to user's project

Copy the generated file to the user's project root:

```bash
cp design-md/<system-id>/DESIGN.md /path/to/user/project/DESIGN.md
```

### Step 4: Tell the user what to say to their AI

> "Build me a page that strictly follows DESIGN.md. Use ONLY the token values and components specified. Do not invent custom UI primitives or approximate colors."

## Brand Injection Rules

When the user provides a brand color:

1. `--brand-primary` → auto-derives hover (-10% lightness), active (-20%), light-bg (95% tint), focus, link
2. `--brand-radius` → overrides the system's default radius
3. `--brand-font` → overrides the system's font-family
4. Semantic colors (error/success/warning/info) are NOT overridden unless explicitly requested

## Output Formats

The generator supports `--format`:

| Format | File | Use Case |
|---|---|---|
| `design-md` (default) | `DESIGN.md` | Universal — any agent reads it |
| `cursorrules` | `.cursorrules` | Cursor IDE |
| `agents-md` | `AGENTS.md` | Codex / Claude Code / QoderWork |

```bash
python scripts/generate_design_md.py --id ibm-carbon-design-system --format cursorrules
```

## Entry Structure (for adding new systems)

See `entries/ibm-carbon-design-system/design.md` as the reference template. Required v2 fields:

```yaml
tokens:
  colors: {brand, background, text_*, border_*, support_*, ...}
  typography: {font_family, font_mono, scale: [...]}
  spacing: {base, scale: [...]}
  radius: {default}
  shadows: [{token, value}]
  breakpoints: [{name, min_width, columns, margin}]
anti_patterns:
  - "Common AI mistake 1"
  - "Common AI mistake 2"
```

## Constraints for Agents Working IN This Repo

- Never modify `design-md/` directly — it's generated output (gitignored)
- Always regenerate after editing an entry: `python scripts/generate_design_md.py --id <id>`
- Run `python scripts/check_links.py` before committing entry changes
- Token values must be verified against official docs — never guess hex values
- Keep entries bilingual where user-facing text exists
