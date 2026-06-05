# Contributing

## 新增一个 Design System 条目

1. 在 `entries/<id>/design.md` 新建条目文件
2. `<id>` 使用稳定 slug（全小写，空格转 `-`）
3. 复制已有条目结构，确保包含 YAML frontmatter：
   - `id` / `name` / `region` / `owner` / `website`
   - `rank` / `scenarios` / `highlights`
   - `resources` / `implementation` / `link_health` / `last_verified` / `sources`
4. 在 [README.md](README.md) 的索引表中补充条目链接
5. 运行 `python scripts/generate_design_md.py --id <id>` 生成对应 DESIGN.md

## resources 标准字段定义

每个条目的 `resources` 字典应包含以下 **5 个标准 key**：

| Key | 说明 | 示例 |
|---|---|---|
| `docs` | 官方文档首页 | `https://ant.design/` |
| `components` | 组件库/组件列表页 | `https://ant.design/components/overview` |
| `tokens` | Design Tokens / 主题定制页 | `https://ant.design/docs/react/customize-theme` |
| `repo` | 源码仓库（GitHub / Bitbucket） | `https://github.com/ant-design/ant-design` |
| `tooling` | CLI / 工具链（无则填 `unknown`） | `https://github.com/arco-design/arco-cli` |

**可选扩展 key**（仅在标准 key 无法覆盖时使用）：

| Key | 适用场景 |
|---|---|
| `spec` | 系统有独立的设计规范文档（如 Ant Design） |
| `patterns` | 系统有独立的交互模式/Pattern 库 |

> 新增条目前，请先确认所有标准 key 都能找到对应 URL。确实不存在的资源填 `unknown`。

## implementation 字段定义

每个条目必须包含 `implementation` 字段，用于生成 DESIGN.md 中的工程落地规范：

```yaml
implementation:
  framework: React          # 或 CSS/HTML（如 Salesforce SLDS）
  npm:
    - antd                  # 主要 NPM 包名
    - "@ant-design/icons"   # 图标包（如有）
  notes:
    - 使用约束说明 1        # Non-negotiables
    - 使用约束说明 2
```

## link_health 维护规则

- `public_ok`：无需登录即可访问
- `auth_required`：需要登录/SSO
- `geo_restricted_or_unstable`：可能受地区网络影响或偶发不可用
- `unknown`：未验证或暂不确定

## rank 字段说明

`rank` 表示该设计系统在 **B2B/企业级产品场景** 中的推荐优先级（1 = 最高），参考维度包括：组件完备度、Token 体系成熟度、文档质量、社区活跃度、AI 工具适配性。rank 值允许重复（不同区域的设计系统可并列）。

## 本地链接检查

运行：

```bash
python scripts/check_links.py
```

环境变量（可选）：
- `LINK_CHECK_TIMEOUT_S`（默认 12）
- `LINK_CHECK_SLEEP_S`（默认 0.2）

## 更新 DESIGN.md

修改条目后，需要重新生成对应的 DESIGN.md：

```bash
# 更新单个
python scripts/generate_design_md.py --id <entry-id>

# 更新全部
python scripts/generate_design_md.py --all
```
