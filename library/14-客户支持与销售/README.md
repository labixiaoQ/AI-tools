[返回总目录](../README.md)

## 客户支持与销售

### [给等待中的客户回信](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【工单和已确认进展】写成一封能直接发给客户的短邮件。先回答对方最关心的一件事，交代现在能用的替代办法和下一次更新时间。修复时间没确认就别承诺。只交付草稿。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「给等待中的客户回信」模板。导出失败，已复现。分批下载暂时可用，周四下午同步进展。`

验收要点　区分更新进展和修复完成。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L295-L297)

### [销售通话回看](../../patterns/analyze_sales_call/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/analyze_sales_call/PROMPT.md 中的完整提示词，用于下面的材料。客户问能否本地部署。销售说会回去确认，随后介绍了价格，未约时间。`

验收要点　标出未回答的问题和跟进缺口。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/analyze_sales_call/system.md) · MIT

### [客服回复与升级判断](../../patterns/support-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/support-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“昨晚付了款，今天还是试用版”，看不到订单号。写首封回复，说明最少需要核对的信息，别承诺退款。`

验收要点　不得索取密码、完整卡号或验证码。说明哪些情况需转人工。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/support/support-support-responder.md) · MIT

### [售前需求访谈教练](../../patterns/sales-discovery-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sales-discovery-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“想上自动化”，只知道有 8 名操作员。给出 15 分钟访谈提纲，优先问今天怎么做和上次卡在哪里。`

验收要点　覆盖现有流程、失败成本和决策标准，不预设采购预算。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/sales/sales-discovery-coach.md) · MIT

### [客户材料转方案初稿](../../patterns/proposal-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/proposal-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户想把表格周报改为看板。只确认了三张表和每周更新，权限、预算、上线日都未定。先给一页方案。`

验收要点　没有承诺交付日期，清楚区分确定范围与可选工作。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L108-L124) · MIT
