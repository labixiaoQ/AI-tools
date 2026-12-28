[返回总目录](../README.md)

## 产品与用户研究

### [功能反馈归并](../../.agents/skills/analyze-feature-requests/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$analyze-feature-requests 工单 01 想批量下载，02 想一键打包，03 要管理访问权限。01 和 02 来自同一人。`

验收要点　合并相同需求，区分出现次数与独立用户数。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/analyze-feature-requests/SKILL.md) · MIT

### [迭代取舍](../../.agents/skills/prioritize-features/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$prioritize-features 团队下周有 5 人日。批量导出需要 4 天，修复登录失败需要 2 天，颜色主题需要 1 天。已知目标是降低登录流失。`

验收要点　给出容量内方案并指出影响判断所缺的数据。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-features/SKILL.md) · MIT

### [关键假设排序](../../.agents/skills/prioritize-assumptions/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$prioritize-assumptions 想做团队付费版，目前只有 3 位个人用户口头表示愿意试。哪些假设值得先验证？`

验收要点　区分试用意愿、购买权限和实际付费。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) · MIT

### [追问方案里的未决条件](../../.agents/skills/grilling/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$grilling 我们想给学校做作业互评。学生之间要匿名，老师要能追查申诉。请先问会改变设计的问题，等我回答再继续。`

验收要点　首轮问题涉及身份可见范围和申诉权限，等待回答后再定数据结构。

来源 · [上游原文 · mattpocock/skills](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/productivity/grilling/SKILL.md) · MIT

### [上线前的失败预演](../../packs/community/skills/pre-mortem/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/pre-mortem/SKILL.md，只在本次任务中使用这个方法。两周后向 30 个班开放家长代请假。两所学校尚未确认监护关系验证，客服只能工作日值班。假设上线失败，拆解原因，给出阻断条件、负责人角色和验证时间。`

验收要点　监护关系验证要有明确的上线条件，不能靠发布后监控替代。猜测要标出证据缺口。

来源 · [上游原文 · aniganti/pm-superpowers](https://github.com/aniganti/pm-superpowers/blob/a07be1b7ca4d8091be52436a35c3fcaa766a5664/plugins/pm-superpowers/skills/pre-mortem/SKILL.md) · MIT

### [从原话写访谈追问](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我想查清【问题】。根据【用户原话】写一轮十分钟访谈。每次只问一件事，先让对方回忆最近一次经历。指出哪些词会诱导对方附和，再给可替换的问法。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从原话写访谈追问」模板。用户说搜索太难用，后来会先把文件名发给自己。`

验收要点　问到使用场景、替代操作和损失，避免预设要增加功能。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L283-L285)

### [用户反馈归纳](../../patterns/feedback-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/feedback-cn/PROMPT.md 中的完整提示词，用于下面的材料。工单 01、03 来自同一人，吐槽导出慢；02 要链接过期；04 是管理员反对默认公开。给一页分析。`

验收要点　保留工单号，分别统计独立用户和工单次数，不能丢掉权限异议。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/product/product-feedback-synthesizer.md) · MIT
