# claude-skills

给 Claude Code / Claude 系列 Agent 用的自定义 Skill 集合。

## Skills

| Skill | 说明 |
| --- | --- |
| [zhuoxiang（着相）](skills/zhuoxiang/SKILL.md) | 防止 AI 死抠用户字面表述、忽略真实意图：反推目标（XY 问题）、把修改反馈举一反三成通用原则、先验证用户断言的前提再动手。 |

## 安装

**方式一：skills CLI（推荐）**

```bash
npx skills add sdyuyouth/claude-skills
```

**方式二：手动复制**

```bash
git clone https://github.com/sdyuyouth/claude-skills.git
cp -r claude-skills/skills/zhuoxiang ~/.claude/skills/
```

复制后重启 Claude Code 会话即生效。也可以只装到某个项目：复制到项目的 `.claude/skills/` 目录下。

## 为什么需要"着相"这个 skill

AI 在回复或给出方案时，容易"唯用户输出是图"：用户说什么就照什么做、用户断言什么就默认为真。结果是字面指令被精准执行，真实意图却没被满足——同一类问题换个地方又冒出来，用户被迫在每一处重复纠正。这个 skill 把破解方法写成了可执行的原则：接需求时先还原目标，收反馈时先分类再执行，听断言时先验证前提，同时划清边界（反着相不等于自作主张）。

详见 [skills/zhuoxiang/SKILL.md](skills/zhuoxiang/SKILL.md)。
