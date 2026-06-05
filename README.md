<img width="2361" height="1600" alt="配图-B2B-design-md" src="https://github.com/user-attachments/assets/083005ab-8ddc-4a67-8589-67317ac46dac" />
# Mainstream B2B Design Systems → design.md 体系

“国际 + 国内主流 B2B Design Systems”整理为可供设计师/开发者直接使用、并可被 Codex / Cursor / Trae 等工具稳定解析与复用的 `design.md` 条目集合（YAML frontmatter + 结构化 resources + link_health）。

> **13 mainstream B2B design systems, structured as `design.md` files — ready for AI coding tools (Codex, Cursor, Trae) to generate pixel-perfect UIs.**
>
> **13 个主流 B2B 设计系统，以结构化 `design.md` 文件呈现 —— 可直接被 AI 编码工具（Codex、Cursor、Trae）读取，生成像素级精准 UI。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## Why This Exists

When you ask an AI coding assistant to "build a page using Ant Design", it often produces generic UI that drifts from the official design system. This repo fixes that by providing **structured `DESIGN.md` files** — drop one into your project root and your AI tool will strictly follow the official component library, tokens, and patterns.

## 为什么做这个

当你让 AI 编码助手"用 Ant Design 做一个页面"时，它往往会生成与官方设计系统存在偏差的通用 UI。本仓库通过提供**结构化的 `DESIGN.md` 文件**来解决这个问题 —— 将文件放入项目根目录，AI 工具就会严格遵循官方组件库、Design Tokens 和交互模式来生成代码。

---

## Quick Start

```bash
# 1. Clone this repo / 克隆本仓库
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# 2. Generate DESIGN.md for all 13 systems (or use --id <name> for one)
#    生成全部 13 个系统的 DESIGN.md（或用 --id <name> 只生成一个）
python scripts/generate_design_md.py --all

# 3. Copy the one you need into your project
#    把需要的 DESIGN.md 复制到你的项目
cp design-md/ant-design/DESIGN.md /path/to/your/project/DESIGN.md

# 4. Tell your AI assistant:
#    "Build me a page that strictly follows DESIGN.md.
#     Use only the official component library and tokens.
#     Do not invent custom UI primitives."
```

---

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

## 工作原理

本仓库将所有设计系统数据统一保存在 **唯一数据源** —— `entries/` 目录中。每个条目是一个结构化 YAML 文件，包含元数据、资源链接、链接健康状态和工程实现规范（框架、NPM 包、使用约束）。

| 内容 | 位置 | 用途 |
|---|---|---|
| **源数据** | `entries/<id>/design.md` | 一体化：元数据、资源、工程规范、链接健康 |
| **生成产物** | `design-md/<id>/DESIGN.md` | 运行 `python scripts/generate_design_md.py --all` 生成 —— 然后复制到你的项目 |

> `design-md/` 在本地生成，不纳入 git 追踪（参见 `.gitignore`）。这使仓库保持轻量，同时你可以随时重新生成最新的 DESIGN.md。

---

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

### 快速对比

| 设计系统 | 组织 | 框架 | NPM | 最佳场景 | 条目 |
|---|---|---|---|---|---|
| Ant Design | 阿里巴巴 | React | `antd` | 企业仪表盘、SaaS | [→](entries/ant-design/design.md) |
| IBM Carbon | IBM | React | `@carbon/react` | 数据密集型系统、无障碍 | [→](entries/ibm-carbon-design-system/design.md) |
| Salesforce Lightning | Salesforce | CSS/HTML | `@salesforce-ux/design-system` | CRM、SaaS 平台 | [→](entries/salesforce-lightning-design-system/design.md) |
| Atlassian | Atlassian | React | `@atlaskit/*` | 协作工具（Jira 风格） | [→](entries/atlassian-design-system/design.md) |
| Microsoft Fluent | 微软 | React | `@fluentui/react-components` | 跨平台（Windows/Office） | [→](entries/microsoft-fluent-design-system/design.md) |
| Shopify Polaris | Shopify | React | `@shopify/polaris` | 电商后台管理面板 | [→](entries/shopify-polaris/design.md) |
| Zendesk Garden | Zendesk | React | `@zendeskgarden/react-components` | 客服系统、高密度界面 | [→](entries/zendesk-garden/design.md) |
| Adobe Spectrum | Adobe | React | `@adobe/react-spectrum` | 专业工具 UI | [→](entries/adobe-spectrum/design.md) |
| GitHub Primer | GitHub | React | `@primer/react` | 开发者平台 | [→](entries/github-primer/design.md) |
| Fusion Design | 阿里巴巴 | React | `@alifd/next` | 企业中间件、复杂业务 | [→](entries/fusion-design/design.md) |
| Arco Design | 字节跳动 | React | `@arco-design/web-react` | 企业级产品、SaaS | [→](entries/arco-design/design.md) |
| TDesign | 腾讯 | React | `tdesign-react` | 多平台（Web/小程序/移动） | [→](entries/tdesign/design.md) |
| Semi Design | 字节跳动 | React | `@douyinfe/semi-ui` | 企业管理后台、主题定制 | [→](entries/semi-design/design.md) |

