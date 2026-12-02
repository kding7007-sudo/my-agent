# 系统升级记录

## 2026-12-02 — 第二步收尾：三项补齐 + 第三步验收条件

- `idea` 废弃映射去「或」：`idea → notion`（成体系思想/学说归 notion；零散单一想法作为 claim，不是 KU 类型）。
- traceability 权重对齐：`claim_support_ratio` 权重 5→4，使细项权重加总 = 15（此前加总 16、被 clamp 到 15，差额 1）。六项权重基线：evidence_ref_ratio×4 + resolvable_ratio×3 + claim_source_ratio×1 + claim_statement_ratio×1 + claim_support_ratio×4 + relation_evidence_ratio×2 = 15。空库基线 `traceability = 0/15`。第三步复测必须用同一把尺子（claim_support_ratio=4），不另行改权重。
- evidence_status 派生规则写入契约：等级顺序 `unverified < source_backed < partially_verified < externally_verified`（`model_supported` 单列）；取最低 = 逐陈述→字段→整卡；回写命令 `verify_apply_evidence.py --apply`；无证据→unverified、有证据→source_backed。
- `name_original_language` 统一为 `language_original`（零残留）；`source_refs` 统一为 `sources`（零残留）。
- `check_mainline_only_git_contract` 与 `run_git_command` 修复空仓库（无 commit / Windows GBK 解码）崩溃；git init 后 run_sync_closure 六步全过。
- `concept` / `technique` / `case` / `idea` 不再是合法 type（`DEPRECATED_DIRS` 只作向后兼容检测）。

**第三步验收条件**：`traceability 0/15` 是空库基线；第三步建立 claim / evidence / relation 后必须复测该分数且应 `> 0`，仍为 0 则第三步不算完成。

## 2026-12-02 — 类型 15 类 + 字段契约定稿（第二步）

- 类型收口为 15 类：新增 `culture`（文化）与 `notion`（观念）；`concept→term`、`idea→notion 或 claim` 更新废弃映射。
- `evidence_status` 改为派生字段、不手填；从 `REQUIRED_FIELDS` 移除，由 verify 流程从证据派生，逐陈述→字段→整卡取最低。
- `last_verified` / `review_due` 保留为条件字段；`source_refs` 统一为 `sources`（零残留）。
- `taxonomy.md` 删除重复字段块，只保留命名、类型边界与正文展示提示；字段唯一权威为 `knowledge-unit-field-contract.md`。
- 补齐 sub_type 受控词表、值形式与未知三选一（未核/未载/不适用）、内容五节（描述中英双语/知识主体/来源语境/评价与争议/关系）与各节验收标准。
- `skill_registry.py` 的 `SKIP_WALK_DIRS` 加入 `.claude`，使目录联接不再被误判为第二套 Skill 根。

## 2026-12-02 — 字段契约调整（第二步：内容与字段）

- `knowledge-unit-field-contract.md` 确立为唯一字段权威；`taxonomy.md` 只承载命名、类型边界与正文展示提示。
- 必填字段调整：`last_verified`、`review_due` 改为条件字段（有实际验证/复查安排才写，不编造日期）；`evidence_status` 改为必填，默认 `unverified`。
- `type` 枚举同步为 13 类；新增 `VALID_EVIDENCE_STATUS` 枚举校验（unverified / source_backed / partially_verified / externally_verified / model_supported）。
- `body-template.md` 补齐 family / building / polity / civilization / archive 五类正文提示。
- 未编造任何具体知识元或字段值；实例在第三步提供。

## 2026-12-01 — 新增 Other 积累池

- `other` 不是第 14 类，也不是子类；不建卡，不计入 13 类统计。
- 账本：`04-knowledge/structure/taxonomy/other-pool.jsonl`。
- 阈值：同一 `proposed_kind` ≥5 条或独立来源 ≥3 个；结果四选一：新增类型 / 新增子类 / 并入现有类型 / 继续留池（写明理由）。
- 机械分析：`python scripts/analyze_other_pool.py`；测试：`tests/test_analyze_other_pool.py`。

## 2026-12-01 — 建筑单列为 building（13 类）

- 新增 `building`（建筑、建筑群、内部空间等建成空间载体），目录 `buildings/`。
- `place` 保持纯地理；`work` 保持可移动/独立人造对象；建筑不再作为 place 子类或 work。
- 机构与同名建筑用后缀消歧（如 `british-museum.md` vs `british-museum-building.md`）。
- 同步 taxonomy、字段契约、验证路由、翻译/关系索引、图谱展示、脚本常量与测试。

## 2026-12-01 — 知识元类型扩展至 12 类（family、archive）

- 依据 `D:\知识元分析` 的 INFO-KU 与 PNP-KU 分析，新增 `family`（家族）与 `archive`（文献/档案）。
- `archive` 只收档案、手稿、信件、档案系列和未刊文献；已出版文本仍归 `publication`。
- `polity` 保持独立；`institution` 只收非政治组织；`place` 只放纯地理；建筑进入类型候选队列。
- 同步 taxonomy、字段契约、验证路由、翻译/关系索引、图谱展示、脚本常量与测试。

## 2026-12-01 — 知识元类型扩展至 10 类

- 新增 `polity`（政治实体：国家/帝国/王朝/城邦/政权）与 `civilization`（文明：跨政权文化—社会综合体）。
- `place` 收缩为纯地理义；中国、埃及等裸名归 `polity`，文明使用具名条目。
- 同步 taxonomy、字段契约、验证路由、翻译/关系索引、图谱展示、脚本常量与测试。
- 验证：隔离测试 250 项通过。

## 2026-11-30 — My-Agent v1.0.0 初始适配

- 从 COPYS 导出完整工作流到 My-Agent，保留 18 个 Skill、41 个脚本与 39 个测试文件。
- 知识元类型保持 8 类，定义改为域中立；结构节点统一为 4 类，Cluster 降级为发现候选。
- 领域配置置为占位 `general-knowledge`；移除 A–E 维度与源项目具名示例。
- 恢复 `.claude/skills/` 的 Windows 目录联接；Hook 解释器由 `python3` 改为 `python`。
- 生成 `current-health.json`、候选索引、发现清单、生成投影清单、2D 清单、输出画廊与运行索引。
- 修复 claim-registry total、output-registry 结构、便携测试对目录联接的复制失败。
- 验证：规则漂移 0，结构健康 115/130，隔离测试 250 项通过。

## 工作流复刻初始化

- 原工作流按字节复刻，来源及哈希见 workflow-copy-manifest.json。
- 新增空数据目录与复用说明，不复制源项目知识和历史验收结果。
- 未执行新领域语义适配，未初始化 Git，未启用或验证客户端 Hook。
- 复制与回归验证结果见交付文件夹的 validation-report.json。
- 新项目正式运行后在本文件追加其自身升级记录。
