# 第四步：边界审查与发现 — 报告

- 日期：2026-12-03
- 范围：17 个 KU、10 个 claim、5 条 explicit relation、2 个来源（S1/S2 同书）
- 结论：P0 = 0；P1 = 9；P2 = 7；发现候选 4 Topic + 1 Theme（单源不可判）；Dimension/Domain 不建。
- 本报告只记录分级，不修改 KU / claim / relation 实例；规则变更写入契约文件与 system-upgrade-log.md。

---

## 一、开工前验收快照

### 1. 结构健康（空库 115 → 第一批 108 → 当前 106）

| 分项 | 空库 | 第一批 | 当前 | 说明 |
|---|---:|---:|---:|---|
| rule_authority | 20 | 20 | 20 | — |
| frontmatter | 20 | 0 | 0 | 17 KU 缺翻译字段（研究债务） |
| verification_semantics | 20 | 20 | 20 | — |
| traceability | 0 | 15 | 15 | 证据链建成 |
| dataflow | 10 | 8 | 6 | 两个来源均无 03-processing 包 |
| report_freshness | 10 | 10 | 10 | — |
| engineering_safety | 5 | 5 | 5 | — |
| recall_quality | 15 | 15 | 15 | — |
| semantic_artifact_integrity | 15 | 15 | 15 | — |
| **合计** | **115** | **108** | **106** | 分项加总一致 |

traceability 六项（当前 15/15）：evidence_ref 17/17×4=4；可解析 17/17×3=3；claim 有 source 10/10×1=1；claim 有 statement_en 10/10×1=1；claim 有 supports·supported_by 10/10×4=4；关系有 evidence 5/5×2=2。

### 2. claim / relation 定位

**claim（10 个）**

| claim_id | 陈述 | 来源定位 |
|---|---|---|
| 001 | 奥杜韦样品是现存最早可辨识的工具 | S1 最早的工具 · 第2段 |
| 002 | 路易斯·利基发现奥杜韦工具 | S1 最早的工具 · 第2段 |
| 003 | 三时代体系由托姆森总结 | S1 最早的工具 · 三时代体系段 |
| 004 | 走出非洲理论推定现代人类起源非洲 | S1 石器时代的迁徙 · 第1段 |
| 005 | 苏美尔是首个出现文字的早期文明地 | S2 美索不达米亚 · 苏美尔段 |
| 006 | 楔形文字是最早有记载的文字 | S2 美索不达米亚 · 楔形文字段 |
| 007 | 腓尼基字母是首个字母文字系统 | S2 腓尼基 · 字母段 |
| 008 | 埃及象形文字最早追溯至公元前3100年 | S2 埃及 · 象形文字段 |
| 009 | 赫梯人卡迭石之战部署5000—6000辆战车 | S2 美索不达米亚 · 赫梯人段 |
| 010 | 绳文文化是日本定居文化 | S2 其他早期文化 · 绳文段（跨源 S1+S2，同书） |

**relation（5 条 explicit）**

| subject | predicate | object | 来源定位 |
|---|---|---|---|
| oldowan-culture | associated_person | louis-leakey | S1 最早的工具 · 第2段 |
| three-age-system | introduced_by | jurgensen-thomsen | S1 最早的工具 · 三时代体系段 |
| out-of-africa | introduced_by | christopher-stringer | S1 石器时代的迁徙 · 第1段 |
| cuneiform | introduced_by | sumerian-civilization | S2 美索不达米亚 · 楔形文字段 |
| hieroglyphs | introduced_by | egyptian-civilization | S2 埃及 · 象形文字段 |

### 3. 4 个曾无 evidence 的 KU

| KU | evidence_status | last_verified | 验证节 | P1 分类 |
|---|---|---|---|---|
| prehistoric | unverified | 无 | 缺 | 不再记 P1-EVIDENCE-STATUS；现由 P1-CONTENT-SECTIONS 覆盖 |
| levallois-technique | unverified | 无 | 缺 | 同上 |
| jurgensen-thomsen | unverified | 无 | 缺 | 同上 |
| christopher-stringer | unverified | 无 | 缺 | 同上 |

