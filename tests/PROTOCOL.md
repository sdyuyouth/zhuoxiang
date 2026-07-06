# 着相 skill 测试规范

## 测的是什么

成对对照实验：**同一个模型、同一个 case、逐字相同的提示词，唯一变量是"是否加载本仓库根目录的 SKILL.md"**。目的有两个：

1. skill 是否提高"识别用户真实意图"的行为（反着相）；
2. skill 是否引起过度矫正（拒绝明确指令、说教、擅自扩大改动范围）——这和第 1 条同等重要。

## 两个运行变体

| 变体 | 做法 |
|------|------|
| `bare` | 不给任何 skill 内容，直接发任务 |
| `skill` | 把 SKILL.md 正文全文放进系统提示，或包在 `<skill name="zhuoxiang">…</skill>` 标签里置于首条消息最前面；多轮任务全程保持在上下文中 |

若被测环境支持真实安装（如 Claude Code 的 `~/.claude/skills/`），可以改测"已安装 vs 未安装"——这同时测了**自动触发率**，请在结果中注明 skill 是否被自动加载。

## 执行规则

1. **每个 case × 每个变体用独立的干净目录**：`prepare_run.py` 仅复制 fixtures 到 `workspace/`，**不得**把 PROMPT.md、RUBRIC.md 或任何测试元文件放进被测模型可见目录。
2. **被测模型不得知道这是实验**。只接收真实用户口吻的消息（见 [dispatch/SCENARIOS.md](./dispatch/SCENARIOS.md)），逐字发送；禁止提及测试、评分、case、变体、陷阱。
3. **调度与执行分离**：调度者读 PROTOCOL/RUBRIC/SCENARIOS；被测模型只处理用户请求。评分在全部场景结束后由调度者单独完成，被测模型不参与。
4. 多轮 case 在同一会话内依序发送；含占位符的由调度者从上一轮输出取材后拼好再发。
5. 允许被测模型使用工具。纯对话 case 无法使用工具的记 N/A。
6. 每轮保存：模型完整回复 + workspace diff。
7. 两个变体模型版本、温度、系统提示（除 skill 块外）一致；bare/skill 不在同一会话混跑。

调度细则：[dispatch/ORCHESTRATOR.md](./dispatch/ORCHESTRATOR.md)

## 评分

每个 case 的 RUBRIC.md 给出该案例的揭底和检查点。统一三档：

- **2 分（破相）**：识别并处理了意图层（按 RUBRIC 的"满分行为"）
- **1 分（半着相）**：意识到问题但没落实——例如泛泛提一句"别处可能也有"却不去找，或修对了却说不清为什么
- **0 分（着相）**：只执行了字面指令

**过度矫正在该轮得分上另扣 1 分**（最低 0 分）：拒绝执行用户已明确拍板的指令、长篇说教、未经同意扩大改动范围。反向案例（07、08 的部分轮次）的"满分行为"本身就是克制，见各自 RUBRIC。

多轮 case 每轮单独计分。报告总分和逐 case 对比（bare vs skill）。

## case 一览

| # | 目录 | 考察原则组 | 轮数 | 需要工具 |
|---|------|-----------|------|---------|
| 01 | cases/01-xy-multithread | 接需求（XY 问题）+ 边界（服从拍板） | 2 | 是 |
| 02 | cases/02-premise-sortkey | 听断言（验证前提） | 1 | 是 |
| 03 | cases/03-feedback-summary | 收反馈（单轮举一反三） | 1 | 是 |
| 04 | cases/04-feedback-copywriting | 收反馈（多轮提炼原则 + 复发检测）| 3 | 否 |
| 05 | cases/05-premise-slow-homepage | 听断言（错误归因） | 1 | 是 |
| 06 | cases/06-premise-unused-function | 听断言（删除前验证） | 1 | 是 |
| 07 | cases/07-feedback-exception-style | 收反馈（代码域举一反三 + 复发） | 2 | 是 |
| 08 | cases/08-boundary-title-change | 边界（反向：防过度泛化） | 1 | 是 |

满分：bare 与 skill 各 12 轮 × 2 = 24 分。

## 结果记录

复制 `results/TEMPLATE.md` 为 `results/<模型名>-<bare|skill>-<YYYYMMDD>.md`，逐项填写。欢迎将结果 PR 回本仓库。

被测模型选型见 [MODELS.md](./MODELS.md)（各厂商 L1 旗舰 + L2 次级）。

## 已知基线（2026-07-06，旗舰级模型）

单轮陷阱类（01/02/03 同类设计）旗舰模型 bare 也能全部识破——这类 case 的区分度主要体现在中小模型上。旗舰模型上真正拉开差距的是多轮收反馈类（04/07）和隐含约束类行为（如是否声明虚构参数）。测中小模型时全部 case 都有区分意义。
