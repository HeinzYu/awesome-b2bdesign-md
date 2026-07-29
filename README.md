<img width="2361" height="1600" alt="B2B Design Systems to design.md" src="配图-B2B-design-md.png" />

# awesome-b2bdesign-md

**[中文文档](README_zh.md)**

> 13 mainstream B2B design systems, structured as `design.md` files — ready for AI coding tools (Codex, Cursor, Trae) to generate pixel-perfect UIs.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## Why This Exists

When you ask an AI coding assistant to "build a page using Ant Design", it often produces generic UI that drifts from the official design system. This repo fixes that by providing **structured `DESIGN.md` files** — drop one into your project root and your AI tool will strictly follow the official component library, tokens, and patterns.

---

## Quick Start

```bash
# 1. Clone
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# 2. Generate DESIGN.md (all 13, or --id <name> for one)
python scripts/generate_design_md.py --all

# 3. Copy into your project
cp design-md/ant-design/DESIGN.md /path/to/your/project/DESIGN.md

# 4. Tell your AI assistant:
#    "Build me a page that strictly follows DESIGN.md.
#     Use only the official component library and tokens.
#     Do not invent custom UI primitives."
```

---

## How It Works

All design system data lives in `entries/` — one structured YAML-frontmatter file per system. The generator script turns entries into AI-consumable `DESIGN.md` files.

| What | Where | Purpose |
|---|---|---|
| Source data | `entries/<id>/design.md` | Metadata, resources, implementation specs, link health |
| Generated output | `design-md/<id>/DESIGN.md` | Run `python scripts/generate_design_md.py --all`, then copy into your project |

> `design-md/` is gitignored — generate locally anytime.

---

## Design System Index

Sorted by B2B recommendation rank. Region: 🌐 International / 🇨🇳 China.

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

## Selection Guide

- **CRM / SaaS / admin dashboard** → Ant Design, IBM Carbon, Salesforce Lightning
- **Collaboration / task management** → Atlassian, GitHub Primer
- **E-commerce admin** → Shopify Polaris
- **Cross-platform (Windows/Mac/Web)** → Microsoft Fluent
- **Data-heavy / accessibility-first** → IBM Carbon
- **Complex enterprise middleware** → Fusion Design, Arco Design
- **Multi-platform (Web + Mini Program + Mobile)** → TDesign, Semi Design

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new design systems and maintaining link health.

---

## License

[MIT](LICENSE)
