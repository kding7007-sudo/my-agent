# Knowledge Unit 字段与存储契约 v2.0

本文件是 `04-knowledge/units/**/*.md` 的唯一字段与 frontmatter 存储权威。15 类 KU 为 `person`、`family`、`institution`、`polity`、`civilization`、`culture`、`place`、`building`、`work`、`publication`、`archive`、`term`、`notion`、`event`、`procedure`；structure node、claim 和 Cluster 不使用 KU `type`。

## 一、机械必需字段

以下字段与 `scripts/audit_repo.py` 的 `REQUIRED_FIELDS` 一致，缺失属于结构错误：

```yaml
title: 中文名（English Name）
name_en: English Name
type: person | family | institution | polity | civilization | culture | place | building | work | publication | archive | term | notion | event | procedure
sources:
  - <source-record>
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: low | medium | high
consensus: confirmed | disputed | tentative
source_count: 1
version: 1
```

推荐字段为 `sub_type`、`tags`。`last_verified` 与 `review_due` 是条件字段：只在有实际验证事件或明确复查安排时填写，未发生则不写、不编造日期。`verification_level` 在 `consensus != tentative` 时必须存在。`evidence_status` 是**派生字段、不手填**（见第七节）。`primary_domain`、`primary_dimension`、`primary_theme` 与 `topic_memberships` 是五级层级的目标字段，但历史未回填属于研究债务，不冒充 P0 schema error。

## 二、可选字段组

可选字段只在有真实内容时写入；不得用空占位制造“完整”。空数组在 schema 明确允许集合值时合法。

```yaml
sub_type:
tags: []
disambiguation:
doc_id:

name_original:
language_original:
script_original:
name_latinized:
name_ascii:
name_zh:
aliases: []
authority_sources: []
translation_status:
translation_note:

verification_level: L1 | L2 | L3 | L4 | L5 | L6 | L7
verification_methods: []
last_verified: YYYY-MM-DD   # 条件字段：只有实际验证事件发生后才填写
review_due: YYYY-MM-DD      # 条件字段：只有明确复查安排时才填写，不制造日期

primary_domain:
secondary_domains: []
primary_dimension:
secondary_dimensions: []
primary_theme:
secondary_themes: []
role_in_theme:
topic_memberships: []
hierarchy_scope_note:

relations: []
weak_associations: []
related: []              # 只作历史兼容，不是正式 relation 权威
conflicts: []            # 只作历史兼容；现行冲突记录在 work package
```

层级值与 membership role 见 `hierarchy-field.md`；正式 relation 类型见 `relation-types.md`。验证状态的晋级与写回只遵循 `.agents/skills/03-verification/verify/SKILL.md`，本文件不建立第二套状态裁决。

## 三、来源结构

`sources` 是来源绑定列表，`source_count` 必须等于实际去重后绑定的条目数，不使用增量猜测：

```yaml
sources:
  - citation: "Chicago 17th 可引用条目"
    location: "chapter / page / figure / source span"
    evidence_ref:
      doc_id: "2017-lima-book-of-circles"
      source_file: "02-sources/2017-lima-book-of-circles/05_Taxonomy_ZH.md"
      chapter_id: "05-taxonomy"
      chunk_id: null
```

- `evidence_ref.doc_id` 必须对应真实来源目录。
- `evidence_ref.source_file` 只能写真实存在的仓库路径，不得假设固定 `original.md`。
- 无法精确定位时不写伪路径，使用 `source_file_status: needs_precise_source_file` 并记录原因。
- citation 格式见 `citation.md`；文件路径不是来源主标识。

## 四、名称与身份

- `name_en` 优先取自原始来源或可审查权威来源；不得只根据 slug 静默推断。
- 来源确无英文名时，可由 Agent 明确转写或使用拼音罗马化，并在 `translation_note` 或工作包 decision 中记录依据与不确定性。
- `type` 是对象类别，不是唯一性依据；同一现实对象不得因类型标签差异重复建档。
- 文件命名、同名消歧和类型判断见 `taxonomy.md`。

## 五、类型专有内容

下列字段是语义建构提示，不是全库统一必需字段。只有来源支持时才写入；缺失默认是内容债务，不是机械结构故障。

