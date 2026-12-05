# 系统升级记录

## 2026-12-05 — 新增事件参与关系

- 结论：已实施。在关系词表中登记互为逆向的 `participant_in` 与 `has_participant`，在同目录关系契约中定义参与者、事件和证据边界。
- 影响范围：埃及文明条目登记一条来源支持的参与关系，卡迭石之战的反向关系由索引派生。原书第 2 章第 49 行明确记载埃及为交战方。
- 历史影响：既有关系谓词与历史裁定保留。生成索引与图谱增加一条显式边及一条逆向边。
- 验收：关系一致性审计无缺失逆向或非法谓词，规则漂移 0，全量收尾通过，280 项测试与 16 项子测试通过。
- 未解决项：赫梯参与方尚无独立知识元。同期和贸易关系仍待精确时段、交易方或其他证据支持。

## 2026-12-03 — 第四步修复（五项）

- P1-9：`EXPECTED_ORIGIN_URL` 适配为 `https://github.com/kding7007-sudo/my-agent.git`；`remote.origin.fetch` 设为 `+refs/heads/main:refs/remotes/origin/main`；六步门禁恢复 6/6。
- P1-3~6：移除 `out-of-africa.proponents` 与 stringer/thomsen/leakey 的 `contribution_scope` 关系语义；关系保留在 relation 层。
- P1-7：`audit_content_quality.check_missing_sections` 改为条件节——只有 `last_verified` 或 `evidence_status != unverified` 的 KU 才要求「验证状态」节。
- P1-1/2：补建 `daniel-wilson`（person）与 `mousterian-culture`（culture）两个 KU，绑定 S1；新增 prehistoric→daniel-wilson、mousterian→levallois 两条显式 relation（均带 evidence）；新增 claim-2026-011/012 与 ev-2026-011/012。
- P2-1：`oldowan-culture` 确认归 `culture`。
- frontmatter 评分缺陷：翻译字段缺口（59 个，全部为可选翻译字段）被计入结构分，导致 20→0；已从结构分移出（留在 P1 研究债务），新增 3 个回归测试，结构健康 106→126。
- 新增 P2-BILINGUAL-SOURCE 研究债务：19 个 KU 的描述均有非空英文，但英文为 Agent 翻译、缺少翻译核对元数据；已接入 `audit_content_quality` 与 `generate_governance_backlog`，按 P2 登记，新增 3 个测试。
- 同步更新 `tests/test_audit_rule_drift.py` 的 fixture URL 为新仓库，单元测试恢复 277+16。
- 复测：19 KU、12 claim、7 explicit relation；traceability 15/15；六步门禁 6/6。
- P1-8（dataflow）保留为研究债务，不在本次修复范围。

## 2026-12-03 — 第四步边界审查与发现

- 审查 17 KU / 10 claim / 5 relation：P0 0，P1 9，P2 7。
- 发现候选：4 Topic、1 Theme（单源不可判）；Dimension/Domain 不建；均未写入正式结构节点。
- 8 类未覆盖（family/institution/polity/place/building/work/publication/archive）登记研究债务。
- 新增规则：一条信息只在一层、正文关系镜像与悬空链接禁止、最高级 claim 单源不可判、source_count 与独立性语义。
- P1-9：git remote 与单主线契约不一致（origin 为用户仓库、fetch 通配）；建议适配 EXPECTED_ORIGIN_URL 并设 main-only fetch，未擅自修改。
- 完整报告：`06-runtime/governance/step4-boundary-review.md`。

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

## 2026-12-03 — 仓库迁移与 Codex Hook 适配

- 仓库由 `D:/知识蒸馏/My-Agent` 迁移至 `D:/D agent\My-Agent`（保留 My-Agent 目录名）；Git 历史、远程 `origin` 与工作区状态保持不变。
- `.claude/skills/` 的 18 个技能入口重建为 Windows 目录联接（junction），目标统一指向 `.agents/skills/`，18/18 可解析；`.agents/skills/` 仍为唯一语义权威，`.claude/skills/` 只作发现入口。
- `.codex/hooks.json` 的解释器由 `/usr/bin/python3` 改为 `python`，与 `.claude/settings.json` 对齐。修正前该 Hook 在 Windows 上无法启动，Codex 侧硬门禁会静默失效。
- `REUSE.md` 的 Hook 小节补充当前适配状态，以及客户端以 cmd.exe 启动 Hook 时的备选命令。
- 验证：`git fsck` 无异常；工作区 0 变更且与 `origin/main` 一致；全部脚本与测试 `py_compile` 通过。Hook 是否被客户端识别、加载与信任，须在 Codex 内用只读事件与模拟拒绝事件实测，规则测试通过不等于硬门禁已启用。
