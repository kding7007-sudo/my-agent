# 知识元类型分类体系（Knowledge Unit Taxonomy）

> 完整定义以 `AGENTS.md` 与 `01-domain/` 为准。类型生命周期、新类型候选和晋升条件详见 `01-domain/taxonomy-registry.md`。
>
> 本文件只承载命名规范、类型边界与正文展示提示。**字段名、字段必填性、枚举与派生规则的唯一权威是 `knowledge-unit-field-contract.md`**；本文件不维护第二套字段名。
>
> 本文件的命名示例来自源项目（信息可视化史），作为通用模板时仅作示例；领域适配时按 `01-domain/` 配置替换示例，但 15 类 `type` 的集合与生命周期不变。

## 文件命名规范

知识元文件命名遵循以下规则（**必须严格遵守**）：

### 命名原则

英文优先、描述性、短横线分隔、目录自洽

### 各类型命名规则

```
# person（人物）：英文姓名转写（小写、短横线）
<firstname-lastname>.md
例：adam-dant.md、charles-joseph-minard.md

# family（家族）：家族或支系
<family-name>-family.md
例：aldobrandini-family.md、borghese-family.md
规则：有据亲缘集团或支系；单个人物归 person，正式组织归 institution。

# institution（机构）：非政治组织实体
<english-name-dashed>.md
例：british-library.md、metropolitan-museum-of-art.md
规则：博物馆、图书馆、档案馆、学校、报社、出版社等。区别于 polity（政治实体）。

# polity（政治实体）：国家/帝国/王朝/城邦/政权
<polity-name-dashed>.md
例：china.md、qin-dynasty.md、roman-empire.md
规则：具体政权；裸名给项目主用义。

# civilization（文明）：跨政权的政治—社会—制度综合体
<civilization-name-dashed>.md
例：chinese-civilization.md、ancient-egyptian-civilization.md、sumerian-civilization.md
规则：使用具名条目，避免与 polity 裸名混用。

# culture（文化）：跨地域/跨群体共享的精神—符号—习俗体系
<culture-name-dashed>-culture.md
例：sumerian-culture.md、chinese-culture.md
规则：使用具名条目，避免与 civilization（-civilization）和 polity 裸名混用。

# place（地点）：纯地理坐标点或空间位置
<english-place-name-dashed>.md
例：london.md、nile-river.md、yangtze-delta.md
规则：只放纯地理义，不承载政权、文明或文化身份。

# building（建筑）：建筑/建筑群/内部空间
<building-name-dashed>.md
例：british-museum-building.md、palazzo-farnese.md
规则：建筑归此类；机构本身归 institution，同名时加 -building 后缀消歧。

# work（作品）：作品英文名 + 年份后缀（YYYY 或 YYYY-YYYY）
<work-title-dashed>-<year>.md
例：alluvial-valley-mississippi-maps-1944.md
规则：有日期的作品必须带年份后缀；无日期的抽象作品可省略。

# publication（著作）：已出版文本的书名/文章名（无冗余后缀）
<title-dashed>.md
例：semiology-of-graphics.md
规则：目录已标识类型，文件名不得再带 -publication、-book、-article 等冗余后缀。

# archive（文献与档案）：档案/手稿/信件/文献组
<title-or-description-dashed>.md
例：patrons-and-painters-correspondence.md
规则：档案、手稿、信件、档案系列及未刊文献。

# term（术语）：概念/术语定义
<english-term-dashed>.md
例：choropleth-map.md、information-visualization.md
规则：词汇层面的概念名称、术语、分类。

# notion（观念）：成体系的思想/学说/理论/意识形态
<notion-name-dashed>.md
例：confucianism.md、enlightenment-rationalism.md
规则：思想、学说、理论、意识形态归此类；词汇概念归 term，零散想法归 claim。

# procedure（规程）：具体操作方法
<english-gerund-dashed>.md
例：choropleth-mapping.md、wood-engraving.md
规则：文件名优先使用动词/动作形式（mapping 非 map）。

# event（事件）：单一历史发生项
<event-description-dashed>.md
例：1854-broad-street-cholera-outbreak.md
规则：含日期的前置；可定位到特定时间、地点、参与者。

# claim（断言）：不作为知识元目录
claim 存储在 quality/claim-registry.yml 索引中。
```