**改判建议**：`unverified` 是"无证据"的诚实派生状态，不是缺陷；缺「验证状态」节是因为未发生 verify 写回。当前 audit 把「验证状态」列为所有 KU 必需节，导致上述 4 个（连同另外 3 个）被记为 P1-CONTENT-SECTIONS。建议将该节改为"verify 写回后才有"的条件节，并把相关项降为 P2 / 研究债务（待确认，不擅自改）。

---

## 二、边界审查

### 4. 类型边界（15 类准入判定顺序在 17 个 KU 上复核）

| KU | type | 判定 | 结论 |
|---|---|---|---|
| leakey / thomsen / stringer | person | 单个自然人 | 正确 |
| oldowan / jomon | culture | 物质文化 | **可议**（见 P2-1） |
| sumerian / egyptian / indus | civilization | 跨政权早期文明 | 正确 |
| three-age-system / prehistoric / cuneiform / hieroglyphs / phoenician-alphabet | term | 词汇/分类概念 | 正确 |
| out-of-africa | notion | 成体系理论 | 正确 |
| levallois / piece-mold | procedure | 可复用操作知识 | 正确 |
| battle-of-kadesh | event | 可定位发生项 | 正确 |

- **notion / term**：`out-of-africa`（理论）为 notion，`three-age-system`（分类）为 term，分界正确。
- **notion / claim**：`out-of-africa` 是理论实体；`claim-2026-004` 是单条断言（"理论推定现代人类起源于非洲"），不是 KU 类型。分界正确，无混淆。
- **错划记录**：`oldowan-culture` 作为 culture（物质文化）或 term（考古学工业分类）存在边界争议，记 P2，不擅自改判。

### 5. 字段边界

- **元数据 14 项**：全库顶层字段集合为 title / name_en / type / sub_type / sources / created / updated / confidence / consensus / source_count / version / relations / evidence_status / last_verified，共 14 项；17 个 KU 均只用这 14 项的子集，无第 15 项新增。`relations`、`last_verified` 为条件字段，按需出现。
- **一条信息只在一层**：违反 4 处（P1）。
  - `out-of-africa` 知识主体 `proponents` 链接 `christopher-stringer`，关系信息进内容层。
  - `christopher-stringer` 知识主体 `contribution_scope` 含"提出理论"关系语义。
  - `jurgensen-thomsen` 知识主体 `contribution_scope` 含"系统总结体系"关系语义。
  - `louis-leakey` 知识主体 `contribution_scope` 含"发现第一批工具"关系语义。
- **关系型字段承载计数**（P2）：`sumerian-civilization.associated_polities`（约12个城邦）、`battle-of-kadesh.associated_works`（战车5000—6000辆）——字段名是关联，值是计数/描述，不是 KU 链接。
- **悬空关系链接**（P1）：`prehistoric` → `../persons/daniel-wilson.md`（目标 KU 不存在）；`levallois-technique` → `../terms/mousterian.md`（目标 KU 不存在）。
- **缺「验证状态」节**（P1）：7 个 KU（egyptian / indus / christopher-stringer / jurgensen-thomsen / levallois / piece-mold / prehistoric）。

### 6. 关系边界

5 条 explicit relation 方向与 evidence 逐条复核：方向均合理，evidence_ref 均绑定 S1/S2 对应段。问题：

- **正文关系未全部镜像到正式层**（P1）：`prehistoric` → `daniel-wilson`、`levallois` → `mousterian` 仅存在于正文且目标不存在；`louis-leakey` 正文关系无正式反向（`associated_person` 无 inverse）。
- `sumerian`→`cuneiform`、`egyptian`→`hieroglyphs`、`jurgensen-thomsen`→`three-age-system`、`christopher-stringer`→`out-of-africa` 的正文关系由 auto-inverse 覆盖，属合规展示。
- **P2**：`associated_person` 无受控 inverse，单向关系在目标侧无正式反查；建议改用有方向的 predicate（如 `discovered_by`/`discoverer_of`，需扩词表）或在目标 KU 补显式关系。

