[返回总目录](../README.md)

## 文献检索与综述

### [核验论文引用](../../.agents/skills/citation-verification/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$citation-verification 我的笔记记为“Attention Is All You Need，2018，证明所有任务都无需循环网络”。请核对出处、年份与结论范围，给可检查的链接。`

验收要点　区分首发与版本年份，指出任务范围，无法访问的出处标待核。

来源 · [上游原文 · Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar/blob/edc023c5a072be702ec743a79f5e32ce64fa8c6c/skills/citation-verification/SKILL.md) · MIT

### [批判性整合综述](../../packs/community/skills/write-critical-literature-review/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/write-critical-literature-review/SKILL.md，只在本次任务中使用这个方法。甲研究追踪一个学期，乙只测课后即时成绩，两者对反馈效果看法相反。先搭一个综合矩阵并列出需补的材料。`

验收要点　测量时间和研究对象分列，避免把不同结局当矛盾，也不要声称全面覆盖。

来源 · [上游原文 · ozzyzhou99/critical-integrative-review-skill](https://github.com/ozzyzhou99/critical-integrative-review-skill/blob/0751e26affe862cbfcace5afa60f74acccc41198/write-critical-literature-review/SKILL.md) · MIT

### [Literature Review · 检索日志与综述样稿](../../packs/community/skills/literature-review/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/literature-review/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。练习表里有 7 条模拟记录。纳入有真实中断测试且报告恢复表现的研究。先按记录去重，再按研究归并。请列出每步的记录数、报告数和研究数，无法取得全文的单列。只处理给定表，不外查。`

验收要点　同一论文的重复索引和同一研究的不同报告是两种情况。不要把 2 份报告写成 2 项独立研究。

来源 · [上游原文 · pinshuai/literature-review-skill](https://github.com/pinshuai/literature-review-skill/blob/ed62a2899202707b58e87e4cd6ae45792772fe58/SKILL.md) · MIT

### [扩大检索与排除噪声](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 围绕【研究问题、时间范围、已知代表作】列中英文同义词、相邻概念和常见歧义。给出一条高召回、一条高精度和一条寻找反例的检索式，注明适用平台。
>
> 有搜索能力时实际检索并记录日期、命中来源和漏掉的已知论文。没有搜索能力时只交付检索计划。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「扩大检索与排除噪声」模板。为2022至2025年长文档检索评测设计检索式，排除图像检索。`

验收要点　列出时间窗和文本检索限定词。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L35-L39)

### [相关工作证据矩阵](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 只用【论文全文或摘要】制作矩阵，每行一项独立研究，列出任务、训练与测试划分、资源预算、基线、指标定义、主要结果、局限及出处。预印本和正式版合并标注。
>
> 给出最公平的两组比较与一组容易误读的比较。只看到摘要的字段显式标记，缺失值不要补全。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「相关工作证据矩阵」模板。只有摘要A报告准确率，摘要B报告召回率。整理对照表。`

验收要点　不在两种指标间直接排名。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L41-L45)

### [查引用是否真的支持论点](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 逐句核对【含引用的段落】和【被引文献】。判断直接支持、部分支持、冲突、无关或无法核验。把相关性、因果和作者推断分开。
>
> 每条给出句子编号、文献定位、理由、最小修改稿。找不到来源时保留待核标记，不生成新引文。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「查引用是否真的支持论点」模板。正文称减少一半延迟，表2仅报告100ms变为80ms。核对引文。`

验收要点　指出实际下降20%。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L47-L51)

### [综述筛选分歧仲裁](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 用【纳入条件】【排除条件】【摘要】【两名筛选者的理由】做复核。按条件给出证据位置、满足或不满足、信息不足。正文缺失时不要直接判为不满足。输出分歧来源、建议标签和需要从全文查的一句话。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「综述筛选分歧仲裁」模板。要求有随机对照。摘要只说分为两组。甲判纳入，乙判排除。`

验收要点　随机分配信息不足，进入全文复核，不按票数裁决。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L53-L55)
