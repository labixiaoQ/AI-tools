[返回总目录](../README.md)

## 旅行与日常规划

### [带老人和孩子的慢旅行](../../packs/community/skills/family-slow-travel-planner/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/family-slow-travel-planner/SKILL.md，只在本次任务中使用这个方法。三代人同行，幼儿 13 至 15 点午睡，老人每次最多步行 15 分钟。一天只排两个点，给雨天替代。`

验收要点　核对步行分段、午睡和返程余量。营业时间与无障碍条件列为行前核实项。

来源 · [上游原文 · iriswong31/family-travel-skills](https://github.com/iriswong31/family-travel-skills/blob/213435cee623b01b82c79288782511c55099074e/family-slow-travel-planner/SKILL.md) · MIT

### [下雨也能走的半日行程](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【开放时间、交通、体力限制】排半天路线。把不可错过的预约放在前面，留出排队和返程时间。用一次下雨或延误来试排，给出最先删掉的项目。未核实的营业时间要注明。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「下雨也能走的半日行程」模板。下午一点出发，五点回到车站。博物馆两点预约，单程 40 分钟，附近步行街可选。`

验收要点　能赶上预约，雨天方案保留返程余量。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L331-L333)

### [出发前的行李取舍](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【行程、天气和住宿条件】列行李，用“少带它会发生什么”决定优先级。区分已有、可借、现场补给和必须自带，最后列出重量未知或需核实的限制。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「出发前的行李取舍」模板。两晚出差，酒店有洗衣机，会场提供电脑，只有一个背包。`

验收要点　不重复带设备，指出转接头和文件兼容性需要核实。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L335-L337)

### [旅行规划输入模板](../../patterns/trip-plan-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/trip-plan-cn/PROMPT.md 中的完整提示词，用于下面的材料。两人周六上午到站、周日下午离开。住宿已付，餐饮和市内交通合计上限 600 元。给出预算表和删减顺序。`

验收要点　预算总额不能按人重复放大，去掉住宿费用，未查到的价格明确标估算。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L29-L55) · MIT

### [旅行向导 · 限定附近去处](../../patterns/chat-travel-guide/PROMPT.md)

替换模板中的城市和偏好。提供可选地点清单时可离线练习，真实行程另核实开放时间。

`读取 patterns/chat-travel-guide/PROMPT.md 中的完整提示词，用于下面的材料。我在车站，只有 80 分钟，回站要留 15 分钟。甲博物馆单程步行 15 分钟，至少参观 40 分钟。乙展厅单程 10 分钟，参观 35 分钟。只从两者中推荐。`

验收要点　甲需要 85 分钟，乙需要 70 分钟。推荐乙并给出回站余量。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L12) · CC0 1.0 · prompts.csv 第 12 行 · Travel Guide · koksalkapucuoglu
