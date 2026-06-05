# awesome-b2bdesign-md — Awesome List 投稿指南

> 本文件包含向 GitHub awesome-list 投稿所需的全部内容和操作步骤。
> 请在浏览器中打开 GitHub 网页完成操作（VM 环境无法直接推送）。

---

## 前置条件

在投稿前，请确保 awesome-b2bdesign-md 仓库已推送到 GitHub：

```bash
cd /Users/heinzheydrich/Downloads/AI制作项目/B2B\ design\ system\ 2\ design\ md
git push origin main
```

---

## 投稿 1：klaufel/awesome-design-systems

**Stars**: 857 | **门槛**: 低 | **格式**: 简单列表

### 操作步骤

1. 打开 https://github.com/klaufel/awesome-design-systems
2. 点击右上角 **Fork** 按钮
3. 在 fork 后的仓库中，点击 `README.md` 文件
4. 点击右上角铅笔图标（Edit this file）
5. 使用 Ctrl+F 搜索 `More resources`，在该 section 的末尾添加以下内容：

```markdown
- [awesome-b2bdesign-md](https://github.com/HeinzYu/awesome-b2bdesign-md) - Structured design.md files for 13 mainstream B2B design systems, ready for AI coding tools (Codex, Cursor, Trae) to generate pixel-perfect UIs.
```

6. 滚动到底部，Commit message 填写：
```
Add awesome-b2bdesign-md resource
```
7. 选择 "Create a new branch for this commit and start a pull request"
8. 点击 **Propose changes**
9. PR 描述填写：

```
Hi! I'd like to add a resource that provides structured `design.md` files for 13 mainstream B2B design systems (Ant Design, IBM Carbon, Salesforce Lightning, Atlassian, Microsoft Fluent, Shopify Polaris, Zendesk Garden, Adobe Spectrum, GitHub Primer, Fusion Design, Arco Design, TDesign, Semi Design).

Each file is formatted as a machine-readable spec that AI coding tools (Codex, Cursor, Trae) can use to generate UI that strictly follows the official component library, tokens, and patterns.

Thanks for maintaining this awesome list!
```

10. 点击 **Create pull request**

---

## 投稿 2：alexpate/awesome-design-systems

**Stars**: 24.9K | **门槛**: 中 | **格式**: 表格（含 emoji 复选框）

> 注意：这个列表收录的是**单个设计系统**而非资源合集。我们选择投稿其中最知名的 **Ant Design** 条目（本仓库提供了其结构化 design.md），并在 PR 描述中说明仓库的整体价值。

### 操作步骤

1. 打开 https://github.com/alexpate/awesome-design-systems
2. 点击右上角 **Fork** 按钮
3. 在 fork 后的仓库中，点击 `README.md` 文件
4. 点击右上角铅笔图标（Edit this file）
5. 使用 Ctrl+F 搜索 `Alibaba`，确认是否已有 Ant Design 条目

**情况 A：如果列表中没有 Ant Design**
- 在表格中按字母顺序找到合适位置（A 开头的条目区域），添加一行：

```markdown
| [Ant Design](https://ant.design/) | 👍 | 👍 | 👍 | [:octocat:](https://github.com/ant-design/ant-design) |
```

**情况 B：如果列表中已有 Ant Design**（很可能已有）
- 无需添加表格行，改为在 README 底部的 "More resources" 或 "Related" 区域添加：

```markdown
- [awesome-b2bdesign-md](https://github.com/HeinzYu/awesome-b2bdesign-md) - Structured design.md files for 13 B2B design systems — drop into your project to make AI coding tools follow official specs.
```

6. 滚动到底部，Commit message 填写：
```
Add Ant Design structured spec resource
```
7. 选择 "Create a new branch for this commit and start a pull request"
8. 点击 **Propose changes**
9. PR 描述填写：

```
Hi! This PR adds a structured `design.md` spec for Ant Design (and 12 other B2B design systems) that can be used directly with AI coding tools.

**What is awesome-b2bdesign-md?**
A collection of 13 mainstream B2B design systems (Ant Design, IBM Carbon, Salesforce Lightning, Atlassian, Microsoft Fluent, Shopify Polaris, Zendesk Garden, Adobe Spectrum, GitHub Primer, Fusion Design, Arco Design, TDesign, Semi Design) — each formatted as a machine-readable `design.md` file.

**How it works:**
Drop a `DESIGN.md` into your project root, and your AI coding tool (Codex, Cursor, Trae) will strictly follow the official component library, tokens, and interaction patterns — instead of generating generic UI.

**Includes:**
- Metadata, resource links, link health status
- Implementation specs (framework, NPM packages, usage constraints)
- Generated engineering-ready DESIGN.md files

Repo: https://github.com/HeinzYu/awesome-b2bdesign-md

Thanks for reviewing!
```

10. 点击 **Create pull request**

---

## 投稿 3（备选）：bradAGI/awesome-cli-coding-agents

**Stars**: 503 | **门槛**: 待确认 | **适用性**: 中等

如果前两个投稿成功后仓库获得了一些 stars，可以考虑向这个列表投稿。该列表收录 CLI 编码代理和工具，我们的 design.md 可以作为"AI 编码辅助资源"投稿。

### 投稿内容

```markdown
- [awesome-b2bdesign-md](https://github.com/HeinzYu/awesome-b2bdesign-md) - Structured design.md files for 13 B2B design systems, enabling AI coding agents (Codex, Cursor, Trae) to generate pixel-perfect UIs following official specs.
```

---

## 投稿优先级和时间建议

| 优先级 | 目标 | 预期效果 | 建议时间 |
|---|---|---|---|
| 1 | klaufel/awesome-design-systems | 低门槛快速收录 | 立即 |
| 2 | alexpate/awesome-design-systems | 高曝光（24.9K stars） | 仓库推送后立即 |
| 3 | bradAGI/awesome-cli-coding-agents | 跨领域曝光 | 获得 5+ stars 后 |

---

## 后续维护

- 定期检查 PR 状态，及时回复 reviewer 的评论
- 如果 PR 被要求修改，按照 reviewer 的意见调整后重新提交
- 每次仓库有重大更新时，可以考虑向新的 awesome-list 投稿
