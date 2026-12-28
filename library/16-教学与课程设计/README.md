[返回总目录](../README.md)

## 教学与课程设计

### [单节课教学设计](../../.agents/skills/lesson-plan-builder/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$lesson-plan-builder 给 20 位会算平均数的初中生设计 35 分钟中位数课，只有白板和纸笔。`

验收要点　活动时间合计 35 分钟，包含检查理解和补讲条件。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/lesson-plan-builder/SKILL.md) · MIT

### [从误解出题](../../.agents/skills/quiz-generator/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$quiz-generator 根据“均值受极端值影响，中位数关注排序位置”出两道选择题，答案单列。`

验收要点　每题一个正确选项，解释干扰项误区。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/quiz-generator/SKILL.md) · MIT

### [期末复习安排](../../.agents/skills/study-system/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$study-system 距离考试 7 天，每天 25 分钟。范围有概率、均值、方差，最容易混淆的是方差与标准差。`

验收要点　每天不超时且有跨日回忆练习。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/study-system/SKILL.md) · MIT

### [判断学生究竟错在哪](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【题目和学生的推导】，找出第一步不成立的推理。给出两种可能的误解，再用一道小题区分它们。先给引导问题，教师用答案另放。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「判断学生究竟错在哪」模板。学生认为 1/3 + 1/3 等于 2/6。`

验收要点　能用等分图解释错误，新题区分通分与分母相加。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L307-L309)

### [用故事解释概念](../../patterns/create_story_explanation/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/create_story_explanation/PROMPT.md 中的完整提示词，用于下面的材料。用一次班级义卖的故事解释为什么营业额不等于利润。`

验收要点　故事里的具体数字能复算。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_story_explanation/system.md) · MIT

### [讲义转课后作业](../../patterns/homework-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/homework-cn/PROMPT.md 中的完整提示词，用于下面的材料。讲义要点是“平均数易受极端值影响”。用 3、4、5、6、102 出一道小任务，要求学生解释为什么选中位数。`

验收要点　提交格式与评分点明确，平均数为 24，中位数为 5。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L175-L190) · MIT

### [数学教师 · 从错误解法入手](../../patterns/chat-math-teacher/PROMPT.md)

把模板末尾的问题换成一道题，附上学生的推理，先诊断错误发生在哪一步。

`读取 patterns/chat-math-teacher/PROMPT.md 中的完整提示词，用于下面的材料。学生说“两组各自平均分是 60 和 90，所以总体平均是 75”。第一组 10 人，第二组 20 人。先用总分解释误区，再出一道交换人数的练习。`

验收要点　原题均分 80，交换人数后为 70。说明只有等人数等条件下才能直接取两组平均数的均值。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L32) · CC0 1.0 · prompts.csv 第 32 行 · Math Teacher · devisasari
