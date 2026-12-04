# novel claim 候选的写回规则（草案 v0.1）

> 状态：草案，供裁定。`待裁定` 各条未定前不执行任何 `04-knowledge` 写入。
> 范围：`design-history-prehistory` 与 `design-history-early-civilizations` 两包中
> `payload.knowledge_match.status = novel` 的 `claim` 候选，共 21 条（第 1 章 6、第 2 章 15）。

## 1. 事实前提

- `scripts/verify_apply_evidence.py` 只做 evidence → KU。要求 `ku_path` 指向真实存在的
  `04-knowledge/units/**/*.md`；缺宿主即 `BLOCKED: missing KU`（本轮实测）。
- novel claim 没有宿主 KU，也没有 `claim-registry.yml` 条目，因此**不经任何登记步骤就无法写回**。
- 同批 12 条 `existing_target` 候选已终结为 `no_delta`（见 `candidate-decision-ledger.jsonl`），
  不属本规则范围。

## 2. 三段式路径（人工裁决与脚本边界分开）

### S1 裁定归属（Agent 起草，人工核准）

每条 novel claim 先归入以下一种，写入候选裁决账本：

| 归属 | 判据 | 后续 |
|---|---|---|
| `merge` | 与既有 KU 的同主题陈述实质相同，仅表述更细 | 记为既有 KU 的新 claim |
| `new_unit` | 需要新知识元承载（新人物/文化/术语/事件等） | 新建 KU + 新 claim |
| `context_only` | 仅为论证背景、例证或过渡，不构成可验证命题 | `rejected` 或 `deferred`，理由写清 |

判据只认章内跨度与既有 KU 的语义对照，不因"出现在书里"就当命题入库。

### S2 登记（改 `04-knowledge`，逐条留痕）

新增 claim 时只允许写以下字段，且初值固定：

```yaml
claim_id: claim-2026-0NN        # 续现有最大号，不复用、不跳号
claim_type: factual_claim | interpretive_claim | contested_claim | historiographic_claim
statement_zh: <单条可验证命题>
statement_en: <同义英文>
subject_ku: 04-knowledge/units/<type>/<slug>.md
claim_scope: basic_fact | interpretive_claim | contested_claim | historiographic_claim
sources:
  - source_id: design-history-<doc_id>
    citation: <Chicago 17th 条目>
    location: <章 / 节 / 行跨度>
supports: []
supported_by: []                # 留空等证据，不得预填
status: needs_evidence          # 未取到证据前固定此值
confidence: low | medium        # 不得给 high
consensus: tentative
```

新建 KU 时同时写 `sources`、`evidence_status: unverified`、`confidence: low|medium`、
`consensus: tentative`、`version: 1`，正文只写章内可核内容，不引入外部史实。

### S3 证据（脚本）

登记完成后按 `collect → evidence JSONL → --dry-run → --apply` 走
`scripts/verify_apply_evidence.py`。证据行 `source_independence_group` 一律 `design-history`；
单源最高 `source_backed` / `tentative`。

## 3. 硬约束

1. 脚本不裁决真伪；claim 必须绑定来源跨度或保持 `needs_evidence`。
2. 候选账本（`03-processing/**/candidate-ledger.jsonl`）只读。裁决只经
   `06-runtime/automation/<pkg>/candidate-decision-ledger.jsonl` 追加迁移，否则破坏
   字节前缀与 `manifest.output_hashes`。
3. `applied` / `no_delta` 必须配 `decision.status = approved`（`build_discovery_index.py:137` 强制）。
4. 同著作不同章节不构成独立来源；分组写法已由 `INDEPENDENCE_GROUP_ALIASES` 归并。
5. 争议型命题（本批如"奥贝德陶轮起源假说""撒哈拉以南冶铁起源争论""印度河印章功能假说"）
   `claim_type` 取 `contested_claim` 或 `historiographic_claim`，不得当作 `factual_claim` 提升。

## 4. 分批与验收

- 按章分批，每批 ≤10 条：第 1 章 6 条先行，第 2 章 15 条分两批。
- 每批收尾：`validate_processing_package.py` 四包 `valid: true`、`pre_commit_check.py` 0 findings、
  派生五文件按序刷新、`tests/` 全绿。

## 5. 待裁定

1. 是否授权 Agent 直接创建 `04-knowledge/units/**/*.md`（`new_unit` 路径），还是只允许起草、由人工落盘。
2. `claim_id` 号段：是否从 `claim-2026-013` 连续分配。
3. `context_only` 的默认终态用 `rejected` 还是 `deferred`（前者计入无效，后者留在队列）。
