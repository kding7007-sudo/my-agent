# 孤立单元关系审查批（9 个单元）

- 批次目录：`06-runtime/automation/isolated-units-review-9/`
- 审查日期：2026-12-04
- 审查范围：`current-health.json` 中 `knowledge_maturity.isolated_units.count = 9` 的全部 9 个单元（关系度 = 0）
- 审查方式：逐单元读 S1（第 1 章）、S2（第 2 章）原文锚点，比对受控词表 `relation-types.yml`（68 个谓词）与现有 23 个 KU 的可达端点；`plan_relation_candidates.py` 机械召回为 0 条，本次全部为语义裁定
- 本次写入：仅新增本目录 2 个文件。**未新建/修改任何 KU，未新增关系边，未改词表，未改 claim 与 evidence**
- 结论：**可成立并落地的正式关系 0 条**；9 个单元全部给出终态裁定，其中 8 条阻塞于「缺端点」或「缺谓词」，1 条应保持孤立

---

## 一、逐单元裁定

| # | 单元 | 来源锚点 | 曾考虑的候选边 | 裁定 | 依据 |
|---|---|---|---|---|---|
| 1 | `civilizations/indus-valley-civilization.md` | S2 L113、L115、L121；L35 | `successor_of → sumerian / egyptian`；`influenced → sumerian`；`same_as`（印章相似） | **阻塞·缺谓词** | L113 既称「继美索不达米亚和埃及之后的第三大早期文明」，同段又称「这一时期对应美索不达米亚社会晚期和埃及的古王朝时期」——`successor_of` 与同章「同期」表述直接冲突，不得取。L35 印章「相似」与 L121「有贸易往来」在词表中无对应谓词；`influenced` 方向未载，`same_as` 强于「相似」 |
| 2 | `cultures/aurignacian-culture.md` | S1 L49 | `uses_procedure`（长火石刀工序）；`introduced_by → 智人`；`successor_of → mousterian` | **阻塞·缺端点** | 端点均不存在：无「勒瓦卢瓦以外的奥瑞纳打制工序」KU，无「智人」KU。与 mousterian 仅 Mode 3→4 的编号相邻，且两段年代自述重叠（奥瑞纳 47,000–41,000 年前），原书未断言先后 |
| 3 | `cultures/jomon-culture.md` | S1 L63；S2 L167 | 与陶器类 KU 的 `uses_procedure` / `associated_work` | **阻塞·缺端点** | 无「陶器」「绳文陶」KU；两章仅记定居、贮烹用途与细绳压印装饰，未与其他 KU 建立关系 |
| 4 | `events/battle-of-kadesh.md` | S2 L49；claim-2026-009 | `occurred_at → 卡迭石`；`→ egyptian-civilization`（交战方） | **阻塞·缺谓词＋缺端点** | 无「卡迭石」place KU；交战方为赫梯（无 KU）与埃及（有 KU），但词表无事件参与方谓词（`associated_person` 仅适用于 person，`involves_person` 属 legacy 弱关联，`occurred_at` 指向地点而非参与方） |
| 5 | `procedures/piece-mold-casting.md` | S2 L137 | `introduced_by → 商`；`procedure_used_by → 二里头` | **阻塞·缺端点** | 原文「商朝最先应用」＋二里头青铜工坊，宿主实体均无 KU。与 `ubaid-potters-wheel`（陶轮）同一阻塞模式：工序类 KU 缺宿主就无处挂 `introduced_by` |
| 6 | `terms/acheulean-handaxe.md` | S1 L41–43 | `derived_from` / `successor_of → oldowan-culture` | **阻塞·缺端点（粒度不匹配）** | 原文的先后关系是「奥杜韦工具之后的新式工具属于阿舍利工具」，主体是**工业/技术复合体**，而现有 KU 是「手斧」这一器物术语。用器物术语当工业端点会混淆粒度，且 term↔culture 的类型搭配无法表达「工业演替」 |
| 7 | `terms/phoenician-alphabet.md` | S2 L67；claim-2026-007 | `introduced_by → 腓尼基`；`derived_from → hieroglyphs` | **阻塞·缺端点** | 发明者为腓尼基人（无 KU）；字母源于「叙利亚北闪米特字母」（无 KU）。**不得**连到 `hieroglyphs`：本章把埃及象形、苏美尔楔形、腓尼基字母写成三条独立系统，原文未载字母由象形文字派生的谱系 |
| 8 | `terms/rock-art.md` | S1 L67–71、L81；claim-2026-016/017 | `derived_from` / `predecessor_of → cuneiform / hieroglyphs` | **应保持孤立** | L81 原文：「没有什么理论能够确定性地将洞穴壁画或岩石艺术与第一个文字系统联系起来……然而，两者之间的过渡也并非必然」。来源明确否认确定性关联，建边即为误读。此为「审查后确认无需关系」的正例，应记档以免日后被机械召回重开 |
| 9 | `terms/sickle.md` | S1 L61；S2 L143；claim-2026-015 | `part_of → 复合工具`；`procedure_used_by → 商` | **阻塞·缺端点** | 无「复合工具」KU；商代石犁/锹/镰刀一句的宿主（商）无 KU。S1 只给年代、形制与拉锯用法，未指向任何现存 KU |

