# Claim / Evidence 治理契约

claim 属于断言与证据层，不是 Knowledge Unit。claim 必须绑定来源跨度或保持
`needs_evidence`；脚本不得裁决 claim 真伪。

## Claim 类型

```text
factual_claim
interpretive_claim
synthetic_claim
evaluative_claim
contested_claim
historiographic_claim
```

## Claim 字段（claim-registry.yml 每条）

claim 属于断言与证据层，不是 KU。每条 claim 的字段：

```yaml
claim_id: claim-YYYY-NNN          # 稳定 ID
claim_type: factual | interpretive | synthetic | evaluative | contested | historiographic
statement_zh: 中文陈述             # 单条可验证命题
statement_en: English statement
subject_ku: 04-knowledge/units/<type>/<slug>.md   # 关于哪个 KU（可选）
claim_scope: entity_identity_only | ...           # 见 Evidence Envelope 的 claim_scope 取值
sources:
  - source_id: <实际来源 ID>
    citation: <Chicago 17th 可引用条目>
    location: <chapter / page / span>
supports: []                      # 支持的其他 claim_id
supported_by: []                  # 支持本 claim 的 evidence_id 或 existing-KU 路径
status: needs_evidence | source_backed | disputed | confirmed
confidence: low | medium | high
consensus: tentative | disputed | confirmed
```

- `claim_id` 是稳定 ID；`statement_zh` / `statement_en` 是单条可验证命题，不是段落叙述。
- `claim_scope` 决定该 claim 允许什么等级的证据；取值与判定见下节。
- `supports` 只绑定 claim/evidence；`supported_by` 只绑定 evidence_id 或 existing-KU 路径，不得混写。
- claim 必须绑定来源跨度或保持 `needs_evidence`；脚本不得裁决 claim 真伪。

## 语义判读边界

判断"证据是否支持 claim"是 Agent 的语义裁决，脚本只做机械匹配。

- **脚本能做**：名称匹配、字段匹配、生成 `match_quality`（strong/medium/weak/none）、`match_score`、`verified_fields`、`conflicting_fields`、`blocking_reason`，以及按 `_evidence_policy.py` 分级（L1/L2/L3）。
- **Agent 必须做**：判断证据的**语义内容**是否真的支持 claim，而不只看名称或 QID 命中；判断冲突字段是否真的矛盾；裁决 interpretive / synthetic / evaluative / contested / historiographic claim 的外部确认。
- **触发条件**：`match_quality` 为 strong/medium 且无 `blocking_reason` 时才可进入推荐；weak/none 或存在冲突时保持 `needs_evidence` 或路由 `reconcile`。
- 数量、QID、脚本分数、来源数增加都不授权提升 confidence/consensus；单一 `entity_identity_only`/`term_existence`/`event_identity_only`/`bibliographic_hint` evidence 最高只能推荐 `partially_verified`。

## 当前 Evidence Envelope

```yaml
evidence_id: optional-on-collect        # apply 时如缺失则由输入与目标稳定派生
ku_path: 04-knowledge/units/<type>/<slug>.md
claim_id: optional
relation_id: optional
platform: string
source_type: string
source_authority: string
source_independence_group: string       # 共享生态使用同一组，例如 wikimedia
url: optional
source_span: optional
claim_scope: entity_identity_only | term_existence | event_identity_only | bibliographic_hint | basic_fact | bibliographic_fact | source_claim | domain_relevance | historiographic_claim | interpretive_claim | synthetic_claim | evaluative_claim | contested_claim
claim_target: string
match_quality: strong | medium | weak | none
match_score: number
verified_fields: []
conflicting_fields: []
blocking_reason: optional
recommended_changes: {}
reviewer: optional
notes: optional
```

`verification_level` 只使用 `L1`–`L7` 表示验证渠道级联；
`evidence_status` 使用 `unverified / source_backed / partially_verified /
externally_verified / model_supported`。两者不得再使用同名的两套枚举。

## 写回与日志

```text
collect -> evidence JSONL -> risk route -> dry-run -> atomic apply
```

- `verification-log.md` 只记录成功提交的 `evidence_id`、target、claim scope、verification level、outcome、reviewer 和 evidence file。
- blocked/failed 不进入成功日志，也不得把批次标记为 completed。
- Wikipedia 与 Wikidata 同属 `wikimedia`，不能互相充当独立第二来源。
- `confidence: high`、`consensus: confirmed` 和复杂 claim 的外部确认都需要 Agent 语义裁决；数量、QID 或脚本分数不授权晋升。
- `supports` 只绑定 evidence/claim；`supported_by` 只绑定 existing-KU 路径，不得混写。

confidence、consensus 与 claim scope 的执行裁决统一路由 `verify`，本文件不复制第二套阈值。

## 第四步审查规则（2026-12-03）

- 最高级 claim（最早/首个/第一）必须有多独立来源支撑才可脱离 tentative；单源时保持 `source_backed` / `tentative`，绝对性标「不可判」。
- `source_count` 计绑定来源记录数，不等于独立来源数；独立性由 `source_independence_group` 判断。同一著作的不同章节不构成独立来源。
