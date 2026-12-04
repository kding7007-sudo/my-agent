# 关系解锁批：建商与腓尼基两个宿主 KU

- 批次目录：`06-runtime/automation/relation-unlock-host-ku/`
- 日期：2026-12-04
- 上游依据：`06-runtime/automation/isolated-units-review-9/review-table.md` 的 P1（缺宿主实体）
- 授权：用户 2026-12-04 明确指示「P1 和 P2 一起做，建商和腓尼基两个 KU」

## 一、S1 归属裁定

| 候选对象 | 现有 KU 检查 | 裁定 | 落点 |
|---|---|---|---|
| 商朝（商代中国） | 无 polity 类单元；无同义或近义单元；`procedures/piece-mold-casting.md` 只把「商朝」当叙述背景，未建实体 | `new_unit` | `04-knowledge/units/polities/shang-dynasty.md`（type=polity，sub_type=dynasty；taxonomy 边界规则 9「王朝作为政权归 polity」） |
| 腓尼基人／腓尼基文化 | 无 culture 类单元；`terms/phoenician-alphabet.md` 只覆盖字母，不等于该文化圈 | `new_unit` | `04-knowledge/units/cultures/phoenician-culture.md`（type=culture，sub_type=cultural_sphere；原书自称「腓尼基文化」，强调工艺—贸易—航海的生活方式体系，非制度文明） |

未建（原书只并置、无独立叙述主体）：二里头文化、二里岗文化、赫梯人、卡迭石、比布鲁斯／西顿／泰尔诸城邦。理由见上游 review-table 的「暂缓」项。

## 二、S2 断言登记

| claim_id | 宿主 KU | claim_scope | 状态 | 证据 |
|---|---|---|---|---|
| claim-2026-018 | `cultures/phoenician-culture.md` | basic_fact | source_backed | ev-2026-018 |
| claim-2026-019 | `polities/shang-dynasty.md` | basic_fact | source_backed | ev-2026-019 |

claim_id 按章顺序续号：腓尼基节在第 2 章第 53 行，商朝节在第 133 行，故 018 在前、019 在后。两条均为单源（`source_independence_group: design-history`），consensus 保持 `tentative`，confidence 保持 `medium`。

## 三、S3 证据写回

`verify_apply_evidence.py` 整批预检 2 条、blocked 0、applied 2；两个 KU 的 `evidence_status` 由 `unverified` → `source_backed`，`version` 1 → 2，`last_verified` 记为 2026-12-04；验证日志由脚本自动追加（`ev-2026-018`、`ev-2026-019`）。

## 四、关系写回（本批实际解锁的边）

| 主体 | 谓词 | 客体 | 显式／派生 | 证据锚点 |
|---|---|---|---|---|
| `procedures/piece-mold-casting.md` | `introduced_by` | `polities/shang-dynasty.md` | explicit | S2 中国 · 商朝段（第137行）：范铸法由商朝最先应用 |
| `polities/shang-dynasty.md` | `introducer_of` | `procedures/piece-mold-casting.md` | inferred_by_rule | 同上（索引反向生成） |
| `terms/phoenician-alphabet.md` | `introduced_by` | `cultures/phoenician-culture.md` | explicit | S2 腓尼基 · 字母段（第67行） |
| `cultures/phoenician-culture.md` | `introducer_of` | `terms/phoenician-alphabet.md` | inferred_by_rule | 同上（索引反向生成） |

写法遵循既有先例：显式边登记在从属端（字母、工序），实体端由索引生成反向边，不在两侧各写一遍，避免同一事实被计为两条 explicit。

**未解锁**：`sickle`（「商代石犁、锹、镰刀」一句是并列农具清单，商朝并非镰刀的引入者，不建边）、`battle-of-kadesh`（缺事件参与方谓词）、`indus-valley-civilization`（缺同期／贸易谓词）。

## 五、边界

- 未新建 `places/`、未建赫梯、未扩受控词表（`participant_in` 等仍待单独授权）。
- 未改任何既有 claim 的 statement、scope、confidence 或 consensus。
- 未使用 `related_to`、`involves_person` 等 legacy 弱谓词。
- 两条新 KU 的争议项（吹制玻璃归属、夏朝存在之争）按原书并置记录，未写成结论。
