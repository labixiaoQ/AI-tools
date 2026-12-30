[返回总目录](../README.md)

## 科研绘图与数据

### [AgentFigureGallery](../../packs/community/skills/agent-figure-gallery/SKILL.md)

在 AI-tools 根目录复制下方案例，按需读取入口。完整检索需另配上游 CLI 和索引。本站不内置第三方图库，也不会自动写入偏好。

`读取 packs/community/skills/agent-figure-gallery/SKILL.md，只在本次任务中使用这个方法。我在比较两版 Agent。每版每项测 100 次，检索成功 64→71，导航 73→70，规划 55→55。请按原版的选图原则，先比较配对点图和差值图，说明正文该用哪张，再用我的数据写绘图脚本、导出 SVG。保留退步和持平项。仅在当前任务中用直接标注和浅网格，不写偏好，不下载图库。若未检索到参考图，明确说明。`

验收要点　三项都要出现，零值需有标记。没有逐次结果，不能作配对显著性推断。不要声称已检索、学习偏好或运行上游软件。

来源 · [上游原文 · Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery/blob/53fbfa2c566bcf577fc7944184709a0f8b798e71/skills/agent-figure-gallery/SKILL.md) · MIT

### [从 CSV 画论文结果图](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 读取【数据路径和字段说明】，先核实独立样本单位、重复行、缺失值、分母和指标方向。按【目标期刊栏宽】选择能展示差异与分布的图形。没有足够重复时不要自行画误差带。
>
> 交付可复跑的 Python 脚本、SVG、PDF 和图注，解释误差含义与样本量。从源数据抽两项核对图中数值。不能执行时仅给代码并标注。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从 CSV 画论文结果图」模板。直接用内联CSV数据绘图。列为组、成功、总数，两行为A,9,20和B,8,20。`

验收要点　纵轴45%与40%，显示分母。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L77-L81)

### [方法图与图注](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 从【方法段】提取模块、输入输出、训练和推理路径。先列有原文依据的连接，虚线表示可选路径，明确图例。找出只在训练时可见的信息。
>
> 交付可编辑的 SVG 源码和一段独立可读的图注。检查箭头方向、文字遮挡、黑白打印区分度，不把假设画成实验结果。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「方法图与图注」模板。检索后重排再生成，训练标签只输入重排器的损失项。画方法图。`

验收要点　标签不进入推理链。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L83-L87)

### [实验日志失败归因](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 阅读【日志片段和终止规则】。按样本记录最后成功步骤、首次可见异常、终止事件和缺失信息。把环境错误、工具异常、模型决策、输出解析和评分异常分开。仅在有直接证据时标根因，另列下一次要增加的日志字段。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「实验日志失败归因」模板。样本7先返回空字符串，解析器随后报错，最终记0分。只有这三条记录。`

验收要点　可确认解析失败，空字符串成因未知，建议补原始响应和异常状态。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L89-L91)

### [如何展示一组偏态数据](../../patterns/chart-choice/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/chart-choice/PROMPT.md 中的完整提示词，用于下面的材料。比较三种算法各 20 次运行的耗时，少量试次超过一分钟。我要投到单栏论文，怎样同时展示典型水平和长尾？`

验收要点　看方案有没有交代超时点、样本量、单位及对数坐标的含义。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L98-L117) · MIT
