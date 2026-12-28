[返回总目录](../README.md)

## 办公与 App 自动化

### [会议纪要转行动项](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 阅读【会议转写】，把已决定事项、候选建议和未决问题分开。为每项任务列负责人、日期、依赖、验收条件和原话位置。区分提议者与承诺执行者。
>
> 负责人或期限未定就写待确认。最后写一份可发送的简短纪要草稿，不代发或创建日历。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「会议纪要转行动项」模板。小王说建议周五提交，小李说我来写草稿，未提截止日。提取任务。`

验收要点　负责人小李，周五是建议。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L191-L195)

### [周报与下周计划](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【本周记录、上周目标】写一页周报。以完成结果、验证证据、偏差原因、需协助事项、下周优先级组织，合并同一工作在多个渠道的重复记录。
>
> 每项指出读者可核对的交付物，别把开会次数当产出。分别给管理者三行摘要和团队执行版。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「周报与下周计划」模板。本周修复2个错误，测试仍失败1项，下周计划复测。写周报。`

验收要点　未完成项保留，不声称全部通过。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L197-L201)

### [表格对账](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对比【表 A、表 B、匹配键与口径】。先查重复键、单位、空值和日期格式，再分别统计只在 A、只在 B、值冲突和完全一致的记录。
>
> 保留源文件，输出差异表、可重复计算的公式或脚本及核对总数。多对多匹配先报告，不擅自去重。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「表格对账」模板。按ID核对。A有1号20元和2号30元，B有1号25元和3号30元。`

验收要点　一处金额冲突，两条单边记录。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L203-L207)

### [设计跨 App 自动化](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 将【重复任务】拆成触发器、输入字段、转换、目标 App 和失败处理。给最少权限清单、去重键、重试上限、人工确认点和撤销办法。
>
> 先用三条虚构记录演示正常、重复和缺字段三种分支。只输出配置方案，不连接真实账号或发送消息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「设计跨 App 自动化」模板。设计表单进入待办的流程。按申请编号去重，缺负责人时退回草稿。`

验收要点　重复输入不创建第二条待办。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L209-L213)

### [群聊交接与责任确认](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 从【已脱敏的讨论记录】中提取结论、承诺、待确认和已撤销事项。对每个承诺保留发言者与原话定位。遇到转述、疑问句或相互矛盾的时限时单独列出。写交接草稿，不代发消息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「群聊交接与责任确认」模板。甲问“乙周四能交吗”，乙说“周五我给初稿”，丙说“周四可以先看旧版”。`

验收要点　负责人乙，初稿周五，旧版不等于新稿。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L215-L217)

### [批量文件整理预演](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【文件名列表和命名规则】输出旧名、新名、依据、冲突或缺失字段。保留扩展名与版本信息，对重名和同名不同内容单独处理。仅交付预览表与回滚映射，不移动、删除或覆盖文件。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「批量文件整理预演」模板。两个目录中都有报告.pdf，想统改成2026-报告.pdf并放在一处。`

验收要点　识别重名冲突，提出可逆的区分方案，不实际操作。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L219-L221)

### [把临时做法写成 SOP](../../patterns/sop-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sop-cn/PROMPT.md 中的完整提示词，用于下面的材料。每周五从两份表合并报名记录，邮箱去重，缺邮箱单列，超过 40 人进入候补。请写新人能照着做的步骤。`

验收要点　说明同邮箱保留哪条、并列时如何处理、名单交给谁复核，未知规则留待确认。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L240-L249) · MIT

### [会议记录里的待办与疑问](../../patterns/action-list-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/action-list-cn/PROMPT.md 中的完整提示词，用于下面的材料。“林周五出初稿。预算可能由张看，但还没问。上线日期等评审。”整理为可发给参会者确认的清单。`

验收要点　林的任务有截止日。张的责任和上线日期保持未确认，不自动发送。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L89-L100) · MIT

### [文本表格练习](../../patterns/chat-excel-sheet/PROMPT.md)

先让模型输出空表，再分轮发坐标与公式。它模拟表格，正式数字要用真实软件复算。

`读取 patterns/chat-excel-sheet/PROMPT.md 中的完整提示词，用于下面的材料。先给空表。下一轮填 A1=12、B1=5、A2=3、B2=8。C1 和 C2 分别为同行乘积，C3 合计。然后只把 B1 改为 6，显示受影响单元格。`

验收要点　初次合计 84，修改后 C1 为 72，C2 仍为 24，C3 为 96。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L9) · CC0 1.0 · prompts.csv 第 9 行 · Excel Sheet · f
