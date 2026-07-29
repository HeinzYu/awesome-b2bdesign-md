<p align="center">
  <img src="assets/hero-banner.png" alt="设计 Token 流入 AI 生成的 UI" width="100%" />
</p>

# awesome-b2bdesign-md

**[English](README.md)**

> 把企业级设计系统变成 AI 编码工具**真正会遵守的硬约束** —— 同时注入你的品牌。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Link Check](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml/badge.svg)](https://github.com/HeinzYu/awesome-b2bdesign-md/actions/workflows/link-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 问题在哪

你跟 AI 编码助手说：*"用 IBM Carbon 帮我搭一个仪表盘。"*

这是你得到的 vs. 你想要的：

<p align="center">
  <img src="assets/before-after.png" alt="AI 通用输出 vs. 设计系统约束后的输出" width="90%" />
</p>

AI **知道** Carbon 存在，但它不**遵守** —— 圆角错了（8px 而不是 4px）、颜色是编的、间距混乱、阴影随机。每次生成都是一次新的"近似"。

**这个仓库解决这个问题。** 一个 `DESIGN.md` 文件放进项目根目录，把"请尽量遵循 Carbon"变成"这是精确的 hex 值、像素尺寸、以及你绝对不能做的事"。

---

## 用起来什么感觉

文件丢进去。正常跟 AI 对话。它就……听话了。

```
你:   做一个带筛选和分页的数据表格页面。

AI:   使用 @carbon/react DataTable：
      - 表头背景: #f4f4f4 (layer_01)
      - 行高: 48px (spacing-07)
      - 边框: 1px solid #e0e0e0 (border_subtle)
      - 容器圆角: 4px
      - 字体: IBM Plex Sans, 14px/1.43, #161616
      - 分页: @carbon/react Pagination 组件
      - 筛选输入: @carbon/react Search, 字段背景 #f4f4f4

      ❌ 没有用: Tailwind rounded-lg、自定义 box-shadow、
         Inter 字体、flex gap 做行间距。
```

不再是"差不多"。每个值都能追溯到文件里的 token。

---

## 快速开始

```bash
# 克隆
git clone https://github.com/HeinzYu/awesome-b2bdesign-md.git
cd awesome-b2bdesign-md

# 生成（全部 13 个系统，或指定一个）
pip install pyyaml
python scripts/generate_design_md.py --id ibm-carbon-design-system

# 复制到你的项目
cp design-md/ibm-carbon-design-system/DESIGN.md /你的项目/DESIGN.md

# 告诉你的 AI：
# "严格按照 DESIGN.md 构建页面。
#  只使用文件中指定的 token 值。不要近似。"
```

### 注入你的品牌

已经在用 Carbon，但你的品牌色是珊瑚红而不是 IBM 蓝？

```bash
python scripts/generate_design_md.py --id ibm-carbon-design-system \
  --brand-primary "#FF5A5F" \
  --brand-radius "8px" \
  --brand-font "'Noto Sans SC', sans-serif"
```

自动从主色派生完整色板：

| Token | 派生值 |
|---|---|
| brand | `#FF5A5F`（你的输入） |
| brand_hover | `#ff272d`（-10% 明度） |
| brand_active | `#f30007`（-20% 明度） |
| brand_light_bg | `#fff0f0`（95% 淡色） |
| focus / link | `#FF5A5F` |

语义色（error/success/warning）不动 —— 它们是通用的。

---

## 设计系统索引

13 个系统，按 B2B 推荐优先级排序。区域：🌐 国际 / 🇨🇳 国内。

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

## DESIGN.md 里有什么

不是"请遵循官方文档"。是实际数值：

```markdown
## 1. 色彩 Token
| Token | 值 | 用途 |
| brand | #0f62fe | 主按钮、激活态 |
| text_primary | #161616 | 标题、正文 |
| border_subtle | #e0e0e0 | 分割线、卡片边框 |
| support_error | #da1e28 | 错误状态 |
...

## 3. 间距
基础单位: 8px
| spacing-03 | 8px |
| spacing-05 | 16px |
| spacing-07 | 32px |
...

## 7. 禁止事项
❌ 不要用 Tailwind rounded-lg (8px) —— Carbon 用 4px
❌ 不要给按钮加 box-shadow —— Carbon 按钮是扁平的
❌ 不要混用 IBM Plex Sans 和 Inter/Roboto
```

还有：完整字阶（12 级，含精确行高和字间距）、断点、阴影层级、AI 使用指引。

---

## 输出格式

一个生成器，三种目标：

```bash
--format design-md     # DESIGN.md —— 通用，任何 agent 都能读
--format cursorrules   # .cursorrules —— Cursor IDE
--format agents-md     # AGENTS.md —— Codex / Claude Code / QoderWork
```

适配任何读取项目根目录 markdown 的 AI 编码工具。不锁定任何厂商。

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

## 工作原理

```
entries/<id>/design.md          scripts/generate_design_md.py         你的项目
┌─────────────────────┐         ┌──────────────────────────┐         ┌──────────────┐
│ YAML frontmatter:   │         │                          │         │              │
│  • tokens (hex/px)  │───▶     │  解析 → 渲染 →           │───▶     │  DESIGN.md   │
│  • anti_patterns    │         │  品牌注入                │         │  (或 .cursor │
│  • implementation   │         │  格式包装                │         │   rules)     │
│  • resources        │         │                          │         │              │
└─────────────────────┘         └──────────────────────────┘         └──────────────┘
```

- `entries/` = 唯一数据源（结构化 YAML）
- `design-md/` = 生成产物（gitignore，随时重新生成）
- 根目录 `AGENTS.md` = 通用 skill 入口，任何 AI agent 打开此文件夹即自动读取

---

## 贡献

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)，了解如何新增设计系统条目及维护链接健康。

---

## 许可证

[MIT](LICENSE)