---

## 二、阻塞归类

| 归类 | 单元数 | 单元 |
|---|---:|---|
| 阻塞·缺端点（宿主 KU 不存在） | 6 | aurignacian、jomon、piece-mold-casting、acheulean-handaxe、phoenician-alphabet、sickle |
| 阻塞·缺谓词（端点存在但词表无对应关系） | 2 | indus-valley-civilization、battle-of-kadesh |
| 应保持孤立（来源否认关联） | 1 | rock-art |
| **可落地** | **0** | — |

关键判断：**这 9 个单元的孤立状态主要不是「关系漏审」，而是「宿主实体尚未建 KU」。** 关系审查无法自行解决；若强行用 `related_to` 或 `involves_person` 之类 legacy 弱谓词填数，会被 `audit_relation_consistency.py` 记为 weak evidence，且违反「不以关系数量提升成熟度」的治理约定。

---

## 三、解锁计划（建议，需另行授权）

按「正文里是实质主体、后续章节还会复现」筛选，不建议为清零指标批量建 KU。

| 优先级 | 动作 | 解锁的关系 | 说明 |
|---|---|---|---|
| P1 ✅ 已执行 | 新建 `polities/shang-dynasty.md`（商） | `piece-mold-casting —introduced_by→ 商`；反向 `introducer_of` | 范铸法、青铜礼器、甲骨文、战车挽具均以商为主体，第 2 章后段反复出现 |
| P1 ✅ 已执行 | 新建 `cultures/phoenician-culture.md`（腓尼基） | `phoenician-alphabet —introduced_by→ 腓尼基`；反向 `introducer_of` | 字母、造船、紫色染料、殖民贸易的共同主体 |
| P2 | 新建 `procedures/acheulean-industry.md`（阿舍利工业，或按 taxonomy 定为 term） | `mousterian-culture —derived_from→ 阿舍利工业`；`acheulean-handaxe —part_of→ 阿舍利工业` | 先解决「器物术语充当工业端点」的粒度问题，同时给 Mode 2/3/4 提供可挂载的工业层。**现存悬挂语义**：`cultures/mousterian-culture.md` 与 `procedures/levallois-technique.md` 正文均已写「由阿舍利石器演变而来」，但因无阿舍利端点，这条关系只能停留在描述文字里，无法镜像为 formal 边 |
| P3 | 扩受控词表：`participant_in` / `contemporary_with` / `traded_with` | kadesh→埃及；indus↔sumerian/egyptian | 三者均需同步 `relation-types.yml` 的 `inverse` 映射与治理文档，属系统变更，须单独授权 |
| 暂缓 | 卡迭石（place）、赫梯、陶器/复合工具 | — | 单点出现、后续章节复现概率低；为它们建 KU 换 1 条边不划算 |

---

## 四、边界与未做事项

- 未修改 `relation-index.yml`（审查时仍为 13 条、7 explicit / 6 inferred）。**后续执行**：P1 已于 `relation-unlock-host-ku` 批落地，索引现为 17 条、9 explicit / 8 inferred，`isolated_units` 9 → 7。
- 审查阶段未修改任何 KU 的 `relations` 与正文「关系」段（P1 落地时方由解锁批写入）。
- 未登记新 claim，未触碰 `claim-registry.yml`、`evidence.jsonl`、`verification-log.md`。
- `weak_associations`、`related`、正文链接一律未升级为正式关系；来源共现与同章并置不作为关系证据。
- 本批自身不降低 `isolated_units`（指标为机械度数，建边才能变）；实际降低来自 P1 解锁批。
