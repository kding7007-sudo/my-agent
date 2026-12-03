# Taxonomy Registry — 类型体系成长注册表 v7.0（通用模板）

本文件定义知识库的知识元类型注册规则。当前为通用模板：15 类基础类型与 4 类结构节点是域中立的默认集合；具体领域可在不改变生命周期和审查协议的前提下扩展。

## 一、设计原则

1. **基础类型先行**：15 类 knowledge unit，4 类 structure node；Cluster 属于发现候选，不是结构类型。
2. **发现优先于预设**：新类型必须来自摄入、查询、审查中的反复结构性需求。
3. **类型晋升有证据**：候选类型必须证明现有类型无法清晰表达其语义角色。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录（见 `06-runtime/governance/taxonomy-migration-map.json`）。
5. **领域可替换**：不同垂直领域可扩展不同类型，但共享同一套生命周期和审查协议。

## 二、Knowledge Units（15 类基础类型）

| 目录 | type | 角色 | 判断问题 |
|------|------|------|---------|
| `persons/` | `person` | 可被指认为个人的行动者 | 这是某个人吗？ |
| `families/` | `family` | 有据家族、支系或亲缘集团 | 这是一个家族/支系，而不是个人或正式组织吗？ |
| `institutions/` | `institution` | 具有组织结构或制度目标的实体（不含政治实体） | 这是组织而不是个人、家族或政权吗？ |
| `polities/` | `polity` | 具有政权、领土或制度边界的政治实体 | 这是国家、帝国、王朝、城邦或具体政权吗？ |
| `civilizations/` | `civilization` | 跨政权、跨地域的长期政治—社会—制度综合体 | 这是强调政治—社会组织与制度形态的文明吗？ |
| `cultures/` | `culture` | 跨地域或跨群体共享的精神—符号—习俗—生活方式体系 | 这是强调精神—符号—习俗—生活方式的"文化"吗？ |
| `places/` | `place` | 纯地理坐标或空间位置 | 这是地理地点，而不是政权、文明、文化或建筑吗？ |
| `buildings/` | `building` | 建筑、建筑群或内部空间等建成空间载体 | 这是可居住/使用的建筑空间，而不是机构或可移动作品吗？ |
| `works/` | `work` | 可被观看、使用或分析的人造对象 | 这是被创作出来的实体对象吗？ |
| `publications/` | `publication` | 已出版且具有书目身份的文本 | 这是已出版的图书、论文或报告吗？ |
| `archives/` | `archive` | 档案、手稿、信件、档案系列及未刊文献 | 这是档案/未刊文献或文献组，而不是已出版物吗？ |
| `terms/` | `term` | 稳定的概念名称、术语、分类或原则 | 这是在回答"这个词指什么"吗？ |
| `notions/` | `notion` | 成体系的思想、学说、理论、意识形态或世界观 | 这是"这套思想主张什么"，而不是词汇或单条断言吗？ |
| `events/` | `event` | 特定时间、地点、参与者的发生项 | 这是可定位的历史发生项吗？ |
| `procedures/` | `procedure` | 可执行、复用或传授的操作性知识 | 这是在回答"怎么做"吗？ |

> 15 类是通用默认集合，不是永久上限。增删类型必须走候选与晋升流程，并同步脚本和测试。

### 类型边界

