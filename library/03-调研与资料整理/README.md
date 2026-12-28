[返回总目录](../README.md)

## 调研与资料整理

### [多来源证据对比](../../.agents/skills/source-comparison/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$source-comparison 2024年免费版手册允许导出，2026年公告仅说专业版支持导出。现在免费版能否导出？`

验收要点　现有信息不足以确认。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/source-comparison/SKILL.md)

### [跨材料综合](../../.agents/skills/research-synthesis/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$research-synthesis 原始问卷访谈 12 人，其中 7 人提出导出慢。媒体转述该调查。日志记录 40 次导出，5 次超时。应先查什么？`

验收要点　辨别转载与原始证据，不把人数和操作次数相加。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/research-synthesis/SKILL.md) · MIT

### [带反例的行业调研](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 为【决策者】研究【问题】，限定【地区与截至日期】。优先查原始报告、官方文档和独立评测，主动寻找与初步判断相反的证据。转载追溯到同一来源。
>
> 按建议、证据、反例、剩余未知组织。每个关键事实给出链接与日期，区分发布日期和数据覆盖期。不能联网时说明限制。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「带反例的行业调研」模板。研究本校是否值得开通在线排班。材料A称节约一小时，材料B称移动端无法提交。只用给定材料。`

验收要点　分别标出证据来源和移动端限制。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L59-L63)

### [产品选型与试用计划](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【候选清单、预算、硬约束、典型任务】做选型。先用硬约束筛选，再比较效果、接入成本、数据去向和退出成本。价格需注明地区、计费单位和查阅日期。
>
> 标出厂商声称、实测和未知。设计一个可以在 30 分钟内复现的试用任务，定义通过标准，不捏造测试分。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「产品选型与试用计划」模板。比较两款笔记工具。约束是断网编辑。A支持断网，B只说支持同步。`

验收要点　A符合，B待验，不把同步等同离线。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L65-L69)

### [产品文档变更追踪](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 仅比较【旧说明】【新说明】对目标任务的影响。列出逐项变化、证据、适用版本、受影响步骤和验证动作。若某项只在新版中消失，请区分文档省略和明确取消。最后给出一条成本最低的回归测试。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「产品文档变更追踪」模板。旧说明支持批量导出，新版仅提单文件导出，未声明弃用。`

验收要点　批量能力待核，建议用两个测试文件复查。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L71-L73)

### [Fabric · 提取长访谈中的观点](../../patterns/fabric-extract-wisdom/PROMPT.md)

将访谈逐字稿放到原文 INPUT 后。模板要求多条观点，短文容易被强行扩写。

`读取 patterns/fabric-extract-wisdom/PROMPT.md 中的完整提示词，用于下面的材料。我会提供一份带时间戳的技术访谈。提取关于离线同步的观点，逐条区分受访者原话和归纳。材料不足时保留空缺，不为凑够原版数量重复。先等我贴全文。`

验收要点　抽三条引语回查时间戳。没有提到的项目名和建议不能补造。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/extract_wisdom/system.md) · MIT