| 类型 | 优先字段 |
|---|---|
| person | `birth_death`、`nationality`、`occupation`、`contribution_scope`、`representative_works`、`associated_institutions` |
| family | `family_name`、`family_type`、`origin_place`、`active_period`、`members`、`marriages`、`titles`、`patronage`、`properties` |
| institution | `official_name`、`institution_type`、`location`、`active_period`、`parent_institution`、`collections` |
| place | `modern_name`、`historical_names`、`coordinates`、`spatial_scope`、`administrative_context`、`related_events` |
| building | `building_type`、`location`、`architect`、`client`、`construction_period`、`materials`、`structure`、`function`、`current_status`、`associated_institution` |
| polity | `official_name`、`polity_type`、`territory`、`capital`、`active_period`、`predecessor`、`successor`、`associated_civilization` |
| civilization | `civilization_name`、`core_region`、`active_period`、`languages`、`writing_systems`、`associated_polities`、`predecessor_civilizations`、`successor_civilizations` |
| culture | `culture_name`、`core_region`、`active_period`、`languages`、`practices`、`beliefs`、`material_culture`、`artistic_styles`、`associated_polities`、`associated_civilizations` |
| work | `title_original`、`creator`、`year`、`medium`、`format`、`collection`、`image_assets`、`visual_features` |
| publication | `title_original`、`author`、`publication_year`、`publisher`、`doi`、`isbn`、`worldcat`、`archive_url`、`edition` |
| archive | `document_type`、`language`、`carrier`、`creator`、`recipient`、`date_created`、`edition`、`holding_institution`、`call_number`、`item_scope` |
| term | `term_original`、`term_zh`、`definition`、`scope_note`、`broader_terms`、`narrower_terms`、`related_terms` |
| notion | `notion_name`、`notion_zh`、`thesis`、`proponents`、`opponents`、`school_of_thought`、`key_texts`、`historical_context`、`related_notions` |
| procedure | `action_name`、`steps`、`inputs`、`outputs`、`constraints`、`example_works`、`historical_context` |
| event | `date`、`location`、`participants`、`cause`、`result`、`associated_works`、`source_basis` |

### sub_type 受控词表

`sub_type` 是类型内部细分，属受控词表；领域适配时可扩展，但新增 `sub_type` 值不晋升为新 `type`。

| type | 默认 sub_type 词表 |
|---|---|
| person | `natural_person`（领域角色子类由领域配置扩展） |
| family | `noble_family`、`lineage`、`branch`、`kinship_group` |
| institution | 领域相关（博物馆/图书馆/学校/出版社等，领域配置扩展） |
| polity | `country`、`empire`、`kingdom`、`dynasty`、`city_state`、`regime` |
| civilization | 领域相关（古文明/古典文明/文化圈，领域配置扩展） |
| culture | `material_culture`、`intangible_culture`、`cultural_sphere`、`cultural_tradition` |
| place | `city`、`town`、`village`、`geographical_region`、`natural_feature`、`archaeological_site` |
| building | `building`、`building_complex`、`interior_space`、`monument` |
| work | 领域相关（按媒介/形式，领域配置扩展） |
| publication | `monograph`、`journal_article`、`report`、`textbook`、`edited_volume`、`manifesto` |
| archive | `manuscript`、`correspondence`、`archival_series`、`document_group`、`unpublished_paper` |
| term | `concept_name`、`classification`、`design_principle`、`methodology`、`theoretical_framework` |
| notion | `doctrine`、`theory`、`ideology`、`school_of_thought`、`worldview`、`belief_system` |
| event | `historical_occurrence`、`bounded_movement`、`exhibition`、`discovery`、`experiment` |
| procedure | `manufacturing`、`design_method`、`process`、`workflow`、`analytical_method` |

> 领域相关子类（institution / civilization / work 等）在领域配置中定义，不预设；其余为通用默认。新增 `sub_type` 值走候选与晋升流程，不自动成为正式词表。

### 值的形式与未知三选一

字段值只写有据内容。无法确定时用三选一，不编造：

- **未核**：尚未核实，可写待核来源。
- **未载**：来源未记载该信息。
- **不适用**：该字段不适用于此对象（如古代作品无 ISBN）。

禁止：

1. 编造数值、日期、尺寸、金额。
2. 只有年份时补成完整日期（不补 1 月 1 日）。
3. 估值写成精确值（约数不写精确值）。
4. 空表或大批"暂无"冒充完整。
5. 用占位符（待补充 / TODO / TBD）替代未知三选一。

日期保留约年、范围、历法与不确定性；尺寸分别记录测量对象、项目、数值、单位；金额记录币种、时期、约定/实付性质。

## 六、文件与正文边界

