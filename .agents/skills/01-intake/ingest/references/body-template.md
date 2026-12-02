# 知识元正文模板 v5.0

> 当前正文模板只适用于 15 类 KU：person / family / institution / polity / civilization / culture / place / building / work / publication / archive / term / notion / event / procedure。旧 ideas / concepts / techniques / cases 不再作为 KU 类型。
>
> 字段名、必填性与枚举的唯一权威是 `knowledge-unit-field-contract.md`；本文件只定义正文结构与各节验收标准。

## 一、内容五节

所有 KU 正文包含五节。**一条信息只写在一节，不跨节重复。**

| 节 | 职责 | 不应写入 |
|---|---|---|
| `## 描述` | 中英双语的对象定义、范围与本体系相关性 | 关系、评价、来源细节 |
| `## 知识主体` | 按类型填写的对象专有事实 | 关系、来源评述、评价 |
| `## 来源语境` | 这些知识来自哪些来源、在什么语境下记载 | 对象本身的专有事实 |
| `## 评价与争议` | 不同来源的评价、争议点、待裁决问题 | 已被来源确证的客观事实 |
| `## 关系` | 与其他知识元的正式关系、待证关系、弱关联 | 对象属性、定义 |

**关系类信息不得写进内容字段**：`## 知识主体` 只写对象本身的事实；任何"与 X 有关"的联系只出现在 `## 关系`。`## 评价与争议` 写"来源怎么看"，`## 知识主体` 写"对象是什么"。

层级归属（`primary_domain` / `primary_dimension` / `primary_theme` / `topic_memberships`）写在 frontmatter，不在正文重复。验证状态写在 frontmatter（`evidence_status` 派生、`last_verified` / `review_due` 条件字段），不在正文重复。

## 二、各节模板

```markdown
## 描述

**中文：** <1-3 句，对象是谁/是什么、基本范围、主要特征与边界。>
**English:** <与中文语义对等的英文描述，同样的限定。>

## 知识主体

<按类型填写专有字段；只写对象本身的事实。>

## 来源语境

<这些知识来自哪些来源，在什么语境下记载；区分原书记载与外部补充，区分已读与仅书目线索。>

## 评价与争议

<不同来源的评价、争议点、待裁决问题；区分来源评价与研究分析。>

## 关系

<与其他知识元的正式关系、待证关系、弱关联；正式关系以 relation-index.yml 为准。>
```

## 三、各节验收标准

### `## 描述`

- 中文描述 1-3 句，说明对象边界与本体系相关性；英文描述与中文语义对等，不是逐字机器翻译。
- 不含关系、不含评价、不含来源细节；只定义对象是谁/是什么。
- 不得用空泛套话（"具有重要意义"）替代对象内容。

### `## 知识主体`

- 按字段契约的该类型专有字段展开事实，不得用空泛摘要替代。
- 只写对象本身的事实；不含关系断言、来源评述、价值判断。
- 每个值有据；缺值用"未核／未载／不适用"三选一，不得编造。

### `## 来源语境`

- 说明每个事实的支持来源及其语境；区分原书记载、外部补充、已读与仅书目线索。
- 不重复 frontmatter 的 `sources` 清单，只说明语境与范围。
- 来源范围说明可以限定结论，但不能替代对象内容。

### `## 评价与争议`

- 记录不同来源的评价与争议点；区分来源评价（有据的他人评价）与研究分析（Agent 的分析）。
- 无争议时写"无"或省略本节；不为了格式完整编造争议。
- 待裁决问题保留不确定状态，不伪装成已解决。

### `## 关系`

- 只写关系；正式关系以 `relation-index.yml` 与 frontmatter `relations` 镜像为准，本节是展示，不得覆盖权威口径。
- 待证关系、弱关联与正式关系分开标注，不混写。
- 关系类信息不得出现在其他四节。

## 四、类型专有内容提示

### person

```markdown
## 知识主体

- **birth_death**:
- **nationality**:
- **occupation**:
- **contribution_scope**:
- **representative_works**:
- **associated_institutions**:
```

### family

```markdown
## 知识主体

- **family_name**:
- **family_type**:
- **origin_place**:
- **active_period**:
- **members**:
- **marriages**:
- **titles**:
- **patronage**:
- **properties**:
```

### institution

```markdown
## 知识主体

- **official_name**:
- **institution_type**:
- **location**:
- **active_period**:
- **parent_institution**:
- **collections**:
```

### polity

```markdown
## 知识主体

- **official_name**:
- **polity_type**:
- **territory**:
- **capital**:
- **active_period**:
- **predecessor**:
- **successor**:
- **associated_civilization**:
```

### civilization

```markdown
## 知识主体

- **civilization_name**:
- **core_region**:
- **active_period**:
- **languages**:
- **writing_systems**:
- **associated_polities**:
- **predecessor_civilizations**:
- **successor_civilizations**:
```

### culture

```markdown
## 知识主体

- **culture_name**:
- **core_region**:
- **active_period**:
- **languages**:
- **practices**:
- **beliefs**:
- **material_culture**:
- **artistic_styles**:
- **associated_polities**:
- **associated_civilizations**:
```

### place

```markdown
## 知识主体

- **modern_name**:
- **historical_names**:
- **coordinates**:
- **spatial_scope**:
- **administrative_context**:
- **related_events**:
```

### building

```markdown
## 知识主体

- **building_type**:
- **location**:
- **architect**:
- **client**:
- **construction_period**:
- **materials**:
- **structure**:
- **function**:
- **current_status**:
- **associated_institution**:
```

### work

```markdown
## 知识主体

- **title_original**:
- **creator**:
- **year**:
- **medium**:
- **format**:
- **collection**:
- **image_assets**:
- **visual_features**:
```

### publication

```markdown
## 知识主体

- **title_original**:
- **author**:
- **publication_year**:
- **publisher**:
- **doi**:
- **isbn**:
- **worldcat**:
- **archive_url**:
- **edition**:
```

### archive

```markdown
## 知识主体

- **document_type**:
- **language**:
- **carrier**:
- **creator**:
- **recipient**:
- **date_created**:
- **edition**:
- **holding_institution**:
- **call_number**:
- **item_scope**:
```

### term

```markdown
## 知识主体

- **term_original**:
- **term_zh**:
- **definition**:
- **scope_note**:
- **broader_terms**:
- **narrower_terms**:
- **related_terms**:
```

### notion

```markdown
## 知识主体

- **notion_name**:
- **notion_zh**:
- **thesis**:
- **proponents**:
- **opponents**:
- **school_of_thought**:
- **key_texts**:
- **historical_context**:
- **related_notions**:
```

### procedure

```markdown
## 知识主体

- **action_name**:
- **steps**:
- **inputs**:
- **outputs**:
- **constraints**:
- **example_works**:
- **historical_context**:
```

### event

```markdown
## 知识主体

- **date**:
- **location**:
- **participants**:
- **cause**:
- **result**:
- **associated_works**:
- **source_basis**:
```

## 五、易错清单

1. 禁止使用旧类型 ideas / concepts / techniques / cases。
2. 禁止把 claim 写成 KU 正文。
3. 禁止把 structure node 写成 KU 正文。
4. 禁止将 `related` 当作正式关系证据。
5. 禁止因 Wikipedia / Wikidata 无结果删除或否定 KU。
6. 禁止输出中的解释性概括直接回填为 KU 事实。
7. 关系类信息只写在 `## 关系`，不得写进 `## 知识主体` 或其他节。
8. 一条信息只写在一节，不跨节重复。
