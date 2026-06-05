---
id: adobe-spectrum
name: Adobe Spectrum
region: international
owner: Adobe
website: https://spectrum.adobe.com/
rank: 7
scenarios:
  - 专业设计工具
highlights:
  - 工具类复杂交互
  - 统一设计语言
resources:
  docs: https://spectrum.adobe.com/page/principles/
  components: https://react-spectrum.adobe.com/getting-started
  tokens: https://spectrum.adobe.com/page/design-tokens/
  repo: https://github.com/adobe/react-spectrum
  tooling: unknown
implementation:
  framework: React
  npm:
    - "@adobe/react-spectrum"
    - "@react-spectrum/provider"
  notes:
    - 优先使用 React Spectrum 组件，不要自己重做控件外观
    - 优先使用其内置的布局/主题能力，避免混用多个 UI 框架
link_health:
  website: public_ok
  resources.docs: public_ok
  resources.components: public_ok
  resources.tokens: public_ok
  resources.repo: public_ok
  resources.tooling: unknown
last_verified: 2026-06-05
sources:
  - title: Mainstream B2B Design Systems 原始资料（本仓库）
    url: ../../Mainstream B2B Design Systems 原始资料.md
---

## Overview
面向专业工具产品的统一设计语言；React Spectrum 提供实现侧入口。

## Resources
- Website: https://spectrum.adobe.com/
- Principles: https://spectrum.adobe.com/page/principles/
- React Spectrum: https://react-spectrum.adobe.com/getting-started
- Design Tokens: https://spectrum.adobe.com/page/design-tokens/
- GitHub: https://github.com/adobe/react-spectrum
