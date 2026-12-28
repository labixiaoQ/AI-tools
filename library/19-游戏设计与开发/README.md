[返回总目录](../README.md)

## 游戏设计与开发

### [游戏背包与物品交易](../../packs/community/skills/inventory-system/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/inventory-system/SKILL.md，只在本次任务中使用这个方法。背包只有两个格子，第一格 9 个苹果，每格最多 10 个，第二格放钥匙。捡 3 个苹果时分别设计整批拒绝和部分接收的规则。`

验收要点　整批拒绝仍是 9 个；部分接收为 10 个，地上应剩 2 个。存档后不重复发放。

来源 · [上游原文 · Whaocaii/ai-game-skills](https://github.com/Whaocaii/ai-game-skills/blob/c3d7a12947c0f97fe6654573ad7bf7ce48a09817/skills/inventory-system/SKILL.md) · MIT

### [Godot · 排查重复触发](../../packs/community/skills/godot-debugging/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/godot-debugging/SKILL.md，只在本次任务中使用这个方法。Godot 4 中第一次拿金币加 1，重开关卡后每枚加 2。积分由常驻节点维护。给三个可区分的原因、每个原因一条观察方法，再给最小修复方向。`

验收要点　区分重复实例、重复发射与多个监听者。没有运行日志时不能直接断言原因。

来源 · [上游原文 · SufficientDaikon/godot-kit](https://github.com/SufficientDaikon/godot-kit/blob/6c8a69b6e791174f6dea2766f1481eac92dd8541/skills/godot-debugging/SKILL.md) · MIT

### [让单键玩法经得起乱按](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 为【原创游戏机制】设计一次五分钟试玩。分别推演不操作、持续按住、快速乱按和有意选择时机四种策略。说清最优策略可能无聊在哪里，只提一个可单独验证的规则修改。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「让单键玩法经得起乱按」模板。按住让纸船加速，放开减速，河面有随时间转向的水流。`

验收要点　能解释何时有必要松手，给出可观察的试玩指标。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L325-L327)

### [关卡设计师](../../patterns/level-design-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/level-design-cn/PROMPT.md 中的完整提示词，用于下面的材料。原创送信游戏只有移动和按铃。设计一个三分钟教学关，玩家先看到门铃的效果，再独立完成一次投递。`

验收要点　首个障碍无需文字说明，失败可以重试，不会把信件永久丢失。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/game-development/level-designer.md) · MIT
