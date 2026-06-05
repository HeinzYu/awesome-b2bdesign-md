<img width="2361" height="1600" alt="配图-B2B-design-md" src="https://github.com/user-attachments/assets/083005ab-8ddc-4a67-8589-67317ac46dac" />
# Mainstream B2B Design Systems → design.md 体系

“国际 + 国内主流 B2B Design Systems”整理为可供设计师/开发者直接使用、并可被 Codex / Cursor / Trae 等工具稳定解析与复用的 `design.md` 条目集合（YAML frontmatter + 结构化 resources + link_health）。

> **13 mainstream B2B design systems, structured as `design.md` files — ready for AI coding tools (Codex, Cursor, Trae) to generate pixel-perfect UIs.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## Why This Exists

When you ask an AI coding assistant to "build a page using Ant Design", it often produces generic UI that drifts from the official design system. This repo fixes that by providing **structured `DESIGN.md` files** — drop one into your project root and your AI tool will strictly follow the official component library, tokens, and patterns.

## Quick Start

```bash
# 1. Clone this repo
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# 2. Generate DESIGN.md for all 13 systems (or use --id <name> for one)
python scripts/generate_design_md.py --all

# 3. Copy the one you need into your project
cp design-md/ant-design/DESIGN.md /path/to/your/project/DESIGN.md

# 4. Tell your AI assistant:
#    "Build me a page that strictly follows DESIGN.md.
#     Use only the official component library and tokens.
#     Do not invent custom UI primitives."
```

## How It Works

This repo keeps all design system data in a **single source of truth** — the `entries/` directory. Each entry is a structured YAML file containing metadata, resource links, link health status, and implementation details (framework, NPM packages, constraints).

| What | Where | Purpose |
|---|---|---|
| **Source data** | `entries/<id>/design.md` | All-in-one: metadata, resources, implementation specs, link health |
| **Generated output** | `design-md/<id>/DESIGN.md` | Run `python scripts/generate_design_md.py --all` to create — then copy into your project |

> `design-md/` is generated locally and not tracked in git (see `.gitignore`). This keeps the repo lightweight while letting you generate fresh DESIGN.md files anytime.

### Generate / Update DESIGN.md

```bash
python scripts/generate_design_md.py --all
```

## Design System Index

### Quick Comparison

| System | Org | Framework | NPM | Best For | Entry |
|---|---|---|---|---|---|
| Ant Design | Alibaba | React | `antd` | Enterprise dashboards, SaaS | [→](entries/ant-design/design.md) |
| IBM Carbon | IBM | React | `@carbon/react` | Data-heavy systems, accessibility | [→](entries/ibm-carbon-design-system/design.md) |
| Salesforce Lightning | Salesforce | CSS/HTML | `@salesforce-ux/design-system` | CRM, SaaS platforms | [→](entries/salesforce-lightning-design-system/design.md) |
| Atlassian | Atlassian | React | `@atlaskit/*` | Collaboration tools (Jira-style) | [→](entries/atlassian-design-system/design.md) |
| Microsoft Fluent | Microsoft | React | `@fluentui/react-components` | Cross-platform (Windows/Office) | [→](entries/microsoft-fluent-design-system/design.md) |
| Shopify Polaris | Shopify | React | `@shopify/polaris` | E-commerce admin panels | [→](entries/shopify-polaris/design.md) |
| Zendesk Garden | Zendesk | React | `@zendeskgarden/react-components` | Customer service, high density | [→](entries/zendesk-garden/design.md) |
| Adobe Spectrum | Adobe | React | `@adobe/react-spectrum` | Pro tool UIs | [→](entries/adobe-spectrum/design.md) |
| GitHub Primer | GitHub | React | `@primer/react` | Developer platforms | [→](entries/github-primer/design.md) |
| Fusion Design | Alibaba | React | `@alifd/next` | Enterprise middleware, complex biz | [→](entries/fusion-design/design.md) |
| Arco Design | ByteDance | React | `@arco-design/web-react` | Enterprise products, SaaS | [→](entries/arco-design/design.md) |
| TDesign | Tencent | React | `tdesign-react` | Multi-platform (Web/Mini/Mobile) | [→](entries/tdesign/design.md) |
| Semi Design | ByteDance | React | `@douyinfe/semi-ui` | Enterprise admin, theming | [→](entries/semi-design/design.md) |

### International

| Name | Org | Entry | Website | Components |
|---|---|---|---|---|
| Salesforce Lightning Design System | Salesforce | [entry](entries/salesforce-lightning-design-system/design.md) | [link](https://www.lightningdesignsystem.com/) | [link](https://www.lightningdesignsystem.com/components/overview/) |
| IBM Carbon Design System | IBM | [entry](entries/ibm-carbon-design-system/design.md) | [link](https://carbondesignsystem.com/) | [link](https://carbondesignsystem.com/components/overview/components/) |
| Atlassian Design System | Atlassian | [entry](entries/atlassian-design-system/design.md) | [link](https://atlassian.design/) | [link](https://atlassian.design/components) |
| Microsoft Fluent Design System | Microsoft | [entry](entries/microsoft-fluent-design-system/design.md) | [link](https://fluent2.microsoft.design/) | [link](https://fluent2.microsoft.design/components/web/react/) |
| Shopify Polaris | Shopify | [entry](entries/shopify-polaris/design.md) | [link](https://polaris.shopify.com/) | [link](https://shopify.dev/docs/api/app-home/web-components) |
| Zendesk Garden | Zendesk | [entry](entries/zendesk-garden/design.md) | [link](https://garden.zendesk.com/) | [link](https://garden.zendesk.com/components) |
| Adobe Spectrum | Adobe | [entry](entries/adobe-spectrum/design.md) | [link](https://spectrum.adobe.com/) | [link](https://react-spectrum.adobe.com/getting-started) |
| GitHub Primer | GitHub | [entry](entries/github-primer/design.md) | [link](https://primer.style/) | [link](https://primer.style/components/) |

### China

| Name | Org | Entry | Website | Components |
|---|---|---|---|---|
| Ant Design | Alibaba | [entry](entries/ant-design/design.md) | [link](https://ant.design/) | [link](https://ant.design/components/overview) |
| Fusion Design | Alibaba | [entry](entries/fusion-design/design.md) | [link](https://fusion.design/) | [link](https://fusion.design/pc/doc/component/102) |
| Arco Design | ByteDance | [entry](entries/arco-design/design.md) | [link](https://arco.design/) | [link](https://arco.design/react/components/button) |
| TDesign | Tencent | [entry](entries/tdesign/design.md) | [link](https://tdesign.tencent.com/) | [link](https://tdesign.tencent.com/react/overview) |
| Semi Design | ByteDance | [entry](entries/semi-design/design.md) | [link](https://semi.design/) | [link](https://semi.design/en-US/start/overview) |

## Selection Guide

Not sure which design system to use? Here's a quick guide:

- **CRM / SaaS / admin dashboard** → Ant Design, IBM Carbon, Salesforce Lightning
- **Collaboration / task management** → Atlassian Design System, GitHub Primer
- **E-commerce admin** → Shopify Polaris
- **Cross-platform (Windows/Mac/Web)** → Microsoft Fluent
- **Data-heavy / accessibility-first** → IBM Carbon
- **Complex enterprise middleware** → Fusion Design, Arco Design
- **Multi-platform (Web + Mini Program + Mobile)** → TDesign, Semi Design

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new design systems and maintaining link health.

## License

[MIT](LICENSE)