1. **person / family / institution**：person 是单个自然人；family 是有据亲缘集团或支系，不以同姓或受雇推定成员；institution 是有组织结构和制度目标的非政治组织（博物馆、大学、公司、协会等）。家族企业若形成正式组织，组织本身归 institution，亲缘集团归 family。
2. **institution / polity**：institution 不含国家、帝国、王朝、城邦等政治实体；这些归 polity。政府机关、部门、政党、协会归 institution，国家/政权归 polity。
3. **civilization / culture**：civilization 强调政治—社会组织、城市化、国家、文字等制度形态；culture 强调精神—符号—习俗—生活方式，例如物质文化、信仰传统、艺术风格、日常习俗。两者可并存：同一人群的"文明"（制度）与"文化"（精神生活）分别建档，用 relations 连接，不合并。
4. **culture / term**：culture 是具体文化传统、文化圈或文化实践；"文化"作为抽象概念本身归 term（`culture`）。具体文化圈（如"两河流域文化"）归 culture，抽象概念归 term。
5. **institution / building**：机构是有组织结构的实体；建筑是空间载体。同名时用后缀消歧，例如 `british-museum.md`（机构）与 `british-museum-building.md`（建筑）。
6. **publication / archive**：publication 是已出版、具有书目身份的文本（图书、论文、报告等）；archive 是档案、手稿、信件、档案系列和未刊文献。已出版图书即使被当作来源使用，也归 publication；信件、手稿和档案系列归 archive。一个文献组含已出版条目时，组本身归 archive，组内已出版物可另立 publication。已出版的档案目录、书信集或文献汇编归 publication；其中的档案原件与未刊信件归 archive。
7. **place / building / polity / civilization / culture**：place 只放纯地理或空间指代（河流、山脉、地理区域、城市位置）；building 放建筑、建筑群和内部空间；政权归 polity，文明归 civilization，文化归 culture。城市作为地理指代归 place；市政机构归 institution；国家作为政权归 polity，其领土作为地理指代归 place；同名用后缀消歧。
8. **work / building**：work 是可观看、使用或分析的可移动或独立人造对象；建筑、建筑群和内部空间归 building，不因"人造"自动归 work。建筑图纸、模型和设计图归 work；建筑本身归 building。
9. **family / polity（王朝）**：family 是亲缘集团；polity 是拥有统治结构的具体政权。王朝作为政权归 polity；家族本身归 family。同一名称可分别建档（如 `medici-family.md` 与 `medici-dynasty.md`），用 relations 连接。
10. **work / publication**：以书目身份（出版社、年份、ISBN/DOI、版次）为主的文本归 publication；以物件、视觉或设计身份为主的独立对象归 work。一本书若书目身份为主归 publication，若物理/视觉对象为主归 work；同一对象不重复建档时，用 relations 连接。
11. **work / archive**：archive 是档案、文献记录或文献组；work 是独立创作的可视/物质对象。草图、手稿若属于档案系列或文献组归 archive；若作为独立作品研究归 work。
12. **event / topic**：event 必须可定位到具体时间、地点和参与者；跨时段运动、改革、时期或研究问题归 topic/theme，不归 event。
13. **event / procedure**：event 是一次性发生；procedure 是可重复、可传授的操作知识。项目有明确起止和参与者时归 event；方法、流程或惯例归 procedure。
14. **term / notion / claim**：term 是词汇层面的概念名称、术语、分类（"这个词指什么"）；notion 是成体系的思想、学说、理论或意识形态（"这套思想主张什么"）；claim 是单条断言（"A 关于 B 说了什么"，存 `claim-registry.yml`，不是 KU）。零散想法归 claim；成体系思想归 notion；词汇概念归 term。不得把成体系的思想塞进 term，也不得把术语当 notion。
15. **term / 具体对象**：term 是概念、类别或原则；具体对象按实际类型归 publication、work、archive、building、institution、family、polity、civilization、culture 或 event。例如 `statistical-atlas.md`（术语）与具体图集条目分开；`civilization.md`（概念）与 `sumerian-civilization.md`（具体文明）分开；`culture.md`（概念）与 `sumerian-culture.md`（具体文化）分开。
16. **notion / work / publication**：notion 是思想内容；承载思想的文本（一本书、一篇论文）归 publication，承载思想的器物归 work，思想本身归 notion。三者可并存，用 relations 连接。
17. **event / family（婚姻）**：婚姻本身是人物或家族之间的关系，不单独建 event；只有具备独立历史意义、可定位的婚礼或婚姻事件才归 event。

### 边界判定顺序

按以下顺序判断，命中即停：

