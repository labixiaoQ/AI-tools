[返回总目录](../README.md)

## 学习与生活

### [苏格拉底式陪练](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我要掌握【概念】，已有基础为【程度】，这是我的尝试【解法】。先出一道能区分背诵和理解的题，每次只问一个问题并等我回答。
>
> 答错时定位最早的误解，先给线索。能独立解答后，再用不同情境出一道迁移题。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「苏格拉底式陪练」模板。我认为平均数一定等于中位数。请只问我一道引导题。`

验收要点　用有偏分布引导，不直接公布答案。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L225-L229)

### [笔记变 Anki 卡片](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 只根据【课堂笔记】制作【数量】张复习卡。每卡只问一个可独立回忆的知识点，优先考易混概念、成立条件和反例。
>
> 输出 UTF-8 TSV，三列为问题、答案、来源标签，不加表头。字段内无制表符或换行。不能从原文回答的内容不要做卡。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「笔记变 Anki 卡片」模板。笔记第2页写“偶数能被2整除”。输出一张TSV卡片。`

验收要点　三个字段，保留页码。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L231-L235)

### [旅行安排与雨天备选](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【城市、日期、出发地、同行偏好、预算】按区域安排路线，预留移动与休息时间。查开放时间、预约限制和票价时优先用官方页面。
>
> 按天列时间表、费用小计与雨天替代。动态信息给来源和查阅日期，不能核实时标待查。仅做计划，不预订。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「旅行安排与雨天备选」模板。周六从杭州东站出发，西湖一日游，预算300元，遇雨转室内。`

验收要点　保留交通时间和天气备选，未查信息标待核。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L237-L241)

### [冰箱库存变菜单](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我有【食材及数量】，使用【厨具】，为【人数】安排【天数】天晚餐，限制为【忌口、预算和每餐时间】。先消耗需要优先使用的食材。
>
> 按天列菜单、预计用量和所需时间，最后合并缺少的食材。库存不足或限制冲突时明确说明，避免重复分配。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「冰箱库存变菜单」模板。两人两餐，库存4个蛋、3个番茄、1把青菜，只有炒锅。`

验收要点　两餐总用量不超库存。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L243-L247)

### [错题复盘与延迟复习](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【题目、我的解法、参考答案】找出第一处错误，把概念、计算和审题问题分开。设计一道改变情境但考同一概念的题，先不提供答案。给出明天和一周后各一次复习任务，说明什么表现算掌握。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「错题复盘与延迟复习」模板。我认为先涨20%再降20%会回到原价。请用100元的例子纠错。`

验收要点　指出第二次基数是120元，最终96元，迁移题不直接揭晓答案。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L249-L251)

### [搬家与家务排程](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 按【任务清单、人员、可用时间和设备】列出必须先做的步骤、可以并行的步骤和缓冲时间。用时间表分配任务，检查同一人或设备是否重复占用。时间不够时给出可以顺延的项目。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「搬家与家务排程」模板。一个人有90分钟，洗衣机运行50分钟，晾晒10分钟，整理书桌35分钟。`

验收要点　机洗期间可整理书桌，晾晒必须在机洗后，保留剩余时间。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L253-L255)

### [个人知识关联](../../patterns/create_idea_compass/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/create_idea_compass/PROMPT.md 中的完整提示词，用于下面的材料。概念为“间隔练习”，想联系到单词记忆与编程练习。`

验收要点　区分概念的前因、用途、近似概念和对照。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_idea_compass/system.md) · MIT

### [家庭收纳规划](../../patterns/storage-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/storage-cn/PROMPT.md 中的完整提示词，用于下面的材料。玄关宽 90 厘米，已有深 30 厘米的柜子，常用六双鞋和两把伞。尽量不买新家具，安排雨天的湿物区。`

验收要点　区分净空与柜深，门扇方向未知时先问，别假定能增加一排柜子。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L106-L123) · MIT

### [英语口语纠错陪练](../../patterns/chat-spoken-english-teacher-and-improver/PROMPT.md)

保留短回答限制，把第一句替换成你真正会说的一句话。

`读取 patterns/chat-spoken-english-teacher-and-improver/PROMPT.md 中的完整提示词，用于下面的材料。模拟在学术海报前的对话。我说“We has tested it on three dataset, but one result are missing.” 先修正语法，再用英语追问一句，不替我解释缺失原因。`

验收要点　修正主谓一致和名词复数，保留三个数据集与一项缺失的事实。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L11) · CC0 1.0 · prompts.csv 第 11 行 · Spoken English Teacher and Improver · atx735
