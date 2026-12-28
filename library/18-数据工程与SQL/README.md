[返回总目录](../README.md)

## 数据工程与 SQL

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