1. 单个自然人 → `person`
2. 亲缘集团或支系 → `family`
3. 拥有主权、领土或统治结构的政治实体 → `polity`
4. 强调政治—社会—制度形态的文明 → `civilization`
5. 强调精神—符号—习俗—生活方式的文化 → `culture`
6. 有组织结构的非政治组织 → `institution`
7. 建筑、建筑群或内部空间 → `building`
8. 纯地理或空间指代 → `place`
9. 已出版且具书目身份的文本 → `publication`
10. 档案、手稿、信件、文献组或未刊文献 → `archive`
11. 可观看、使用或分析的可移动/独立人造对象 → `work`
12. 词汇层面的概念名称、术语、分类 → `term`
13. 成体系的思想、学说、理论、意识形态 → `notion`
14. 可重复、可传授的操作知识 → `procedure`
15. 可定位的具体发生项 → `event`

**并列时的比较规则**：已出版文本优先 `publication`；档案记录或文献组优先 `archive`；独立物件优先 `work`；建筑空间优先 `building`；主权实体优先 `polity`；制度综合体优先 `civilization`；精神—符号—习俗体系优先 `culture`；组织优先 `institution`；亲缘集团优先 `family`；词汇概念优先 `term`；成体系思想优先 `notion`。无法裁决时保留 `disambiguation` 与关系，不强行合并。

### place / polity / civilization / culture 的拆分规则

1. **place**：纯地理或空间指代，例如河流、山脉、城市位置、自然区域；不承载政权、文明或文化身份。
2. **polity**：具体政治实体，例如国家、帝国、王朝、城邦、政权；必须有可识别的统治结构、领土范围和存续时段。
3. **civilization**：跨政权、跨地域的政治—社会—制度综合体，例如中华文明、古埃及文明、苏美尔文明；通常组织多个 polity，但不等同于其中任一政权。
4. **culture**：跨地域或跨群体共享的精神—符号—习俗—生活方式体系，例如物质文化、信仰传统、艺术风格、饮食习俗；不与 civilization 或 polity 合并。
5. 同一名称多义时，项目主用义使用裸名；其他义使用限定后缀，并在 `disambiguation` 字段记录。本项目约定：`china.md`、`egypt.md` 等裸名归 `polity`；文明使用 `chinese-civilization.md` 等具名条目；文化使用 `chinese-culture.md` 等具名条目；纯地理义使用 `china-region.md` 等限定名。

## 三、Structure Nodes（4 类）

| 目录 | node_type | 角色 | 判断规则 |
|------|-----------|------|---------|
| `structure/domains/` | `domain` | Level 1 总问题域 | 能独立提出问题并组织多个维度 |
| `structure/dimensions/` | `dimension` | Level 2 分析维度 | 域内的稳定分析轴 |
| `structure/themes/` | `theme` | Level 3 稳定问题群 | 由多个可研究问题组成的问题群 |
| `structure/topics/` | `topic` | Level 4 可研究问题 | 组织多类 KU 材料的具体问题 |

> structure node 不是 knowledge unit。如果一个对象可包含多个 unit，应提升为 structure node。
> canonical hierarchy 为 domain -> dimension -> theme -> topic -> KU。Cluster 仅存在于 discovery candidate/work package，可对任意层级形成召回信号，但不能作为正式 structure node。

## 四、Assertion & Evidence 层

| 元素 | 存储 | 格式 |
|------|------|------|
| `claim` | `quality/claim-registry.yml` | YAML |
| `evidence` | `quality/` | JSON |
| `source` | 嵌入 claim/evidence | 内联 |
| `citation` | 嵌入 source | 按项目选择的引用规范 |

> claim 不作为 knowledge unit 目录存在。

## 五、废弃类型映射

| 旧 type | 新 type | 迁移日期 |
|---------|---------|---------|
| `concept` | `term` | 2026-05-08 |
| `technique` | `procedure` 或 `term` | 2026-05-08 |
| `case` | `event` 或 `topic`（structure node） | 2026-05-08 |
| `idea` | `notion`（成体系思想/学说归 notion；零散单一想法作为 claim 处理，不是 KU 类型） | 2026-12-02 |
| `theme` | structure node（非 knowledge unit） | 2026-05-08 |
| `conflict` | frontmatter `conflicts` 字段或 quality/ | 2026-05-08 |