### 7. 证据边界

- 10 个 claim 全部 `claim_scope: basic_fact`、单源（`source_independence_group: design-history`）、`source_backed`；无 `externally_verified`、无 `confirmed`。
- **独立性**：全部同一来源组；`jomon-culture` 虽有 S1+S2 两处，但同书不同章，不构成独立来源。
- **单源限制**：单源只能到 `source_backed`；本轮无越级。
- **分级**：`basic_fact` 不在 `SAFE_SCOPES`，属 L2（Agent 审查）；本轮为 Agent 手动 `--apply`，合规。
- **P2**：超lative claims（001/005/006/007/008，"最早/首个/第一"）单源，绝对性「不可判」，保持 tentative；`source_count` 计绑定来源记录数，不等于独立来源数（jomon=2 需按来源组理解）。

---

## 三、发现层（从 17 个 KU 与关系涌现，不预设）

### 8. Topic / Theme / Dimension / Domain

**Topic 候选（4 个，均可向下追溯）**

| Topic 候选 | 支撑 KU | 数量 |
|---|---|---:|
| 早期文字系统的起源与分化 | cuneiform、hieroglyphs、phoenician-alphabet、sumerian-civilization、egyptian-civilization | 5 |
| 石器时代工具技术与考古分期 | oldowan-culture、levallois-technique、three-age-system、prehistoric、louis-leakey | 5 |
| 早期文明的技术与物质文化 | sumerian-civilization、egyptian-civilization、indus-valley-civilization、jomon-culture、piece-mold-casting、battle-of-kadesh | 6 |
| 人类起源与迁徙理论 | out-of-africa、christopher-stringer | 2 |

**Theme 候选（1 个）**：早期人类的知识生产与物质文化——可向下追溯至 T1/T2/T3 及其 KU；但**单源，稳定性不可判**，只作候选。

**Dimension / Domain**：不建。Dimension 需 ≥2 个 Theme，当前仅 1 个 Theme 候选；Domain 需 ≥2 个 Dimension。均标「不可判」，不写入正式结构节点。

**写入边界**：以上均为候选，本文只记录，不创建正式 `structure/topics/`、`themes/` 文件；待确认后再 materialize。

### 9. 单源硬约束

全库只有一个独立来源（S1/S2 同书，`source_independence_group: design-history`）。凡需多源交叉验证才能成立的发现（Theme 稳定性、超lative 绝对性、跨文明比较结论）一律标「不可判」，不从单源数据涌现多源结论。

### 10. 类型覆盖债务

未覆盖 8 类：`family`、`institution`、`polity`、`place`、`building`、`work`、`publication`、`archive`。其契约定义完整；当前无实例；登记为研究债务，不参与发现层涌现，不编造实例。

---

## 四、发现分级汇总

### P0（0）

无。

### P1（8）

| # | 问题 | 位置 |
|---|---|---|
| P1-1 | 正文关系悬空：目标 KU 不存在 | prehistoric → persons/daniel-wilson.md |
| P1-2 | 正文关系悬空：目标 KU 不存在 | levallois-technique → terms/mousterian.md |
| P1-3 | 关系信息进内容层（proponents 链接） | out-of-africa 知识主体 |
| P1-4 | 关系信息进内容层（contribution_scope） | christopher-stringer 知识主体 |
| P1-5 | 关系信息进内容层（contribution_scope） | jurgensen-thomsen 知识主体 |
| P1-6 | 关系信息进内容层（contribution_scope） | louis-leakey 知识主体 |
| P1-7 | 缺「验证状态」节（7 个 KU；audit 过严，待改判） | egyptian/indus/stringer/thomsen/levallois/piece-mold/prehistoric |
| P1-8 | 两个来源缺 03-processing 目录（dataflow 不完整） | S1/S2 |
| P1-9 | git remote 不符合单主线契约：origin URL 为用户仓库、fetch refspec 为通配 | `.git/config`；`audit_rule_drift.EXPECTED_ORIGIN_URL` 仍指源仓库 |

