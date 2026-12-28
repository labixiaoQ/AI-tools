[返回总目录](../README.md)

## 求职与团队协作

### [把经历写成可追问的简历](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我在申请【岗位】。用【真实经历】写两条简历要点，标出我负责的具体动作。再扮演面试官追问最值得核实的证据。资料中没有的指标不要填。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「把经历写成可追问的简历」模板。五人项目里我负责迁移 12 个测试用例，团队发布了两个版本。`

验收要点　不把团队交付写成个人独立完成。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L301-L303)

### [技术面试短答](../../patterns/answer_interview_question/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/answer_interview_question/PROMPT.md 中的完整提示词，用于下面的材料。面试题为“缓存失效后如何避免重复请求？”我的项目仅使用过同键请求合并。`

验收要点　区分做过的工作与可选方案。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/answer_interview_question/system.md) · MIT

### [访谈提问技巧](../../patterns/analyze_interviewer_techniques/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/analyze_interviewer_techniques/PROMPT.md 中的完整提示词，用于下面的材料。访谈人先问“哪里不好用”，随后问“最近一次你是怎么绕过去的”。`

验收要点　指出哪一问更能得到具体经历。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/analyze_interviewer_techniques/system.md) · MIT

### [简历项目深挖提问](../../patterns/resume-interview-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/resume-interview-cn/PROMPT.md 中的完整提示词，用于下面的材料。匿名简历写“通过缓存把 P95 从 800 毫秒降到 300 毫秒”。生成一组围绕测量环境和归因的递进问题，不评价候选人人格。`

验收要点　问题能核查样本、基线、并发与回退。不得把缺少细节直接当作造假。

来源 · [上游原文 · itMrBoy/resumePolice](https://github.com/itMrBoy/resumePolice/blob/86e64f2e6c15dfd746f088cbb1cb546bb58e9e0a/prompt/question_v2_Zh.md) · MIT

### [岗位模拟面试官](../../patterns/chat-job-interviewer/PROMPT.md)

将 Position 占位符换成岗位，替换末尾开场白。面试材料先脱敏。

`读取 patterns/chat-job-interviewer/PROMPT.md 中的完整提示词，用于下面的材料。应聘数据分析实习生。我做过一项课程报名统计，清洗了 1200 条记录。请从重复报名处理开始，一次只问一题，先不要给参考答案。`

验收要点　第一轮只有一个具体问题，不虚构曾在企业实习。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L5-L7) · CC0 1.0 · prompts.csv 第 5–7 行 · Job Interviewer · f,iltekin
