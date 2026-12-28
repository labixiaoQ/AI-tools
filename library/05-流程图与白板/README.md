[返回总目录](../README.md)

## 流程图与白板

### [FlowMotion 口述转流程](../../packs/community/skills/flowmotion-skill/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/flowmotion-skill/SKILL.md，只在本次任务中使用这个方法。把口述“先查库存，缺货先登记，到货再通知，有货则付款，付款失败回到订单”整理成一张图和三步讲解。`

验收要点　缺货和支付失败要回到不同节点，不能省略等待过程。

来源 · [上游原文 · julilaoshi/flowmotion-skill](https://github.com/julilaoshi/flowmotion-skill/blob/cc730ec7f70c92aa6b2731f8fd3c4dedb5f01a6e/skill/SKILL.md) · MIT

### [业务流程转 Mermaid](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【流程说明】转为 Mermaid flowchart。先列角色、起点、决策条件、成功和失败终点。节点用短英文 ID 和带引号的中文标签，分支写明条件。
>
> 输出可粘贴的源码，附正常、异常两条走查路径。标出无出口循环和未定义条件，不凭空补业务规则。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「业务流程转 Mermaid」模板。画请假流程。通过则归档，拒绝则通知申请人并结束。`

验收要点　两个分支都有终点。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L95-L99)

### [从日志还原时序图](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【脱敏日志】按请求 ID 区分并发链路，列出参与者、消息方向、超时与重试。不能确认的先后关系用注释标注。
>
> 输出 Mermaid sequenceDiagram 和消息到日志行号的对照。不要在图中保留令牌、邮箱或真实用户标识。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从日志还原时序图」模板。日志为t1客户端发请求、t2服务器超时、t3客户端重试、t4成功，画时序图。`

验收要点　保留超时和一次重试。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L101-L105)

### [流程图走查与边界测试](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【流程图源码或步骤】展开成路径表，列出每条路径的输入条件、经过节点、终点和外部写操作。找出不可达节点、无出口循环与重试导致的重复写入。给每个问题一条可复现输入，并交付最小改图建议。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「流程图走查与边界测试」模板。提交订单后超时就重新提交，成功才退出。找出两个风险。`

验收要点　指出无重试上限和重复订单，建议幂等键与终止条件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L107-L109)

### [信息图转可编辑 SVG](../../patterns/infographic-svg/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/infographic-svg/PROMPT.md 中的完整提示词，用于下面的材料。附上我画的三列信息图。标题“周报”、三列数字 18、12、6 都要保留成可编辑文本。`

验收要点　在矢量编辑器中单独改掉 12，核对其余元素没有被栅格化或错位。

来源 · [上游原文 · op7418/guizang-s-prompt](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Text/%E4%BF%A1%E6%81%AF%E5%9B%BE%E8%BD%AC%E5%8F%AF%E7%BC%96%E8%BE%91SVG.md?plain=1#L22-L39) · MIT

### [Graphviz · 生成可编辑关系图](../../patterns/chat-diagram-generator/PROMPT.md)

替换原版末尾的主题和节点数，把必要的边写清楚。用 Graphviz 检查语法和方向。

`读取 patterns/chat-diagram-generator/PROMPT.md 中的完整提示词，用于下面的材料。请生成 DOT 源码。“申请、审核、退回、修改、通过、归档 [6]”。审核可通过或退回，修改后回到审核，通过后才归档。使用中文标签，不添加隐含节点。`

验收要点　共 6 个节点，存在退回→修改→审核的环路。检查没有从退回直接连到归档的边。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L233) · CC0 1.0 · prompts.csv 第 233 行 · Diagram Generator · philogicae
