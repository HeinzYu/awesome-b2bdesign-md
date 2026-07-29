<p align="center">
  <img src="assets/hero-banner.png" alt="Design tokens flowing into AI-generated UI" width="100%" />
</p>

# awesome-b2bdesign-md

**[中文文档](README_zh.md)**

> Turn enterprise design systems into **hard constraints** that AI coding tools actually follow — with your brand baked in.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## The Problem

You tell your AI coding assistant: *"Build me a dashboard using IBM Carbon."*

Here's what you get vs. what you wanted:

<p align="center">
  <img src="assets/before-after.png" alt="Generic AI output vs. design-system-constrained output" width="90%" />
</p>

The AI **knows** Carbon exists. It just doesn't **follow** it — wrong radius (8px instead of 4px), invented colors, mixed spacing, random shadows. Every generation is a new approximation.

**This repo fixes that.** One `DESIGN.md` file in your project root turns "please try to follow Carbon" into "here are the exact hex values, pixel sizes, and things you must NEVER do."

---

## How It Feels

Drop the file in. Talk to your AI normally. It just... complies.

```
You:  Build a data table page with filters and pagination.

AI:   Using @carbon/react DataTable with:
      - Header background: #f4f4f4 (layer_01)
      - Row height: 48px (spacing-07)
      - Border: 1px solid #e0e0e0 (border_subtle)
      - Border-radius: 4px on container
      - Font: IBM Plex Sans, 14px/1.43, #161616
      - Pagination: @carbon/react Pagination component
      - Filter input: @carbon/react Search with field background #f4f4f4

      ❌ NOT using: Tailwind rounded-lg, custom box-shadow,
         Inter font, or flex gap for row spacing.
```

No more "close enough." Every value traces back to a token in the file.

---

## Quick Start

```bash
# Clone
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# Generate (all 13 systems, or one)
pip install pyyaml
python scripts/generate_design_md.py --id ibm-carbon-design-system

# Copy into your project
cp design-md/ibm-carbon-design-system/DESIGN.md /your/project/DESIGN.md

# Tell your AI:
# "Build me a page that strictly follows DESIGN.md.
#  Use ONLY the token values specified. Do not approximate."
```

### With Your Brand

Already using Carbon but your brand color is coral, not IBM blue?

```bash
python scripts/generate_design_md.py --id ibm-carbon-design-system \
  --brand-primary "#FF5A5F" \
  --brand-radius "8px" \
  --brand-font "'Noto Sans SC', sans-serif"
```

This auto-derives the full palette from your primary color:

| Token | Derived Value |
|---|---|
| brand | `#FF5A5F` (your input) |
| brand_hover | `#ff272d` (-10% lightness) |
| brand_active | `#f30007` (-20% lightness) |
| brand_light_bg | `#fff0f0` (95% tint) |
| focus / link | `#FF5A5F` |

Semantic colors (error/success/warning) stay untouched — they're universal.

---

## Design System Index

13 systems. Sorted by B2B recommendation rank. Region: 🌐 International / 🇨🇳 China.

