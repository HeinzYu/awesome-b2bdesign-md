# awesome-b2bdesign-md v2 方案

## 定位

**"把企业级设计系统 + 品牌视觉，变成 AI 编码工具可执行的硬约束。"**

两个场景：
1. 已有基座（如 antd/Carbon）→ 注入品牌层
2. 从零起 → 选基座 + 定品牌一步出

## v1 → v2 变化

| 维度 | v1 | v2 |
|---|---|---|
| Entry 内容 | 链接 + 2-3 条 notes | 完整 token 快照（色板/字体/间距/圆角/阴影/断点）+ anti-patterns |
| 生成产物 | "请遵循官方规范" | 具体 hex/px/font 数值表 + 禁止事项 |
| 品牌能力 | 无 | `--brand-primary` / `--brand-font` / `--brand-radius` 注入 + 自动派生 |
| 版本管理 | 无 | `version` 字段 pin 系统版本 |
| 兼容性 | — | v1 entries 无 token 时优雅降级为简版输出 |

## 数据结构

见 `entries/ibm-carbon-design-system/design.md` 试点。核心新增字段：

```yaml
tokens:
  colors: {brand, background, text_*, border_*, support_*, ...}
  typography: {font_family, font_mono, scale: [{name, size, line_height, weight, letter_spacing}]}
  spacing: {base, scale: [{token, value}]}
  radius: {default, circle, note}
  shadows: [{token, value}]
  breakpoints: [{name, min_width, columns, margin}]

anti_patterns:
  - "AI 常犯错误 1"
  - "AI 常犯错误 2"

brand_injection_points:
  - target: colors.brand
    description: "影响范围"
    derivation: "派生规则"
```

## 品牌注入机制

```bash
python scripts/generate_design_md.py --id ibm-carbon-design-system \
  --brand-primary "#FF5A5F" \
  --brand-radius "8px" \
  --brand-font "'Noto Sans SC', sans-serif"
```

注入逻辑：
- `brand_primary` → 自动派生 hover(-10%L), active(-20%L), light_bg(95% tint), focus, link
- `brand_radius` → 覆盖 radius.default
- `brand_font` → 覆盖 typography.font_family
- 语义色（error/success/warning）默认不覆盖

## 交付形态

| 形态 | 说明 | 状态 |
|---|---|---|
| 文件 | 生成 DESIGN.md 丢项目根目录，任何 agent 原生读取 | ✅ 已实现 |
| CLI | `python scripts/generate_design_md.py` | ✅ 已实现 |
| Agent Skill | QoderWork skill / Cursor custom instruction，对话中自动注入 | 🔜 下一步 |
| 多格式 | `--format cursorrules / agents-md` | 🔜 规划中 |
| MCP Server | Figma token 变更 → 自动重新生成 | 💡 远期 |

## 迭代计划

1. ✅ IBM Carbon 试点（token 快照 + 品牌注入 + anti-patterns）
2. 🔜 补齐剩余 12 个系统的 token 数据
3. 🔜 做成 QoderWork skill（对话中说"用 Carbon 搭页面"时自动注入约束）
4. 🔜 多格式输出（.cursorrules / AGENTS.md）
5. 💡 npm 包化（`npx design-md init carbon --brand "#FF5A5F"`）
6. 💡 Figma MCP 集成（token 变更自动同步）

## 兼容性

- v1 entries（无 tokens 字段）→ 生成简版 DESIGN.md（仅 implementation + do's/don'ts）
- v2 entries（有 tokens）→ 生成完整 token 表 + anti-patterns + 品牌注入
- 无需迁移，渐进升级