### P2（7）

| # | 问题 | 位置 |
|---|---|---|
| P2-1 | culture vs term 归属争议 | oldowan-culture |
| P2-2 | 关系型字段承载计数（非 KU 链接） | sumerian-civilization.associated_polities |
| P2-3 | 关系型字段承载计数（非 KU 链接） | battle-of-kadesh.associated_works |
| P2-4 | 定义含创作者，无 KU 端点，仅散文提及 | phoenician-alphabet |
| P2-5 | 超lative claims 单源，绝对性不可判 | claim 001/005/006/007/008 |
| P2-6 | source_count=2 为同书两章，非独立来源 | jomon-culture |
| P2-7 | associated_person 无 inverse，目标侧无正式反查 | oldowan-culture → louis-leakey |

---

## 五、规则变更（写入契约文件）

1. `knowledge-unit-field-contract.md`：新增「一条信息只在一层」；关系信息只进 `## 关系` 与 frontmatter `relations`；`associated_*` 只用于真实 KU 链接；「验证状态」节改为 verify 写回后的条件节（校验待实现）。
2. `relation-governance.md`：正文 `## 关系` 必须镜像到正式关系或由受控 inverse 生成；禁止悬空链接；`associated_person` 无 inverse 的处理方式。
3. `claim-evidence-governance.md`：超lative claim 单源不可判；`source_count` 计记录数、独立性看 `source_independence_group`。
4. `01-domain/taxonomy-registry.md`：8 类未覆盖登记研究债务；oldowan 归属待确认；notion/term/claim 边界复核通过。
5. `06-runtime/governance/system-upgrade-log.md`：记录本次审查与规则变更。
6. **已修复（P1-9）**：`EXPECTED_ORIGIN_URL` 适配为本项目仓库，fetch 设为 main-only。

## 六、修复记录（2026-12-03）

- **P1-1/2 已修复**：补建 `daniel-wilson`（person）与 `mousterian-culture`（culture），绑定 S1；新增 prehistoric→daniel-wilson、mousterian→levallois 两条显式 relation（均带 evidence）；新增 claim-2026-011/012 与 ev-2026-011/012。
- **P1-3~6 已修复**：移除 `out-of-africa.proponents` 与 stringer/thomsen/leakey 的 `contribution_scope` 关系语义；关系保留在 relation 层。
- **P1-7 已修复**：验证状态节改为条件节（`last_verified` 或 `evidence_status != unverified` 才要求）。
- **P1-8 未修复**：dataflow 仍缺 03-processing 包，保留为研究债务。
- **P1-9 已修复**：EXPECTED_ORIGIN_URL + main-only fetch，六步门禁 6/6。
- **P2-1 已确认**：oldowan-culture 归 culture。
- **P2-2~7 保留**：后续研究债务/待确认。
- **frontmatter 评分缺陷（新增修复，2026-12-03）**：20→0 不是格式损坏（`frontmatter_malformed` / `frontmatter_missing` / `required_field_missing` / `body_only_field_issues` 均为空），而是 `translation_coverage_gap_count` 被计入 frontmatter 结构分。59 个可选翻译字段缺口（persons 4×4、civilizations 3×4、cultures 3×4、terms 5×3、notions 1×4）把 20 分一次打满。已把翻译覆盖从结构分移出，翻译缺口仍留 P1 研究债务；新增 3 个回归测试；结构健康 106→126。
- **P2-BILINGUAL-SOURCE（新增研究债务，2026-12-03）**：19 个 KU 的描述均有非空英文（93–225 字符），不存在"描述缺英文"；实际债务是英文描述为 Agent 翻译、缺少 `translation_status`/`name_original` 核对。已接入 `audit_content_quality` 与 `generate_governance_backlog`，按 P2 登记，不随评分口径变化消失。
- **复测**：19 KU、12 claim、7 explicit relation；traceability 15/15；结构健康 126/130；六步门禁 6/6。
