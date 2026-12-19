# Waypoint Skills

[English](README.md) · [架构](ARCHITECTURE.md) · [安装](#安装)

Waypoint 帮助你定义目标、把目标拆成能独立验收的 Feature，并用证据检查交付结果。执行者自主选择实现方案。每个技能都能单独使用。

## 1.0 的默认流程

```mermaid
flowchart TD
    A[用户需求] --> B[目标或方案是否存在关键疑问]
    B -->|有| C[product-discovery]
    C -->|值得继续| D[goal-planning]
    C -->|不值得开发| Z[停止或调整方向]
    B -->|没有| D

    D --> E[feature-spec]
    E --> F[implement]
    F --> G[feature-close]

    G -->|实现未达标| F
    G -->|规格存在问题| E
    G -->|方案假设失效| C
    G -->|验收通过| H[整体目标是否达成]

    H -->|还有明确的 Feature| E
    H -->|需要重新规划| D
    H -->|已达成| I[完成]

    classDef step fill:#00294d,stroke:#24445e,color:#99d1ff,rx:16,ry:16
    classDef decision fill:#00101c,stroke:#18527e,color:#99d1ff,stroke-dasharray:4 3,rx:16,ry:16
    class A,C,D,E,F,G,I,Z step
    class B,H decision
```

1. 用 [`goal-planning`](skills/waypoints/goal-planning/SKILL.md) 说明谁遇到了什么困难、怎样算解决，再决定需要哪些 Feature。只细化当前项。明确的缺陷和回归条件可以直接构成一个 Feature。
2. 用 [`feature-spec`](skills/waypoints/feature-spec/SKILL.md) 约定结果、范围、验收门禁和所需证据。可以直接复用请求或已有 issue。
3. 把整个 Feature 交给已获授权的执行者实现、测试和审查。遵守宿主调用限制与项目提交规则。
4. 用 [`feature-close`](skills/waypoints/feature-close/SKILL.md) 逐项查证。已授权交付时，修复失败项后复验相关门禁和回归。缺证据就保留待验证项，发现规格遗漏就重新核对承诺。通过后对照总目标，按需继续下一个 Feature、重新规划或结束。

例如，目标是缩短人工审查时间且不增加重大漏报。样例能证明普通导入无需逐项处理、影响绑定的变化仍然可见。要证明提效，还需要真人在可比条件下完成审查的耗时与漏报记录。若本次只承诺可试用版本，提效仍留在总目标中。

### 什么时候需要 Milestone？

日常开发只需围绕 **Goal → Feature** 工作。多人并行也可以沿用这个流程。需要共同决定一批交付范围、负责人和依赖时，再显式调用 `milestone-planning`。

| 你要回答的问题 | 使用哪个技能 | 示例请求 |
| --- | --- | --- |
| 怎样才算解决了问题？需要哪些 Feature？ | `goal-planning` | 让新人能独立定位线上报错。先定义成功标准，再拆分 Feature。 |
| 这一版交付哪些 Feature？谁负责？ | [`milestone-planning`](skills/waypoints/milestone-planning/SKILL.md) | 从已有 Feature 中选出本版范围，标明负责人和阻塞关系。 |

一个 Goal 可以跨多个 Milestone，一个 Milestone 也可以包含来自不同 Goal 的 Feature。[查看协作示意图](ARCHITECTURE.md#goals-and-milestones)。

## 安装

核心流程只需以下三个 Waypoint 技能。可以按需单独安装。要在仓库根目录试用本地版本，将 `Adol1111/waypoint` 换成 `.`。

```bash
npx skills add Adol1111/waypoint --list
npx skills add Adol1111/waypoint \
  --skill goal-planning --skill feature-spec --skill feature-close
```

### 可选的第三方技能

Waypoint 可以独立使用。以下技能来自 [mattpocock/skills](https://github.com/mattpocock/skills)。安装前请核对来源，只运行需要的那一行。也可以直接使用现有工具。

| 用途 | 单独安装 |
| --- | --- |
| 按规格实现 Feature | `npx skills add mattpocock/skills --skill implement` |
| 测试驱动开发 | `npx skills add mattpocock/skills --skill tdd` |
| 代码审查 | `npx skills add mattpocock/skills --skill code-review` |
| 跨会话交接 | `npx skills add mattpocock/skills --skill handoff` |
| 外部资料调研 | `npx skills add mattpocock/skills --skill research` |
| 质询需求和假设 | `npx skills add mattpocock/skills --skill grilling` |
| 模块与接口设计 | `npx skills add mattpocock/skills --skill codebase-design` |
| 拆分独立工单，Waypoint 的任务拆分方法参考了这个技能 | `npx skills add mattpocock/skills --skill to-tickets` |

## 按需选用

当用户用参考产品描述尚不清晰的需求、反复修改仍不满意，或希望判断是否值得投入时，可试用 [`product-discovery`](skills/waypoints/product-discovery/SKILL.md)。对比现状与更简单的替代方案，允许结论为停止开发。已验证的方案和明确修复直接跳过探索。

**从探索接着规划。** `product-discovery` 在讨论结束时说明推荐方向、用户已选的方案、仍待验证的收益和暂缓事项。只讨论时在回复里总结，获准记录时优先更新原记录。换窗口后，把这段结论和已有计划交给 `goal-planning`。它会逐项说明哪些 Feature 沿用、调整或暂缓，保留历史验收，只为缺失的独立成果新增 Feature。两个技能也可以单独使用。

显式调用 [`waypoint-workflow`](skills/workflows/waypoint-workflow/SKILL.md) 时，问路只得到一个建议，要求完整交付时才在授权范围内循环。讨论和规划本身不授权编码。普通验收不会追问 Git 操作。合并、删除分支或工作树、丢弃工作均需分别确认具体目标。

```bash
npx skills add Adol1111/waypoint --skill product-discovery
npx skills add Adol1111/waypoint --skill waypoint-workflow
```

示例请求

- “用 $goal-planning 拆分让新人能独立排查线上报错这个目标，先只规划。”
- “用 $waypoint-workflow 按已有规格实现并验收到通过，保留分支。”
- “用 $feature-close 只读核查本次交付，指出仍缺少哪些证据。”

## 从 0.x 升级

更新实际使用的项目或全局副本，保留项目定制。已有 Feature、Task、负责人和验收承诺原地沿用。单人工作无需额外登记身份或新建文档。已有团队工作按明确目标或当前参与者唯一匹配的 Feature 继续，不能从分支猜测负责人。

- 团队需要排期和分工时选用 [`milestone-planning`](skills/waypoints/milestone-planning/SKILL.md)、[`task-planning`](skills/waypoints/task-planning/SKILL.md)。需要单独评审技术决策或恢复策略时选用 [`technical-design`](skills/waypoints/technical-design/SKILL.md)、[`implementation-plan`](skills/waypoints/implementation-plan/SKILL.md)。这些技能改为显式调用。
- 用 [`domain-context`](skills/waypoints/domain-context/SKILL.md) 维护术语和架构决策。跨窗口可用 Matt 的 `handoff` 传递关键假设、失败尝试、缺失证据和原记录链接。
- 仅在明确需要时用 [`docs-workflow-bootstrap`](skills/setup/docs-workflow-bootstrap/SKILL.md) 初始化文档。可选路径为 `docs/work/features/<feature>/` 或 `docs/work/milestones/<milestone>/features/<feature>/`。同一份验收清单只维护一处。
- 已有外部 tracker 时沿用它。否则可显式启用 [`local-work-tracker`](skills/setup/local-work-tracker/SKILL.md) 管理 Feature 负责人和状态。Task 状态留在原有权威记录中。请勿在 `.waypoint/local.yaml` 中保存凭据。Tracker 的 `whoami` 只返回校验通过的 `actor_id`。详见[协作约定](ARCHITECTURE.md)。

## 从旧目录迁移

- `roadmap-planning` → `milestone-planning`
- `task-spec` → `feature-spec`
- `task-state` → 外部 tracker 或显式 `local-work-tracker`
- `task-execution-simple` → Matt `implement`
- `milestone-workflow` → 共享 Milestone artifacts 与 tracker；不再提供有状态 workflow 替代品

退休实现已在 `0.3.x` 迁移窗口后删除。[`skills/deprecated/`](skills/deprecated/README.md) 现在只保留替代关系和卸载说明，不再包含可安装 skill。使用下面一条命令从所有 agent 移除项目级旧安装：

```bash
npx skills@latest remove roadmap-planning task-spec task-state task-execution-simple milestone-workflow --agent '*'
```

移除全局安装时增加 `--global`。确认前请检查 CLI 展示的具体目标。

## 验证

```bash
scripts/validate.sh
```

测试会验证 skill metadata、独立使用、模板 ownership、授权边界、Feature/Task 语义和 local tracker 脚本。

## 发布

Waypoint 使用 [Changesets](https://github.com/changesets/changesets)。每个用户可见的 skill 修改都需要一个 `.changeset/*.md` fragment。
