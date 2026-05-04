# Contributing

## 新增一个 Design System 条目
1. 在 `entries/<id>/design.md` 新建条目文件
2. `<id>` 使用稳定 slug（全小写，空格转 `-`）
3. 复制已有条目结构，确保包含 YAML frontmatter：
   - `id` / `name` / `region` / `owner` / `website`
   - `resources` / `link_health` / `last_verified` / `sources`
4. 在 [README.md](README.md) 的索引表中补充条目链接

## link_health 维护规则
- `public_ok`：无需登录即可访问
- `auth_required`：需要登录/SSO
- `geo_restricted_or_unstable`：可能受地区网络影响或偶发不可用
- `unknown`：未验证或暂不确定

## 本地链接检查
运行：

```bash
python scripts/check_links.py
```

环境变量（可选）：
- `LINK_CHECK_TIMEOUT_S`（默认 12）
- `LINK_CHECK_SLEEP_S`（默认 0.2）

