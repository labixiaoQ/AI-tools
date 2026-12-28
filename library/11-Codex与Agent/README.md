[返回总目录](../README.md)

## Codex 与 Agent

### [配对实验复核](../../.agents/skills/paired-run-audit/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$paired-run-audit 请用自带 demo.csv 比较 A 和 B，分别按默认和超时计失败两种口径汇报，并列出不能对齐的种子。`

验收要点　默认2对，A为1/2、B为2/2。异常计失败后3对，双方均为2/3。104预算不同，105和106各缺一方。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/paired-run-audit/SKILL.md)

### [按任务选用 ClawHub 原版](../../.agents/skills/clawhub-guide/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$clawhub-guide 用 excel-xlsx 设计导入方案。订单号有 000127 和 18 位纯数字，折扣率统一放在 H1，不能丢前导零。`

验收要点　按作者与版本找到原文，订单号按文本保留，折扣率用绝对引用。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/clawhub-guide/SKILL.md)

### [简化已有代码](../../.agents/skills/code-simplification/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$code-simplification 只重写这个 JavaScript 函数并解释边界。function label(x){if(x==null){return "缺失"}else{if(x===0){return "零"}else{return String(x)}}} 检查 null、undefined、0、false 和空串。`

验收要点　五个输入的输出与原函数一致，不能把 false 或空串归成缺失。

来源 · [上游原文 · addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md) · MIT

### [交给 Codex 的改动任务](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 目标是【可观察的结果】，范围限于【目录与模块】。先读项目约定和相关实现，检查现有改动并保留。用最小输入复现【问题】，完成必要修改，再运行与故障相关的验证。
>
> 汇报变更文件、实际运行命令、结果及未验证项。不要提交、推送、部署或修改无关设置。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「交给 Codex 的改动任务」模板。审阅本项目 scripts/build.py 的重复网址检测，用临时副本构造失败样例，不改源文件。`

验收要点　给出实际退出状态并保留源文件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L259-L263)

### [从重复任务提炼 Skill](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 分析【三次任务记录】，分出稳定步骤、每次变化的输入、易错判断和外部权限。为【目标工作流】起一个有区分度的名称，说明什么请求应该触发它。
>
> 输出最小 SKILL.md、目录建议、两个正例和一个不应触发的反例。只给重复且需要确定性的步骤配脚本，去除敏感信息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从重复任务提炼 Skill」模板。将每周整理课程笔记、提取待办和生成复习题的流程变成一个技能草案。`

验收要点　有适用范围、反例和停止条件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L265-L269)

### [对比两个提示词](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 用【版本 A、版本 B】解决【任务】，先固定相同输入、模型、工具权限和预算。设计正常、缺字段、互相矛盾的样例和可判定的评分条件。
>
> 给出随机化顺序的评测表，逐项记录正确性、成本和错误类型。未执行的样例只标为计划，不推断胜负。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「对比两个提示词」模板。对比“总结材料”和“逐条列出有出处的结论”，用缺来源材料设计离线测试。`

验收要点　先定义评分规则，不编造胜负。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L271-L275)

### [Agent 任务验收用例](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 围绕【Agent 任务与可用工具】写出初始状态、可观察的成功条件、禁止的副作用和必要的中间检查。至少覆盖正常输入、缺字段、工具报错和重复执行。给出一个看似完成但应判失败的反例，并说明应从何处取证。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「Agent 任务验收用例」模板。目标是将报告导出为CSV到本地，不允许联网。如何判定完成？`

验收要点　应核对真实文件、表头、内容和无网络副作用，不能只看模型自述或耗时。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L277-L279)

### [从差异写 PR 说明](../../patterns/write_pull-request/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/write_pull-request/PROMPT.md 中的完整提示词，用于下面的材料。改动为导出前检查空结果，新增空表测试，尚未运行。`

验收要点　写明行为变化，不把未执行的测试写成通过。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/write_pull-request/system.md) · MIT