---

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

### 国际设计系统

| 名称 | 组织 | 条目 | 官网 | 组件 |
|---|---|---|---|---|
| Salesforce Lightning Design System | Salesforce | [条目](entries/salesforce-lightning-design-system/design.md) | [链接](https://www.lightningdesignsystem.com/) | [链接](https://www.lightningdesignsystem.com/components/overview/) |
| IBM Carbon Design System | IBM | [条目](entries/ibm-carbon-design-system/design.md) | [链接](https://carbondesignsystem.com/) | [链接](https://carbondesignsystem.com/components/overview/components/) |
| Atlassian Design System | Atlassian | [条目](entries/atlassian-design-system/design.md) | [链接](https://atlassian.design/) | [链接](https://atlassian.design/components) |
| Microsoft Fluent Design System | 微软 | [条目](entries/microsoft-fluent-design-system/design.md) | [链接](https://fluent2.microsoft.design/) | [链接](https://fluent2.microsoft.design/components/web/react/) |
| Shopify Polaris | Shopify | [条目](entries/shopify-polaris/design.md) | [链接](https://polaris.shopify.com/) | [链接](https://shopify.dev/docs/api/app-home/web-components) |
| Zendesk Garden | Zendesk | [条目](entries/zendesk-garden/design.md) | [链接](https://garden.zendesk.com/) | [链接](https://garden.zendesk.com/components) |
| Adobe Spectrum | Adobe | [条目](entries/adobe-spectrum/design.md) | [链接](https://spectrum.adobe.com/) | [链接](https://react-spectrum.adobe.com/getting-started) |
| GitHub Primer | GitHub | [条目](entries/github-primer/design.md) | [链接](https://primer.style/) | [链接](https://primer.style/components/) |

---

### China

| Name | Org | Entry | Website | Components |
|---|---|---|---|---|
| Ant Design | Alibaba | [entry](entries/ant-design/design.md) | [link](https://ant.design/) | [link](https://ant.design/components/overview) |
| Fusion Design | Alibaba | [entry](entries/fusion-design/design.md) | [link](https://fusion.design/) | [link](https://fusion.design/pc/doc/component/102) |
| Arco Design | ByteDance | [entry](entries/arco-design/design.md) | [link](https://arco.design/) | [link](https://arco.design/react/components/button) |
| TDesign | Tencent | [entry](entries/tdesign/design.md) | [link](https://tdesign.tencent.com/) | [link](https://tdesign.tencent.com/react/overview) |
| Semi Design | ByteDance | [entry](entries/semi-design/design.md) | [link](https://semi.design/) | [link](https://semi.design/en-US/start/overview) |

### 国内设计系统

| 名称 | 组织 | 条目 | 官网 | 组件 |
|---|---|---|---|---|
| Ant Design | 阿里巴巴 | [条目](entries/ant-design/design.md) | [链接](https://ant.design/) | [链接](https://ant.design/components/overview) |
| Fusion Design | 阿里巴巴 | [条目](entries/fusion-design/design.md) | [链接](https://fusion.design/) | [链接](https://fusion.design/pc/doc/component/102) |
| Arco Design | 字节跳动 | [条目](entries/arco-design/design.md) | [链接](https://arco.design/) | [链接](https://arco.design/react/components/button) |
| TDesign | 腾讯 | [条目](entries/tdesign/design.md) | [链接](https://tdesign.tencent.com/) | [链接](https://tdesign.tencent.com/react/overview) |
| Semi Design | 字节跳动 | [条目](entries/semi-design/design.md) | [链接](https://semi.design/) | [链接](https://semi.design/en-US/start/overview) |

---

## Selection Guide

Not sure which design system to use? Here's a quick guide:

- **CRM / SaaS / admin dashboard** → Ant Design, IBM Carbon, Salesforce Lightning
- **Collaboration / task management** → Atlassian Design System, GitHub Primer
- **E-commerce admin** → Shopify Polaris
- **Cross-platform (Windows/Mac/Web)** → Microsoft Fluent
- **Data-heavy / accessibility-first** → IBM Carbon
- **Complex enterprise middleware** → Fusion Design, Arco Design
- **Multi-platform (Web + Mini Program + Mobile)** → TDesign, Semi Design

## 选型指南

不确定该使用哪个设计系统？以下是快速指南：

- **CRM / SaaS / 管理后台** → Ant Design、IBM Carbon、Salesforce Lightning
- **协作 / 任务管理** → Atlassian Design System、GitHub Primer
- **电商后台** → Shopify Polaris
- **跨平台（Windows/Mac/Web）** → Microsoft Fluent
- **数据密集型 / 无障碍优先** → IBM Carbon
- **复杂企业中间件** → Fusion Design、Arco Design
- **多平台（Web + 小程序 + 移动端）** → TDesign、Semi Design

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new design systems and maintaining link health.

## 贡献

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)，了解如何新增设计系统条目及维护链接健康。

---

## License

[MIT](LICENSE)
