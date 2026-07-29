<img width="2361" height="1600" alt="B2B 设计系统 → design.md" src="配图-B2B-design-md.png" />

# awesome-b2bdesign-md

**[English](README.md)**

> 13 个主流 B2B 设计系统，以结构化 `design.md` 文件呈现 —— 可直接被 AI 编码工具（Codex、Cursor、Trae）读取，生成像素级精准 UI。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 为什么做这个

当你让 AI 编码助手"用 Ant Design 做一个页面"时，它往往会生成与官方设计系统存在偏差的通用 UI。本仓库通过提供**结构化的 `DESIGN.md` 文件**来解决这个问题 —— 将文件放入项目根目录，AI 工具就会严格遵循官方组件库、Design Tokens 和交互模式来生成代码。

---

## 快速开始

```bash
# 1. 克隆
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# 2. 生成 DESIGN.md（全部 13 个，或 --id <name> 只生成一个）
python scripts/generate_design_md.py --all

# 3. 复制到你的项目
cp design-md/ant-design/DESIGN.md /path/to/your/project/DESIGN.md

# 4. 告诉你的 AI 助手：
#    "严格按照 DESIGN.md 构建页面。
#     只使用官方组件库和 Tokens。
#     不要自创 UI 基础组件。"
```

---

## 工作原理

所有设计系统数据统一存放在 `entries/` 目录 —— 每个系统一个带 YAML frontmatter 的结构化文件。生成脚本将条目转换为 AI 可消费的 `DESIGN.md`。

| 内容 | 位置 | 用途 |
|---|---|---|
| 源数据 | `entries/<id>/design.md` | 元数据、资源链接、工程规范、链接健康 |
| 生成产物 | `design-md/<id>/DESIGN.md` | 运行 `python scripts/generate_design_md.py --all` 生成，然后复制到你的项目 |

> `design-md/` 不纳入 git —— 随时本地重新生成。

---

## 设计系统索引

按 B2B 推荐优先级排序。区域：🌐 国际 / 🇨🇳 国内。

| # | 系统 | 组织 | 区域 | 框架 | NPM | 最佳场景 | 链接 |
|---|---|---|---|---|---|---|---|
| 1 | [Ant Design](entries/ant-design/design.md) | 阿里巴巴 | 🇨🇳 | React | `antd` | 企业仪表盘、SaaS | [官网](https://ant.design/) · [组件](https://ant.design/components/overview) |
| 1 | [Salesforce Lightning](entries/salesforce-lightning-design-system/design.md) | Salesforce | 🌐 | CSS/HTML | `@salesforce-ux/design-system` | CRM、SaaS 平台 | [官网](https://www.lightningdesignsystem.com/) · [组件](https://www.lightningdesignsystem.com/components/overview/) |
| 2 | [IBM Carbon](entries/ibm-carbon-design-system/design.md) | IBM | 🌐 | React | `@carbon/react` | 数据密集型系统、无障碍 | [官网](https://carbondesignsystem.com/) · [组件](https://carbondesignsystem.com/components/overview/components/) |
| 2 | [Fusion Design](entries/fusion-design/design.md) | 阿里巴巴 | 🇨🇳 | React | `@alifd/next` | 企业中间件、复杂业务 | [官网](https://fusion.design/) · [组件](https://fusion.design/pc/doc/component/102) |
| 3 | [Atlassian](entries/atlassian-design-system/design.md) | Atlassian | 🌐 | React | `@atlaskit/*` | 协作工具（Jira 风格） | [官网](https://atlassian.design/) · [组件](https://atlassian.design/components) |
| 3 | [Arco Design](entries/arco-design/design.md) | 字节跳动 | 🇨🇳 | React | `@arco-design/web-react` | 企业级产品、SaaS | [官网](https://arco.design/) · [组件](https://arco.design/react/components/button) |
| 4 | [Microsoft Fluent](entries/microsoft-fluent-design-system/design.md) | 微软 | 🌐 | React | `@fluentui/react-components` | 跨平台（Windows/Office） | [官网](https://fluent2.microsoft.design/) · [组件](https://fluent2.microsoft.design/components/web/react/) |
| 4 | [TDesign](entries/tdesign/design.md) | 腾讯 | 🇨🇳 | React | `tdesign-react` | 多平台（Web/小程序/移动） | [官网](https://tdesign.tencent.com/) · [组件](https://tdesign.tencent.com/react/overview) |
| 5 | [Shopify Polaris](entries/shopify-polaris/design.md) | Shopify | 🌐 | React | `@shopify/polaris` | 电商后台管理面板 | [官网](https://polaris.shopify.com/) · [组件](https://shopify.dev/docs/api/app-home/web-components) |
| 5 | [Semi Design](entries/semi-design/design.md) | 字节跳动 | 🇨🇳 | React | `@douyinfe/semi-ui` | 企业管理后台、主题定制 | [官网](https://semi.design/) · [组件](https://semi.design/en-US/start/overview) |
| 6 | [Zendesk Garden](entries/zendesk-garden/design.md) | Zendesk | 🌐 | React | `@zendeskgarden/react-components` | 客服系统、高密度界面 | [官网](https://garden.zendesk.com/) · [组件](https://garden.zendesk.com/components) |
| 7 | [Adobe Spectrum](entries/adobe-spectrum/design.md) | Adobe | 🌐 | React | `@adobe/react-spectrum` | 专业工具 UI | [官网](https://spectrum.adobe.com/) · [组件](https://react-spectrum.adobe.com/getting-started) |
| 8 | [GitHub Primer](entries/github-primer/design.md) | GitHub | 🌐 | React | `@primer/react` | 开发者平台 | [官网](https://primer.style/) · [组件](https://primer.style/components/) |

---

## 选型指南

- **CRM / SaaS / 管理后台** → Ant Design、IBM Carbon、Salesforce Lightning
- **协作 / 任务管理** → Atlassian、GitHub Primer
- **电商后台** → Shopify Polaris
- **跨平台（Windows/Mac/Web）** → Microsoft Fluent
- **数据密集型 / 无障碍优先** → IBM Carbon
- **复杂企业中间件** → Fusion Design、Arco Design
- **多平台（Web + 小程序 + 移动端）** → TDesign、Semi Design

---

## 贡献

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)，了解如何新增设计系统条目及维护链接健康。

---

## 许可证

[MIT](LICENSE)
