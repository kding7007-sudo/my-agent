# 关系治理契约

## 权威与投影

```text
KU frontmatter.relations / claim bindings  正式关系断言
relation-types.yml                         唯一受控词表与 inverse 映射
relation-index.yml                         可重建 R2 投影
related / weak_associations                召回或排除信号，不是正式关系
```

正式关系必须包含受控 `relation_type`、有效 target，以及能支持该具体关系的
`evidence_ref` 或 `claim_id`。反向边可以由索引生成，但不得反向改写知识事实。

## 正式关系记录（9 列）

关系层与证据层严格分开。正式关系记录的核心是 9 列；证据通过 `claim_id` /
`source_id` 引用证据层，不内嵌 evidence 字段。

| 列 | 含义 | 必填 |
|---|---|---|
| `relation_id` | 稳定关系记录 ID | 是 |
| `subject_ku_id` | 主语 KU 端点（`04-knowledge/units/<type>/<slug>.md`） | 是 |
| `object_ku_id` | 宾语 KU 端点 | 是 |
| `predicate` | 受控谓词（`relation-types.yml` 的 relation_type） | 是 |
| `time` | 实际适用时间、约年或区间；不从端点日期推导 | 否 |
| `role` | 具体参与角色、创作职责或其他有据角色 | 否 |
| `scope` | 关系适用的作品、版本、部位、活动或事实范围 | 否 |
| `origin` | 来源类型：原书记载 / 外部来源 | 是 |
| `status` | `formal` / `pending` / `rejected`；待证或被否定项不能当正式事实 | 是 |

证据引用（不属于 9 列，指向证据层）：

- `claim_id`：支持本关系的 claim（存在 `claim-registry.yml`）。
- `source_id` / `source_span` / `source_file`：支持本关系的实际来源定位。

**分层边界**：关系层不内嵌 evidence 字段，不复制 claim 内容；只通过 `claim_id` /
`source_id` 引用。证据层（claim / evidence envelope）不内嵌 relation 字段。二者
只能互相引用，不能互相塞字段。

## 状态边界

| 状态 | 含义 | 动作 |
|---|---|---|
| `legacy_related` | 旧相关性记录 | 仅作召回，不自动转正 |
| `weak_inference` | 共现、相似或模型推断 | 保留在弱关联层 |
| `needs_evidence` | 类型可能成立但证据不足 | 路由 verify / source review |
| `evidence_backed_relation` | 类型、方向、端点和证据均已审查 | 可进入正式关系图 |
| `conflict` | 证据或端点互相矛盾 | 路由 reconcile |

## 类型化写回

```text
relation candidate
-> Agent 审查端点、方向、relation_type 与证据范围
-> approved exact apply plan
-> dry-run diff
-> map-driven relation apply
-> relation consistency + index rebuild
-> applied / no_delta / blocked
```

- 批量大小由语义连贯性、写回文件交集和 dry-run 可审阅性动态决定，不设固定5–10条窗口。
- 同一文件串行写回；互不相交的 evidence collect 可以并发。
- 每个 applied relation 必须反查 candidate、decision、evidence 和 apply result。
- 批次内一次性 Python writer 不是现行入口；稳定机械行为应进入受控执行器，历史代码由 Git 保存。

## 禁止

- 不从 `related`、正文链接、共享 tag、同章共现或 Cluster 自动生成正式关系。
- `weak_associations` 是排除信号，索引 fallback 不得重新升级。
- 不用脚本选择关系语义、方向、强度或作者责任。
- 不以关系数量、节点度数或健康分数提升 confidence / consensus。
- Domain、Dimension、Theme、Topic 与 KU 的组织归属使用 hierarchy membership；不得伪装成普通 relation，也不存在 Cluster membership 正式关系。

## 机械验收

- relation type 与 inverse 来自 `relation-types.yml`。
- target 存在，类型兼容，证据引用可解析。
- 显式关系可由 inverse/backlink 找回；派生边不覆盖权威输入。
- `relation-index.yml` 重建幂等，provenance manifest 与输出哈希一致。

## 第四步审查规则（2026-12-03）

- 正文 `## 关系` 中的每条关系必须镜像到 frontmatter `relations` 或由受控 inverse 生成；否则只能作为展示性文字，不得使用链接。
- 禁止指向不存在 KU 的链接；悬空链接按 P1 记录。
- `associated_person` 无受控 inverse：若需要目标侧反查，应改用有方向的 predicate（需扩词表）或在目标 KU 补显式关系。
