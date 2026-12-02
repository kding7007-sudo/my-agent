# My-Agent — 知识蒸馏通用模板

基于 COPYS 导出的可执行工作流，已适配为个人使用、领域中立的通用模板。保留 18 个 Skill、三层架构与证据可追溯边界；研究领域尚未绑定，默认占位 `general-knowledge`。

> 当前版本：v1.0.0（2026-11-30） | 健康状态以 `06-runtime/state/current-health.json` 为准 | 运行批次导航见 `06-runtime/automation/index.md`

---

## 先看哪里

| 入口 | 路径 |
|---|---|
| 权威总纲 | `AGENTS.md` |
| 工作流路由 | `.agents/pipeline.md` |
| 自动化风险语义 | `.agents/guards/automation-risk-policy.md` |
| 可执行安全门禁 | `scripts/agent_guard.py`；`.claude/settings.json` |
| Skill 导航与契约 | `.agents/skills/`（18 leaf） |
| 领域配置 | `01-domain/` |
| Other 积累池 | `04-knowledge/structure/taxonomy/other-pool.jsonl` |
| 摄入契约 | `.agents/skills/01-intake/ingest/references/distillation-system-contract.md` |
| KU 字段与存储规范 | `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` |
| 当前机器状态 | `06-runtime/state/current-health.json` |
| 治理待办 | `06-runtime/governance/governance-backlog.md` |
| 运行批次索引 | `06-runtime/automation/index.md` |
| 系统升级日志 | `06-runtime/governance/system-upgrade-log.md` |

---

## 模板状态

- 领域：未配置，占位 `general-knowledge`；新项目先改 `01-domain/domain-registry.md`。
- 知识元：0；15 类目录已就绪，尚无实体。
- 维度 / 主题 / 问题：0；不预建空结构。
- 结构健康：以 `06-runtime/state/current-health.json` 为准（空库基线）；health 是运行信号，不是知识裁决。
- Skill：18 个已就绪；`.claude/skills/` 在 Windows 下使用目录联接，不是文本占位。
- 输出：知识图谱展示与静态资源已登记；图谱数据为空。

---

## 三层架构

```text
Layer 3 - Structure Nodes
  domains / dimensions / themes / topics
  目录: 04-knowledge/structure/

Layer 2a - Knowledge Units
  persons / families / institutions / places / buildings / polities / civilizations
  works / publications / archives / terms / procedures / events
  目录: 04-knowledge/units/

Layer 2b - Assertion & Evidence
  claim-registry.yml / relation-index.yml
  目录: 04-knowledge/quality/
```

`claim` 不是 knowledge unit。structure node 用于组织多个知识元，不得与知识元类型混写。

层级主轴是 `domain -> dimension -> theme -> topic -> KU`。Theme 是 Level 3 问题群，Topic 是可研究问题，KU 以多对多 membership 提供材料。Cluster 只作为发现候选，不进入正式层级。

---

## 目录结构

```text
AGENTS.md                 权威总纲
CLAUDE.md                 Claude Code 对 AGENTS.md 的薄适配入口
.agents/                  workflow router、guards 和唯一 Skill 语义根
.codex/                   可选的 Codex 项目 Hook 配置
.claude/                  Claude Code Hook 与 Skill 发现适配
01-domain/                taxonomy、domain、dimension、workflow 和命名规则
02-sources/               只读来源
03-processing/            摄入覆盖证明与处理中间产物
04-knowledge/             units、structure、quality 和 hierarchy
05-outputs/               查询、写作和展示输出
06-runtime/               当前派生状态、治理、work package 与评测
scripts/                  受控机械执行器
tests/                    自动化回归测试
portable/                 隔离测试与副本校验
```

---

## 工作流

```text
生产：source -> semantic processing -> candidate decision -> typed write-back -> knowledge
成长：knowledge/output/external signal -> discovery -> candidate -> typed write-back
治理：targeted check -> risk gate -> final closeout
```

任务按事件进入相关 Skill，不要求依次跑完固定阶段。候选决策必须筛查现有对象、重复与冲突；完整冲突裁决只在命中冲突信号时运行。Agent 负责语义阅读和裁决；脚本负责索引、校验、dry-run、状态刷新及已批准的机械写回。

分类 README 只做导航，不能被当作可运行 Skill。常规执行规则直接写在 `SKILL.md`，只有共享、长篇或条件性契约才使用 direct reference。

Markdown guards 说明风险语义；Claude Code 的项目 Hook 调用 `scripts/agent_guard.py` 执行硬阻断。首次使用时必须在客户端确认项目与 Hook 已被信任；未检查实际加载状态时，不得把配置文件存在解释成门禁已运行。

---

## 首次使用

项目要求 Python 3.10 或更高版本；运行依赖 PyYAML，测试需要 pytest。

```bash
python -m venv .venv
# Windows
.venv\Scripts\python.exe -m pip install -U pip
.venv\Scripts\python.exe -m pip install PyYAML pytest
```

```bash
# 快速审计（结构健康与知识成熟度分开报告）
python scripts/audit_repo.py --summary

# 隔离测试：在临时目录中生成合成 fixture 后运行全部测试
python portable/run_tests.py

# 重建派生投影
python scripts/build_discovery_index.py
python scripts/build_relation_index.py
python scripts/build_translation_index.py
python scripts/build_knowledge_graph_data.py
python scripts/build_output_gallery.py
python scripts/build_runtime_index.py

# 刷新当前健康与治理待办
python scripts/write_current_health.py
```

正式验证写回必须走：

```text
collect -> evidence JSONL -> scripts/verify_apply_evidence.py --apply
```

禁止脚本自动提升 confidence、consensus 或 verification 状态，禁止用机械信号替代语义裁决。

---

## 下一步：配置领域

1. 修改 `01-domain/domain-registry.md`，把 `general-knowledge` 替换为实际领域 slug、名称和边界。
2. 在 `01-domain/dimension-registry.md` 中按候选条件建立维度；不要预建空维度。
3. 在 `04-knowledge/structure/` 下建立 Theme 与 Topic。
4. 再按 `ingest` 技能开始摄入新来源。
5. 每次结构或规则变化后运行审计、隔离测试和 `write_current_health.py`。

领域适配完成后，应把依赖源项目具名 Theme/Topic 的测试改为目标项目自己的独立 fixture。

---

## 边界

1. `02-sources/` 只追加，不改写、不删除。
2. collect 只产出 evidence，不直接写知识事实。
3. 证据不足必须保留不确定状态。
4. 脚本不得裁决 KU 类型、claim、relation、theme 成熟度或 hierarchy placement。
5. output 不是知识权威源；新发现必须先回到候选账本。
6. health、backlog、Hook 和脚本结果只是运行信号。
7. commit、push 等外部状态变更必须由用户当次明确授权。
