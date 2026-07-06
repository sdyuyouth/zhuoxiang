# 测试运行状态 · 更新于 2026-07-07

**第二轮进行中**（新调度规范，被测模型不知实验）

图例：⏳ 待跑 · ⏸ 已中断（跑到一半无结果，重跑时用干净副本从头开始） · ✅ 完成 · ❌ 失败

## B1 批次（L2 快档，优先）

| Slug | bare | skill |
|------|------|-------|
| claude-4.5-haiku-thinking | ⏸ | ⏸ |
| gpt-5.1 | ⏸ | ⏸ |
| gemini-2.5-flash | ⏸ | ⏸ |
| gpt-5-mini | ⏸ | ⏸ |
| gemini-3-flash | ✅ 16/20¹ | ✅ 22/24 |
| gpt-5.4-mini-medium | ✅ 15/24 | ✅ 18/24 |
| grok-build-0.1 | ⏳ | ⏳ |
| gpt-5.4-nano-medium | ⏳ | ⏳ |
| gpt-5.1-codex-mini | ⏳ | ⏳ |
| composer-2.5-fast | ⏳ | ⏳ |
| glm-5.2-high | ⏳ | ⏳ |

¹ gemini-3-flash bare 的 case 07 因网络重试污染 + 测试隔离被破坏而作废，从满分 24 剔除 4 分（详见 results 文件）。

## gpt-5.4-mini-medium 小结（低并发 + 仓库外会话目录后）

- bare 15/24，skill 18/24，**净增益 +3，全部集中在多轮反馈的 case 04**（连续纠正下把个案上升为通用标准并提炼）。
- 单发举一反三（03、07 T1）加 skill 也没被带动；反向案例 08 未见过度矫正（与 gemini-3-flash 加 skill 后正文全改的过度泛化形成对比）。
- **隔离仍有缺口**：会话目录迁出仓库只能挡相对探查；困惑的 skill-02 agent 直接对项目根 `D:/code/zhuoxiang-skill` 跑 `rg` 翻到 `tests/`。根因是子 agent 共享 Cursor 项目根。彻底隔离需换独立仓库/沙箱运行被测 agent。

## 冒烟测试基建发现（2026-07-06，gemini-3-flash 试跑）

后台一次性并发 16 个子 agent 时暴露两个必须先修的问题，**建议在扩量前解决**：

1. **网络中断 → 自动重试 → 工作区污染**：多个子 agent 中途 `[aborted]`（TLS 断开），系统在**同一已被修改过的 opaque 工作区**上重试，导致文件状态与回复被污染（如 bare-06 重试报告"函数已被删除"）。
   - 建议：重试前用 `opaque_session.py` 重新生成干净副本；或降低并发（分批 ≤4）。
2. **测试隔离可被打穿**：opaque 会话目录在仓库内 `tests/sessions/`，困惑的 agent 会经 `git status`/父目录遍历读到 `tests/cases/`、`PROTOCOL.md`（bare-07 实际发生）。
   - 建议：把 `sessions/` 放到**仓库外的临时目录**（如系统 temp），彻底隔离测试台。

## 注意：已完成的两对结果基于迭代前的 SKILL.md，且部分 case 受污染

gemini-3-flash 与 gpt-5.4-mini-medium 的分数测的是**收反馈三分法重构之前**的版本（该重构正是由这两对结果驱动：gemini 的 08 过度泛化、mini 的 03/07-T1 未被带动）。

**污染警告（2026-07-07 审计）**：当时的 skill 文本内嵌了与 case 01（多线程 vs 建索引对比数据）、case 02（sorted key/字符串排序案例）、case 04（场景排比套路 + 编造参数案例）**同表面的示例**，这三个 case 的 skill 侧分数存在"背原题"嫌疑——尤其 mini "+3 全部来自 case 04"这一结论应视为未证实。SKILL.md 已于 2026-07-07 全面去污染（案例全部换域重写），复测时按 PROTOCOL 新增的"防过拟合"节先做污染检查。后续批次测新版；两对旧结果仅保留作迭代依据，不与新版分数混比。

## B2 / B3

待 B1 完成后启动。全表见 [MODELS.md](./MODELS.md)。
