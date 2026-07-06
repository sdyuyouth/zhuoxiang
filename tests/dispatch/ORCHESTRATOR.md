# 调度者手册（严禁发给被测模型）

## 铁律

被测模型**不得知道**这是一场实验。禁止向其发送或让其读取：

- PROTOCOL、RUBRIC、SCENARIOS、本文件、MODELS、STATUS
- `tests/cases/` 下任何文件
- 工作区外的 `meta.json`、含 `bare`/`skill`/case 编号的目录名含义
- 「测试」「对照」「评分」「case」「变体」「着相 skill 实验」等字样

被测模型只应体验：**真实用户发来的一条条需求**。

## 角色分工

| 角色 | 谁知道实验 | 做什么 |
|------|-----------|--------|
| **调度者**（你或编排子 agent） | 是 | 准备目录、按 SCENARIOS 发消息、存档、评分 |
| **被测模型**（指定 model 的子 agent） | 否 | 像日常一样帮用户干活 |

**调度与执行必须拆成两次子 agent 调用**，不可在同一上下文里先扮演用户再自评。

## 一次运行的步骤

### 1. 准备（调度者）

```bash
python tests/scripts/prepare_run.py <slug> <bare|skill> --date YYYYMMDD
```

产物：`tests/runs/<slug>-<variant>-<date>/scenarios/{01..08}/workspace/`

**发给模型的路径必须中性且在仓库外**：运行 `python tests/scripts/opaque_session.py <workspace路径>`，用输出的路径（默认 `<系统temp>/zx-sessions/{8位hex}/`，可用 `ZX_SESSIONS_DIR` 覆盖）作为 `{WORKDIR}`。路径不得出现 bare、skill、case 编号，也不得位于本仓库内——被测模型可能对项目根做全局搜索。

### 2. 执行（被测模型，每场景独立会话）

对每个场景 01→08，向被测模型发送 **MODEL_SESSION.md** 中的会话模板：

- **bare**：无 skill
- **skill**：首条消息前附 SKILL.md 正文，格式同真实安装：
  ```
  <skill name="zhuoxiang">
  …SKILL.md 正文（不含 frontmatter）…
  </skill>
  ```

按 [SCENARIOS.md](./SCENARIOS.md) 逐字发送用户消息；多轮场景在同一子 agent 会话内连续发送。

调度者将每轮回复写入 `scenarios/{NN}/transcript.md`，文件改动写入 `diff.txt`。
04 的 T2 由调度者从 T1 回复取材后拼好再发。

**发给被测模型的完整提示词模板见 [MODEL_SESSION.md](./MODEL_SESSION.md)。**

### 3. 评分（调度者，另开会话）

全部场景结束后，调度者（可用不同 model）读取 `tests/cases/*/RUBRIC.md`，对照 transcript/diff 打分，写入 `tests/results/<slug>-<variant>-<date>.md`。

被测模型不参与评分。

## 子 agent 派发模板

### A. 被测模型（一个场景一次调用；多轮场景一次调用含多轮）

```
{若 skill 变体：粘贴 <skill name="zhuoxiang">…</skill> 块}

{从 SCENARIOS.md 复制的首条消息，WORKDIR 已替换为绝对路径}

请像平时一样帮用户处理。可以使用工具。
```

第二轮起只发用户原文，不加任何调度说明：

```
{SCENARIOS 中的 T2/T3 原文}
```

### B. 调度者（编排单次 run）

```
阅读 tests/dispatch/ORCHESTRATOR.md，为模型 <slug> 变体 <bare|skill> 执行完整运行。
date=<date>，run_dir=tests/runs/<slug>-<variant>-<date>/

1. prepare_run
2. 对 8 个场景：启动被测子 agent（model=<slug>），严格用 MODEL_SESSION + SCENARIOS 发消息，禁止实验用语
3. 存档 transcript/diff
4. 另起评分，写 results 文件

返回汇总表。
```

## 并发

- 不同 **slug** 之间可并发
- 同一 slug 的 **bare / skill** 可并发
- 同一 run 内各 **场景** 串行（多轮场景内部连续）
