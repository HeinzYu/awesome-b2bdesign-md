---
id: ibm-carbon-design-system
name: IBM Carbon Design System
version: "11.x"
region: international
owner: IBM
website: https://carbondesignsystem.com/
rank: 2
scenarios:
  - 数据密集型系统
  - 无障碍优先
  - 企业级 AI 产品
highlights:
  - WCAG 2.1 AA 内建
  - Token 体系最成熟
  - IBM Plex 字体生态
resources:
  docs: https://carbondesignsystem.com/
  components: https://carbondesignsystem.com/components/overview/components/
  tokens: https://carbondesignsystem.com/elements/color/tokens/
  repo: https://github.com/carbon-design-system/carbon
  tooling: unknown
implementation:
  framework: React
  npm:
    - "@carbon/react"
    - "@carbon/icons-react"
  notes:
    - 所有组件必须来自 @carbon/react，不自建基础控件
    - 主题通过 CSS custom properties (--cds-*) 覆盖，不覆盖组件内部 class
tokens:
  colors:
    brand: "#0f62fe"
    brand_hover: "#0043ce"
    brand_active: "#002d9c"
    background: "#ffffff"
    layer_01: "#f4f4f4"
    layer_02: "#ffffff"
    layer_03: "#f4f4f4"
    field: "#f4f4f4"
    text_primary: "#161616"
    text_secondary: "#525252"
    text_helper: "#6f6f6f"
    text_placeholder: "#a8a8a8"
    text_on_color: "#ffffff"
    icon_primary: "#161616"
    icon_secondary: "#525252"
    border_subtle: "#e0e0e0"
    border_strong: "#8d8d8d"
    focus: "#0f62fe"
    overlay: "#16161680"
    shadow: "#00000030"
    support_error: "#da1e28"
    support_success: "#24a148"
    support_warning: "#f1c21b"
    support_info: "#0043ce"
    link: "#0f62fe"
    link_hover: "#0043ce"
    link_visited: "#8a3ffc"
  typography:
    font_family: "'IBM Plex Sans', 'Helvetica Neue', Arial, sans-serif"
    font_mono: "'IBM Plex Mono', 'Menlo', 'DejaVu Sans Mono', monospace"
    scale:
      - name: caption-01
        size: 12px
        line_height: 1.34
        weight: 400
        letter_spacing: 0.32px
      - name: label-01
        size: 12px
        line_height: 1.34
        weight: 400
        letter_spacing: 0.32px
      - name: body-short-01
        size: 14px
        line_height: 1.29
        weight: 400
        letter_spacing: 0.16px
      - name: body-short-02
        size: 16px
        line_height: 1.38
        weight: 400
        letter_spacing: 0
      - name: body-long-01
        size: 14px
        line_height: 1.43
        weight: 400
        letter_spacing: 0.16px
      - name: body-long-02
        size: 16px
        line_height: 1.5
        weight: 400
        letter_spacing: 0
      - name: heading-01
        size: 14px
        line_height: 1.43
        weight: 600
        letter_spacing: 0.16px
      - name: heading-02
        size: 16px
        line_height: 1.5
        weight: 600
        letter_spacing: 0
      - name: heading-03
        size: 20px
        line_height: 1.4
        weight: 400
        letter_spacing: 0
      - name: heading-04
        size: 28px
        line_height: 1.29
        weight: 400
        letter_spacing: 0
      - name: heading-05
        size: 32px
        line_height: 1.25
        weight: 400
        letter_spacing: 0
      - name: heading-06
        size: 42px
        line_height: 1.19
        weight: 300
        letter_spacing: 0
  spacing:
    base: 8px
    scale:
      - token: spacing-01
        value: 2px
      - token: spacing-02
        value: 4px
      - token: spacing-03
        value: 8px
      - token: spacing-04
        value: 12px
      - token: spacing-05
        value: 16px
      - token: spacing-06
        value: 24px
      - token: spacing-07
        value: 32px
      - token: spacing-08
        value: 40px
      - token: spacing-09
        value: 48px
      - token: spacing-10
        value: 64px
      - token: spacing-11
        value: 80px
      - token: spacing-12
        value: 96px
      - token: spacing-13
        value: 160px
  radius:
    default: 4px
    circle: 50%
    note: "Carbon 使用极小圆角（4px），视觉语言偏硬朗工程感"
  shadows:
    - token: shadow-sm
      value: "0 1px 2px 0 #00000030"
    - token: shadow-md
      value: "0 4px 8px 0 #00000030"
    - token: shadow-lg
      value: "0 8px 16px 0 #00000030"
  breakpoints:
    - name: sm
      min_width: 320px
      columns: 4
      margin: 16px
    - name: md
      min_width: 672px
      columns: 8
      margin: 16px
    - name: lg
      min_width: 1056px
      columns: 16
      margin: 16px
    - name: xlg
      min_width: 1312px
      columns: 16
      margin: 16px
    - name: max
      min_width: 1584px
      columns: 16
      margin: 24px
anti_patterns:
  - "不要用 Tailwind rounded-lg (8px) 替代 Carbon 的 4px 圆角"
  - "不要给 Button 加 box-shadow —— Carbon 按钮无阴影"
  - "不要用 flex gap 替代 Carbon spacing token 做组件间距"
  - "DataTable 必须用 @carbon/react Table 系列，不要 HTML table + 自定义样式"
  - "不要混用 IBM Plex Sans 和其他字体（Inter/Roboto）"
  - "Grid 必须用 @carbon/react Grid/Column，不要 CSS Grid 手写"
  - "颜色通过 CSS custom properties (--cds-*) 引用，不要硬编码 hex"
brand_injection_points:
  - target: colors.brand
    description: "主品牌色 → 影响 button-primary, link, focus, interactive"
    derivation: "自动生成 hover(-10%L), active(-20%L), light-bg(95% tint)"
  - target: colors.support_*
    description: "语义色通常不覆盖，除非品牌有强诉求"
  - target: typography.font_family
    description: "品牌字体 → 全局替换，需确保有 web font 文件"
  - target: radius.default
    description: "圆角偏好 → 4px(工程) / 8px(中性) / 12px(亲和)"
  - target: shadows
    description: "阴影风格 → 扁平(无) / 标准 / 浮起(大阴影)"
link_health:
  website: public_ok
  resources.docs: public_ok
  resources.components: public_ok
  resources.tokens: public_ok
  resources.repo: public_ok
last_verified: 2026-07-29
sources:
  - title: Carbon Design System Tokens
    url: https://carbondesignsystem.com/elements/color/tokens/
---

## Overview
IBM 出品的企业级设计系统，以无障碍、数据密集场景和 Token 体系成熟度著称。

## Resources
- Website: https://carbondesignsystem.com/
- Components: https://carbondesignsystem.com/components/overview/components/
- Tokens: https://carbondesignsystem.com/elements/color/tokens/
- GitHub: https://github.com/carbon-design-system/carbon
