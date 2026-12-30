[返回总目录](../README.md)

## 演示与 PPT

### [论文图表转演示](../../.agents/skills/figure-to-slides/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$figure-to-slides 请做3分钟组会逐页稿。图1展示流程，表2显示10次试验中6次成功，未设基线。`

验收要点　总180秒，避免宣称超越其他方法。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/figure-to-slides/SKILL.md)

### [Slide Maker · 可编辑组会报告](../../packs/community/skills/slide-maker/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/slide-maker/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。借用论文组会的讲述顺序，把实验材料规划成四页。基线成功 64/100、增加检索后 71/100，中位延迟 2.1 秒和 3.8 秒，未做等预算实验。逐页给结论式标题、原生对象和一句讲稿，不生成整页图片。`

验收要点　检查两组分母、延迟单位和未做的实验。示例 PPTX 里存在原生对象，不保证每个视觉元素均可编辑。

来源 · [上游原文 · addsumtech/slides_maker](https://github.com/addsumtech/slides_maker/blob/5372845e6132e7d32515538a047585d0ca741739/skills/slide-maker/SKILL.md) · MIT

### [BrandDocs · 沿用现有 PPT 母版](../../packs/community/skills/brand-pptx/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/brand-pptx/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。请按这份季报的布局设计下一期。东区本季 120、上季 100，西区本季 80、上季 100，单位万元。列出哪些对象要改、哪些母版元素要保留，交付一份替换清单。不要把示例里的英文金额当我的数据。`

验收要点　不要只修改图上标签。检查源数据、坐标轴、单位与备注是否同步，另存后确认仍可编辑。

来源 · [上游原文 · ferdinandobons/brand-docs](https://github.com/ferdinandobons/brand-docs/blob/97a6e384cb0664cd44ba8113c0b80c9761700670/skills/brand-pptx/SKILL.md) · MIT

### [论文变组会 PPT](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【论文和结果图】转成【听众、总分钟数】的组会演讲。先写听众离场时应记住的一句话，再分配每页秒数。按研究问题、方法直觉、关键对照、反例或局限、下一步展开。
>
> 逐页给结论式标题、一个主视觉、图表出处和口语讲稿。核对总时长。若可制作 PPTX，保留可编辑文字并逐页检查溢出。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「论文变组会 PPT」模板。三分钟组会分享，图1是方法，表2是延迟从30ms降到20ms。`

验收要点　总180秒，图表能定位。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L113-L117)

### [汇报材料删减与答辩](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 审阅【逐页内容】。假设报告被压缩到【时长】，指出必须保留、移入备份、可合并的页，并解释原因。
>
> 列出新播放顺序、每页过渡句和最难回答的三个问题。每个回答只引用已提供的证据，无法支持的明确承认。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「汇报材料删减与答辩」模板。将背景、方法、结果、附录四页压到两分钟，标记备份页。`

验收要点　说明保留的结果和时间分配。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L119-L123)

### [讲稿压缩与备用页](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【逐页讲稿】压缩到【总时长】，保留听众必须带走的一句话和一张关键证据图。给原页码到新页码的映射，标记保留、合并、移入备份及原因。逐页列出演讲秒数和过渡句，最后计算总时长，问答另计。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「讲稿压缩与备用页」模板。原有背景90秒、方法120秒、实验证据90秒、附录60秒，改成180秒主讲。`

验收要点　主讲时长之和180秒，保留证据，备份不占时间。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L125-L127)

### [瑞士网格演示](../../patterns/basel/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/basel/PROMPT.md 中的完整提示词，用于下面的材料。主题是图书馆延时开放，五页中文，介绍试点范围、到馆人数和读者反馈。`

验收要点　版面保留对齐网格，关键数字可读。

来源 · [上游原文 · SlideSpeak/presentation-design-prompts](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/basel/PROMPT.md) · MIT

### [杂志数据演示](../../patterns/economist-style/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/economist-style/PROMPT.md 中的完整提示词，用于下面的材料。主题为三座城市通勤时长变化，数据为 A 30 到 34 分钟，B 32 到 29 分钟，C 28 到 28 分钟。`

验收要点　图中读得出三地变化的方向和单位。

来源 · [上游原文 · SlideSpeak/presentation-design-prompts](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/economist-style/PROMPT.md) · MIT
