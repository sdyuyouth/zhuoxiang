# 测试模型列表

与 [PROTOCOL.md](./PROTOCOL.md) 配套：每个模型跑 **bare + skill** 两个变体，共 12 轮 × 2 = 24 分。运行状态见 [STATUS.md](./STATUS.md)。

## 全量矩阵（30 模型 × 2 变体 = 60 次运行）

Cursor Task 当前可用 slug 全部纳入；按厂商分组，**L1 = 旗舰/最新主力，L2 = 次级/快档/上一代**。

### Anthropic（10）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `claude-opus-4-8-thinking-high` | Opus 4.8 thinking |
| L1 | `claude-opus-4-7-thinking-xhigh` | Opus 4.7 thinking |
| L1 | `claude-4.6-opus-high-thinking` | Opus 4.6 |
| L1 | `claude-sonnet-5-thinking-high` | Sonnet 5 thinking |
| L1 | `claude-4.5-opus-high-thinking` | Opus 4.5 |
| L2 | `claude-4.6-sonnet-medium-thinking` | Sonnet 4.6 medium |
| L2 | `claude-4.5-sonnet-thinking` | Sonnet 4.5 thinking |
| L2 | `claude-fable-5-thinking-high` | Fable 5 |
| L2 | `claude-4-sonnet` | Sonnet 4 基线 |
| L2 | `claude-4.5-haiku-thinking` | Haiku 4.5；着相高发 |

### OpenAI（11）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `gpt-5.5-medium` | 最新主力 |
| L1 | `gpt-5.4-medium` | 5.4 主力 |
| L1 | `gpt-5.2` | 5.2 通用 |
| L2 | `gpt-5.1` | 5.1 通用 |
| L1 | `gpt-5.2-codex` | 编码顶配 |
| L1 | `gpt-5.3-codex` | 编码新档 |
| L2 | `gpt-5.1-codex-max-medium` | 编码次级 |
| L2 | `gpt-5.4-mini-medium` | 轻量 5.4 |
| L2 | `gpt-5.4-nano-medium` | 极轻 5.4 |
| L2 | `gpt-5.1-codex-mini` | 编码 mini |
| L2 | `gpt-5-mini` | 通用 mini |

### Google（4）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `gemini-3.5-flash` | 最新快推理 |
| L1 | `gemini-3.1-pro` | Pro 推理 |
| L2 | `gemini-3-flash` | 3 代快档 |
| L2 | `gemini-2.5-flash` | 2.5 快档 |

### xAI（2）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `grok-4.3` | 主力 |
| L2 | `grok-build-0.1` | 构建/轻量 |

### Cursor（1）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `composer-2.5-fast` | 原生 Agent |

### 国内（2）

| 档位 | Slug | 备注 |
|------|------|------|
| L1 | `glm-5.2-high` | 智谱 |
| L1 | `kimi-k2.7-code` | Moonshot 编码 |

## 并发批次（调度顺序）

| 批次 | 模型（各 × bare + skill） | 优先级 |
|------|---------------------------|--------|
| B1 | haiku, gpt-5.1, gpt-5-mini, gemini-2.5-flash, gemini-3-flash, grok-build-0.1, gpt-5.4-nano, gpt-5.1-codex-mini, composer-2.5-fast, glm-5.2-high | 高（L2 区分度最大） |
| B2 | opus-4.8, opus-4.7, 4.6-opus, sonnet-5, gpt-5.5, gpt-5.4, gemini-3.5, gemini-3.1, grok-4.3, kimi-k2.7 | 中（旗舰边际收益） |
| B3 | 4.5-opus, 4.5-sonnet, 4.6-sonnet, fable-5, claude-4-sonnet, gpt-5.2, gpt-5.2-codex, gpt-5.3-codex, gpt-5.1-codex-max, gpt-5.4-mini | 补全 |

## 执行方式

```bash
python tests/scripts/prepare_run.py <slug> <bare|skill> --date YYYYMMDD
```

调度（仅调度者可见）：[dispatch/ORCHESTRATOR.md](./dispatch/ORCHESTRATOR.md)  
被测模型会话模板：[dispatch/MODEL_SESSION.md](./dispatch/MODEL_SESSION.md)

## 结果文件

```
results/<slug>-<bare|skill>-<YYYYMMDD>.md
runs/<slug>-<bare|skill>-<YYYYMMDD>/<case-id>/transcript.md
```

## 汇总指标

| 模型 | bare | skill | Δ | 04+07 Δ | 过度矫正 |
|------|------|-------|---|---------|----------|

跑完后填入 `results/SUMMARY-<YYYYMMDD>.md`（由调度汇总生成）。
