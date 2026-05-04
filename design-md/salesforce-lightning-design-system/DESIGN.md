# DESIGN.md — Salesforce Lightning Design System

## Metadata
- id: salesforce-lightning-design-system
- owner: Salesforce
- region: international
- website: https://www.lightningdesignsystem.com/
- last_generated: 2026-05-04

## Implementation (Pixel-Perfect Strategy)
- Primary framework: CSS/HTML
- NPM packages:
  - @salesforce-ux/design-system
- Non-negotiables:
  - SLDS 是以 CSS class 为核心的系统，优先使用官方 class 组合，不要自己重写样式

## 1. Visual Theme & Atmosphere

Salesforce Lightning Design System 的核心定位是面向 CRM、SaaS 平台 的设计系统：企业级标准范式、业务组件完整。
为了达到“像素级一致”，本项目的 UI 以该系统的官方组件/样式作为唯一事实来源：优先使用其组件库与 Token 体系，不自行发明第二套颜色/字号/圆角/阴影。

## 2. Color Palette & Roles

- 不直接硬编码业务色值；优先使用该系统的 Token/主题变量。
- 如果需要品牌色扩展：只允许通过官方主题机制注入（Provider/Theme/Token 入口）。

## 3. Typography Rules

- 字体、字号、行高遵循系统默认排版体系；不要在局部组件里任意改 font-family。

## 4. Component Stylings

- 所有基础控件（按钮/输入框/表单/表格/弹窗/提示）必须来自官方组件库。
- 组件外观自定义优先使用官方 props/variants；避免覆盖内部 class。
- 组件入口：https://www.lightningdesignsystem.com/2e1ef8501/p/755aff-components/b/1930c8

## 5. Layout Principles

- 页面布局优先使用系统的 Grid/Layout/Space 组件（如存在）。
- 信息密度与对齐方式遵循系统推荐模式（表格密度、表单布局、页头/侧边栏结构）。

## 6. Depth & Elevation

- 卡片、浮层、抽屉等层级遵循系统默认阴影与圆角。
- 不自定义“更炫”的阴影；保持与系统一致的层级语言。

## 7. Do's and Don'ts

### Do
- 用官方组件拼装界面，保持默认 spacing / radius / border 规则一致。
- 需要定制时，先查官方规范/Token/主题能力，再决定是否扩展。

### Don't
- 不要混用多个 UI 体系（例如同时用 Tailwind + 组件库去重画控件）。
- 不要通过覆盖组件内部 class 去做外观改造。

## 8. Responsive Behavior

- 响应式优先遵循系统断点与栅格规范。
- 移动端保持可点区域与表单可用性，不缩小交互命中面积。

## 9. Agent Prompt Guide

复制本文件到你的项目根目录并命名为 `DESIGN.md`，然后对 AI 说：

> "Build me a page that looks like this DESIGN.md. Use the official component library and tokens. Do not invent custom UI primitives."

如果需要更强约束，追加：

- "Only use Salesforce Lightning Design System components; avoid custom CSS except layout spacing."