| # | System | Org | Region | Framework | NPM | Best For | Links |
|---|---|---|---|---|---|---|---|
| 1 | [Ant Design](entries/ant-design/design.md) | Alibaba | 🇨🇳 | React | `antd` | Enterprise dashboards, SaaS | [site](https://ant.design/) · [components](https://ant.design/components/overview) |
| 1 | [Salesforce Lightning](entries/salesforce-lightning-design-system/design.md) | Salesforce | 🌐 | CSS/HTML | `@salesforce-ux/design-system` | CRM, SaaS platforms | [site](https://www.lightningdesignsystem.com/) · [components](https://www.lightningdesignsystem.com/components/overview/) |
| 2 | [IBM Carbon](entries/ibm-carbon-design-system/design.md) | IBM | 🌐 | React | `@carbon/react` | Data-heavy systems, accessibility | [site](https://carbondesignsystem.com/) · [components](https://carbondesignsystem.com/components/overview/components/) |
| 2 | [Fusion Design](entries/fusion-design/design.md) | Alibaba | 🇨🇳 | React | `@alifd/next` | Enterprise middleware, complex biz | [site](https://fusion.design/) · [components](https://fusion.design/pc/doc/component/102) |
| 3 | [Atlassian](entries/atlassian-design-system/design.md) | Atlassian | 🌐 | React | `@atlaskit/*` | Collaboration tools (Jira-style) | [site](https://atlassian.design/) · [components](https://atlassian.design/components) |
| 3 | [Arco Design](entries/arco-design/design.md) | ByteDance | 🇨🇳 | React | `@arco-design/web-react` | Enterprise products, SaaS | [site](https://arco.design/) · [components](https://arco.design/react/components/button) |
| 4 | [Microsoft Fluent](entries/microsoft-fluent-design-system/design.md) | Microsoft | 🌐 | React | `@fluentui/react-components` | Cross-platform (Windows/Office) | [site](https://fluent2.microsoft.design/) · [components](https://fluent2.microsoft.design/components/web/react/) |
| 4 | [TDesign](entries/tdesign/design.md) | Tencent | 🇨🇳 | React | `tdesign-react` | Multi-platform (Web/Mini/Mobile) | [site](https://tdesign.tencent.com/) · [components](https://tdesign.tencent.com/react/overview) |
| 5 | [Shopify Polaris](entries/shopify-polaris/design.md) | Shopify | 🌐 | React | `@shopify/polaris` | E-commerce admin panels | [site](https://polaris.shopify.com/) · [components](https://shopify.dev/docs/api/app-home/web-components) |
| 5 | [Semi Design](entries/semi-design/design.md) | ByteDance | 🇨🇳 | React | `@douyinfe/semi-ui` | Enterprise admin, theming | [site](https://semi.design/) · [components](https://semi.design/en-US/start/overview) |
| 6 | [Zendesk Garden](entries/zendesk-garden/design.md) | Zendesk | 🌐 | React | `@zendeskgarden/react-components` | Customer service, high density | [site](https://garden.zendesk.com/) · [components](https://garden.zendesk.com/components) |
| 7 | [Adobe Spectrum](entries/adobe-spectrum/design.md) | Adobe | 🌐 | React | `@adobe/react-spectrum` | Pro tool UIs | [site](https://spectrum.adobe.com/) · [components](https://react-spectrum.adobe.com/getting-started) |
| 8 | [GitHub Primer](entries/github-primer/design.md) | GitHub | 🌐 | React | `@primer/react` | Developer platforms | [site](https://primer.style/) · [components](https://primer.style/components/) |

---

## What's Inside a DESIGN.md

Not "please follow the official docs." Actual values:

```markdown
## 1. Color Tokens
| Token | Value | Usage |
| brand | #0f62fe | Primary buttons, active states |
| text_primary | #161616 | Headings, body text |
| border_subtle | #e0e0e0 | Dividers, card borders |
| support_error | #da1e28 | Error states |
...

## 3. Spacing
Base unit: 8px
| spacing-03 | 8px |
| spacing-05 | 16px |
| spacing-07 | 32px |
...

## 7. Anti-Patterns
❌ Don't use Tailwind rounded-lg (8px) — Carbon uses 4px
❌ Don't add box-shadow to buttons — Carbon buttons are flat
❌ Don't mix IBM Plex Sans with Inter/Roboto
```

Plus: typography scale (12 sizes with exact line-height and letter-spacing), breakpoints, elevation shadows, and an agent prompt guide.

---

## Output Formats

One generator, three targets:

```bash
--format design-md     # DESIGN.md — universal, any agent reads it
--format cursorrules   # .cursorrules — Cursor IDE
--format agents-md     # AGENTS.md — Codex / Claude Code / QoderWork
```

Works with any AI coding tool that reads project-root markdown. Not locked to any vendor.

---

## Selection Guide

- **CRM / SaaS / admin dashboard** → Ant Design, IBM Carbon, Salesforce Lightning
- **Collaboration / task management** → Atlassian, GitHub Primer
- **E-commerce admin** → Shopify Polaris
- **Cross-platform (Windows/Mac/Web)** → Microsoft Fluent
- **Data-heavy / accessibility-first** → IBM Carbon
- **Complex enterprise middleware** → Fusion Design, Arco Design
- **Multi-platform (Web + Mini Program + Mobile)** → TDesign, Semi Design

---

## How It Works

```
entries/<id>/design.md          scripts/generate_design_md.py         your project
┌─────────────────────┐         ┌──────────────────────────┐         ┌──────────────┐
│ YAML frontmatter:   │         │                          │         │              │
│  • tokens (hex/px)  │───▶     │  parse → render →        │───▶     │  DESIGN.md   │
│  • anti_patterns    │         │  brand injection         │         │  (or .cursor │
│  • implementation   │         │  format wrapping         │         │   rules)     │
│  • resources        │         │                          │         │              │
└─────────────────────┘         └──────────────────────────┘         └──────────────┘
```

- `entries/` = single source of truth (structured YAML)
- `design-md/` = generated output (gitignored, regenerate anytime)
- `AGENTS.md` at repo root = universal skill entry for any AI agent opening this folder

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new design systems and maintaining link health.

---

## License

[MIT](LICENSE)
