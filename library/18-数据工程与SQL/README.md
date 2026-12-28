[返回总目录](../README.md)

## 数据工程与 SQL

### [dbt · 从 SQL 补字段说明](../../packs/community/skills/documenting-dbt-models/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/documenting-dbt-models/SKILL.md，只在本次任务中使用这个方法。模型按 user_id 聚合已支付订单，计算 SUM(amount_cents) AS paid_total，排除 cancelled。给 schema.yml 补模型粒度、字段单位与排除条件，未知币种标待确认。`

验收要点　每位用户一行，金额单位保留分。不能直接写成美元或把缺失用户补成零。

来源 · [上游原文 · AltimateAI/data-engineering-skills](https://github.com/AltimateAI/data-engineering-skills/blob/9026f3cd03d3c5795f36da89a9d325bce5f3dbdb/skills/dbt/documenting-dbt-models/SKILL.md) · MIT

### [检查表连接后的重复计数](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 给定【表结构、主键和查询】，画清每张表一行代表什么。用最小反例演示连接如何改变统计值，写一个只读检查查询和修正版。不要连接生产数据库。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「检查表连接后的重复计数」模板。订单 1 有两条明细和三次支付尝试。连接后求订单金额。`

验收要点　指出六行放大，先分表聚合再连接。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L319-L321)

### [数据方案评审](../../patterns/review_design/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/review_design/PROMPT.md 中的完整提示词，用于下面的材料。每晚同步订单，按更新时间增量取数。重试时直接追加，没有唯一键。`

验收要点　指出重复入库和迟到记录的风险。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/review_design/system.md) · MIT

### [从表结构写 SQL](../../patterns/sql-request/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sql-request/PROMPT.md 中的完整提示词，用于下面的材料。PostgreSQL 表 events(uid, day)。数据是 (A,1)、(A,1)、(B,1)、(A,2)。按天算去重活跃人数，给只读查询和预期结果。`

验收要点　第一天为 2，第二天为 1。不要把事件行数当成用户数。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L61-L78) · MIT

### [数据管道设计评审](../../patterns/data-engineer-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/data-engineer-cn/PROMPT.md 中的完整提示词，用于下面的材料。同一批订单可能晚到 48 小时，任务每天跑一次。设计能安全重跑的处理流程，先列唯一键和回补窗口。`

验收要点　用同一批次重放两次，说明怎样验证总额不变，以及晚到数据如何修正。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/engineering/engineering-data-engineer.md) · MIT