1. 每个 KU 只有一组起止 `---` frontmatter，文件编码为 UTF-8。
2. 字段推荐顺序为身份 -> 分类 -> 来源 -> 层级 -> relation -> 生命周期 -> 验证；不得为了重排而制造无语义 diff。
3. 正文从 `## 描述`、`## 定义` 或 `body-template.md` 允许的类型章节开始，不残留第二段 YAML。
4. 正文与 frontmatter 的验证状态不得冲突；`## 相关知识元` 不能覆盖 relation index 的权威口径。
5. 字段、来源路径和 relation 涉及不同语义，不使用通用 normalize writer 猜测；正式修订先形成 exact change-set，再跑最近邻门禁。

## 七、状态诚实与派生字段

无人工工作流下，新建 KU 不得直接写为 `confirmed` 或 `externally_verified`。`confidence` 与 `consensus` 按实际判断填写，不得由来源数量或脚本分数自动晋级。`last_verified` 与 `review_due` 是条件字段：没有实际验证事件或明确复查安排时省略，不得编造日期。

`evidence_status` 是**派生字段、不手填**：

- 人只写证据（`sources` 与 evidence JSONL），不手填状态；`evidence_status` 由脚本回写。
- 回写入口：
  - `scripts/verify_apply_evidence.py`：从 evidence JSONL 的 `recommended_changes` 写回（evidence_status / confidence / consensus / verification_level / last_verified / updated / version）。
  - `scripts/derive_evidence_status.py`：全库派生 evidence_status——逐 KU 聚合其 evidence 取最低，无 evidence 的 KU 写 `unverified`。命令 `python scripts/derive_evidence_status.py --dry-run` → `--apply`。
- 派生边界与校验：`scripts/_evidence_policy.py`。

**等级顺序**（从低到高，取最低时用）：

```text
unverified < source_backed < partially_verified < externally_verified
```

`model_supported` 单列，不参与高低排序，只记录"模型支持、尚未人工核验"。

**取最低规则**（逐陈述 → 字段 → 整卡）：

1. 逐陈述：每条陈述按其证据算出它自己的 evidence_status。
2. 逐字段：一个字段由多条陈述支持时，取最低等级。
3. 整卡：所有字段的 evidence_status 取最低，作为整卡的 evidence_status。

聚合实现：`scripts/_evidence_policy.py` 的 `aggregate_evidence_status(entries)`；回写入口 `scripts/derive_evidence_status.py` 扫描全库 KU 与 evidence JSONL，逐 KU 聚合写回。

**无证据 → unverified / 有证据 → source_backed**：

- 没有证据的 KU 派生为 `unverified`，由 `derive_evidence_status.py` 回写，不需要人手填默认值。
- 有证据（至少一个来源支持）的 KU 至少派生为 `source_backed`。

单一来源、QID 或脚本分数不得自动晋级到 `externally_verified`；派生边界见 `_evidence_policy.py` 与 `verify_apply_evidence.py`。证据不足时保留 `needs_evidence`、`external_not_found`、`unresolved` 或 `deferred`。

**last_verified 写入条件**：

- `last_verified` 只在真实验证写回发生时由 `verify_apply_evidence.py --apply` 写入，值取本次写回日期。
- 它代表"本次验证写回动作"发生，不代表"完整验证了 KU 的全部字段"；验证范围由 `verification_level` 与正文「证据范围」（claim_scope）表达。
- 未发生验证写回时不写；`review_due` 保持不写，不制造复查日期。

本文件是字段与存储的唯一权威；`taxonomy.md` 只承载命名、类型边界与正文展示提示，字段名、必填性、枚举与派生规则以本文件为准。

## 八、验收

- 必需字段、枚举、type/目录与 source path 通过 `python scripts/audit_repo.py --summary`。
- `source_count` 与真实绑定来源一致。
- `required_field_missing` 不新增；推荐字段和类型专有内容缺口进入研究债务。
- 层级映射、relation mirror 和验证正文不与各自权威索引冲突。

## 九、一条信息只在一层（第四步审查确立，2026-12-03）

- 关系类信息（亲缘、师承、创作者、成员、提出者、发现者等）只写在 `## 关系` 与 frontmatter `relations`，不得写进 `## 知识主体` 或其他内容字段。
- 内容层字段只写对象自身属性；`contribution_scope` 等字段不得承载"提出/发现/系统总结"等关系语义。
- `associated_*` 字段只用于真实 KU 链接；只持有数量或描述时不得使用关联字段名。
- `## 验证状态` 是 verify 写回后的展示节；未发生验证写回的 KU 不出现该节。audit 已按 `last_verified` 或 `evidence_status != unverified` 判定条件（2026-12-03 确认）。

> 对应实例问题见 `06-runtime/governance/step4-boundary-review.md`。