完整映射见 `06-runtime/governance/taxonomy-migration-map.json`。

## 六、Other 积累池

`other` 不是第 16 类，也不是任何类型的 `sub_type`，而是 15 类无法归入对象的积累池。

### 位置与统计边界

- 账本：`04-knowledge/structure/taxonomy/other-pool.jsonl`；一行一条完整记录。
- 不建 KU 卡，不进入 `04-knowledge/units/`，不计入 15 类类型统计、类型覆盖率和知识元数量。
- 已裁决记录保留在账本中，不删除；用 `status` 与 `resolution` 保留历史。

### 记录字段

```json
{
  "pool_id": "other-YYYY-MM-DD-NNN",
  "captured_at": "YYYY-MM-DD",
  "label": "中文名（English name）",
  "description": "对象是什么、为什么重要",
  "proposed_kind": "用于聚类的语义簇标签",
  "sources": [
    {"citation": "...", "location": "...", "doc_id": "...", "source_file": "...", "url": "..."}
  ],
  "agent_analysis": {
    "tried_types": ["work", "archive"],
    "why_not": "逐一说明 15 类为何不合适",
    "boundary_test": "与最接近类型的边界测试",
    "uncertainties": []
  },
  "status": "pooled",
  "resolution": {
    "decision": null,
    "reason": null,
    "decided_at": null,
    "decided_by": null
  }
}
```

`sources` 元素键：`citation`、`location`、`doc_id`、`source_file`、`url`；其中 `doc_id` / `source_file` / `url` 用于独立来源去重，`citation` / `location` 有则填写、无则省略。

`status` 取值：`pooled`（在池）、`reviewed_stay`（复核后继续留池）、`resolved_new_type`、`resolved_subtype`、`resolved_merged`（已裁决，终止计数）。

### 阈值与判断

- 同一 `proposed_kind` 的 active 记录（`pooled` + `reviewed_stay`）≥ 5 条，或该簇独立来源 ≥ 3 个，触发类型涌现判断。
- 独立来源按 `doc_id` / `source_file` / `url` 去重；`resolved_*` 不计入阈值。
- 判断结果只有四种：
  1. **新增类型**：走类型晋升流程，加入本注册表、目录、脚本与测试；池记录标 `resolved_new_type`。
  2. **新增子类**：加入对应类型的 `sub_type` 词表；池记录标 `resolved_subtype`。
  3. **并入现有类型**：按现有类型建卡或迁移；池记录标 `resolved_merged`。
  4. **继续留池**：标 `reviewed_stay`，写明理由、已尝试类型和下次复查条件。
- 机械统计入口：`python scripts/analyze_other_pool.py`；脚本只分组和计数，不做语义裁决。

### 边界

- 池不是结构节点、不是 claim、不是候选类型队列；它是"类型不可判定"的暂存账本。
- 不得为了清空池而强行归类；无法裁决时继续留池并写明理由。
- 同一对象不得同时建 KU 卡和池记录；裁决为现有类型后，池记录标 `resolved_merged` 并指向正式 KU。

## 七、边界审查结论（第四步，2026-12-03）

- **类型覆盖债务**：15 类中 8 类（family / institution / polity / place / building / work / publication / archive）尚无实例，属研究债务，不是契约缺陷；不参与发现层涌现，不编造实例。
- **notion / term / claim 边界复核通过**：`out-of-africa`（理论）为 notion；`three-age-system`（分类）为 term；`claim-2026-004` 是单条断言，不是 KU。
- **类型归属（已确认）**：`oldowan-culture` 归 `culture`（有遗址与物质遗存组合的考古学文化，与 `jomon-culture` 同类）；`term` 留给真正的术语。
- 完整审查见 `06-runtime/governance/step4-boundary-review.md`。