### 命名禁忌（必须遵守）

```
1. 禁止使用 doc-id 前缀
2. 禁止在 publications 目录使用 -publication 后缀
3. 禁止使用中文拼音
4. 禁止使用空格（用短横线 - 代替）
5. 禁止使用特殊字符（只允许 a-z、0-9、连字符 -）
6. 禁止 type 值使用复数形式
7. 禁止在 works 目录的文件名中包含 -work/-product 后缀
8. 禁止在 procedures 目录的文件名中包含 -procedure/-method 后缀
9. 禁止在 places 目录的文件名中包含 -place/-location 后缀
```

### 同名区分规则

当同一概念出现在多个类型目录时，按以下规则区分：

| 类型组合 | 规则 |
|---------|------|
| term + procedure 同名 | 术语名保留 noun，操作过程用 action/gerund |
| term + place 同名 | place 用全地名或历史名消歧 |
| polity + civilization + culture + place 同名 | 政权用裸名，文明用 `-civilization`，文化用 `-culture`，地理用限定名 |
| 同一 type 内同名 | 必须为不同实体 |

### 年份后缀规则（works/events）

```
精确年份：-1858
年代范围：-1849-1854
世纪描述：19th-century-national-statistics-movement.md（用序数词非数字）
无具体日期的抽象作品可省略年份。
```

## 类型总览

```
Knowledge Units（15 类）
│
├── Person             ── 可被指认为个人的行动者
├── Family             ── 有据家族、支系或亲缘集团
├── Institution        ── 具有组织结构、制度目标的非政治组织
├── Polity             ── 国家/帝国/王朝/城邦等具体政治实体
├── Civilization       ── 跨政权、跨地域的政治—社会—制度综合体
├── Culture            ── 跨地域/跨群体共享的精神—符号—习俗体系
├── Place              ── 纯地理坐标点或空间位置
├── Building           ── 建筑、建筑群或内部空间等建成空间载体
├── Work               ── 可被观看、使用或分析的人造对象
├── Publication        ── 已出版且具有书目身份的文本
├── Archive            ── 档案、手稿、信件、档案系列及未刊文献
├── Term               ── 词汇层面的概念名称、术语、分类
├── Notion             ── 成体系的思想、学说、理论、意识形态
├── Event              ── 特定时间/地点/参与者的历史发生项
└── Procedure          ── 可被执行/复用/传授的操作性知识

Structure Nodes（4 类）
│
├── Domain             ── 总问题域
├── Dimension          ── 分析维度（hierarchy L2）
├── Theme              ── 稳定问题群（hierarchy L3）
└── Topic              ── 可研究问题（hierarchy L4）
```

Cluster 是发现候选，不是 structure node，不写入 `04-knowledge/structure/`。

### 废弃类型映射

以下旧类型已完成迁移，不再作为当前 Knowledge Unit 类型：

| 旧 type | 新 type | 迁移日期 |
|---------|---------|---------|
| `concept` | `term` | 2026-05-08 |
| `technique` | `procedure` 或 `term` | 2026-05-08 |
| `case` | `event` 或 `topic`（structure node） | 2026-05-08 |
| `idea` | `notion`（零散单一想法作为 claim，不是 KU 类型） | 2026-12-02 |
| `theme` | structure node（非 knowledge unit） | 2026-05-08 |
| `conflict` | frontmatter `conflicts` 字段或 quality/ | 2026-05-08 |

完整映射记录见 `06-runtime/governance/taxonomy-migration-map.json`。
