<img width="2364" height="1773" alt="配图-B2B-design-md" src="https://github.com/user-attachments/assets/d1d106b7-501c-4a18-97cb-fcb077c94adf" />


# Mainstream B2B Design Systems → design.md 体系

将原始资料中的“国际 + 国内主流 B2B Design Systems”整理为可发布到 GitHub、可供设计师/开发者直接使用、并可被 Codex / Cursor / Trae 等工具稳定解析与复用的 `design.md` 条目集合（YAML frontmatter + 结构化 resources + link_health）。

## 使用方式
- 人类阅读：从下方索引进入每个系统的条目页
- 工具读取：解析每个条目 `design.md` 顶部 YAML frontmatter（`resources` / `link_health` / `last_verified`）

## DESIGN.md（可直接拷贝到项目里）
如果你的目标是“把设计规范直接落到工程里，让 AI 生成像素级一致的 UI”，请使用本仓库生成的 `design-md/<id>/DESIGN.md`：

1. 选择一个设计系统（例如 Ant Design）
2. 拷贝对应文件到你的项目根目录并命名为 `DESIGN.md`
3. 告诉 AI：让它严格按 `DESIGN.md` 指定的官方组件库与 Token 体系来构建页面

本仓库会把“选型/索引”与“工程落地（DESIGN.md）”拆开：
- `entries/<id>/design.md`：用于检索与选型的结构化条目（链接健康度、资源入口等）
- `design-md/<id>/DESIGN.md`：用于直接落地到工程的 DESIGN.md（安装、约束、Agent Prompt）

### 生成/更新 DESIGN.md
运行：

```bash
python scripts/generate_design_md.py --all
```

## 条目索引

### 🌐 国际（按原始表顺序）
| 名称 | 组织 | 条目 | 官网 | 深链 |
| --- | --- | --- | --- | --- |
| Salesforce Lightning Design System | Salesforce | [entries/salesforce-lightning-design-system/design.md](entries/salesforce-lightning-design-system/design.md) | https://www.lightningdesignsystem.com/ | https://www.lightningdesignsystem.com/2e1ef8501/p/755aff-components/b/1930c8 |
| IBM Carbon Design System | IBM | [entries/ibm-carbon-design-system/design.md](entries/ibm-carbon-design-system/design.md) | https://carbondesignsystem.com/ | https://carbondesignsystem.com/components/overview/components/ |
| Atlassian Design System | Atlassian | [entries/atlassian-design-system/design.md](entries/atlassian-design-system/design.md) | https://atlassian.design/ | https://atlassian.design/components |
| Microsoft Fluent Design System | Microsoft | [entries/microsoft-fluent-design-system/design.md](entries/microsoft-fluent-design-system/design.md) | https://fluent2.microsoft.design/ | https://fluent2.microsoft.design/components/web/react/ |
| Shopify Polaris | Shopify | [entries/shopify-polaris/design.md](entries/shopify-polaris/design.md) | https://polaris.shopify.com/ | https://shopify.dev/docs/api/app-home/web-components |
| Zendesk Garden | Zendesk | [entries/zendesk-garden/design.md](entries/zendesk-garden/design.md) | https://garden.zendesk.com/ | https://garden.zendesk.com/components |
| Adobe Spectrum | Adobe | [entries/adobe-spectrum/design.md](entries/adobe-spectrum/design.md) | https://spectrum.adobe.com/ | https://react-spectrum.adobe.com/getting-started |
| GitHub Primer | GitHub | [entries/github-primer/design.md](entries/github-primer/design.md) | https://primer.style/ | https://primer.style/product/ |

### 🇨🇳 国内（按原始表顺序）
| 名称 | 组织 | 条目 | 官网 | 深链 |
| --- | --- | --- | --- | --- |
| Ant Design | 阿里巴巴集团 | [entries/ant-design/design.md](entries/ant-design/design.md) | https://ant.design/ | https://ant.design/docs/spec/overview-cn |
| Fusion Design | 阿里巴巴集团 | [entries/fusion-design/design.md](entries/fusion-design/design.md) | https://fusion.design/ | https://fusion.design/pc/design-tokens?themeid=2 |
| Arco Design | 字节跳动 | [entries/arco-design/design.md](entries/arco-design/design.md) | https://arco.design/ | https://github.com/arco-design/arco-cli/tree/main |
| TDesign | 腾讯 | [entries/tdesign/design.md](entries/tdesign/design.md) | https://tdesign.tencent.com/ | https://tdesign.tencent.com/design/values |
| Semi Design | 字节跳动 | [entries/semi-design/design.md](entries/semi-design/design.md) | https://semi.design/ | https://semi.design/zh-CN/basic/tokens |

## Sources
- [Mainstream B2B Design Systems 原始资料.md](Mainstream%20B2B%20Design%20Systems%20%E5%8E%9F%E5%A7%8B%E8%B5%84%E6%96%99.md)
