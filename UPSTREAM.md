# 更多 Skill 和 Prompt 的原始出处

[返回首页](README.md) · [直接可用的本地案例](library/README.md) · [外部工具](CATALOG.md)

最新收录见 [高星与推荐目录](POPULAR.md) 和 [随库原文及许可](THIRD_PARTY.md)。以下保留此前收集的原始出处。这里的链接用于阅读和选用，不能据此推断文件已安装。需要直接调用时，请先看本地案例。每项都指向具体提交，方便核对版本。

- [首批原版精选](#recent)
- [按工作流查找](#workflows)
- [按编号查找提示词](#prompts)

<a id="recent"></a>
## 原版精选

| 用途 | 原始文件 | 选用建议 |
|---|---|---|
| 演示 · Skill | [Anthropic · PPTX](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/pptx/SKILL.md) | 以可编辑对象、真实版式和验证流程为主。 |
| 演示 · Skill | [Agent-Skill · Slides](https://github.com/tanght/Agent-Skill/blob/3c822f243aae726eeed47d48be9a1a30cc3bfaeb/slides/SKILL.md) | 带有布局检测和渲染工具，规定用 PptxGenJS 编写。 |
| 演示 · Prompt | [SlideSpeak · Basel](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/basel/PROMPT.md) | 用瑞士网格、极简配色和大号字做演讲。 |
| 演示 · Prompt | [SlideSpeak · Economist Style](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/economist-style/PROMPT.md) | 用短标题和数据图组织一页的阅读顺序。 |
| 科研绘图 · Skill | [Nature Figure](https://github.com/lex8777/nature-skill/blob/b2a084810fe3399b3608133057124f65126f2671/skills/nature-figure/SKILL.md) | 期刊图的统计表达与版面规范，支持 Python 和 R。 |
| 科研绘图 · Skill | [K-Dense · Scientific Visualization](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-visualization/SKILL.md) | 专门检查不确定性、图形可读性和无障碍设计。 |
| 科研绘图 · Prompt | [Data Visualization taste](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | 给数据图的视觉取舍建议，强调读者能否快速看出结果。 |
| 科研绘图 · Prompt | [Scientific Vibe Coding · Visualization](https://github.com/Liu-MingH/Scientific-research-SKILL/blob/c452829068ea2ed87b333130156a2eb0c8aa438a/prompt-templates.md) | 独立的投稿制图提示，提供字号、矢量输出和可访问性要求。 |
| 英文写作 · Skill | [Scientific Writing · YuanZHAO321](https://github.com/YuanZHAO321/Scientific-Writing/blob/44b95b225866b463b8148dc612638b27bf60ec90/SKILL.md) | 以论文的核心论点、段落衔接和英文句子为编辑对象。 |
| 英文写作 · Skill | [K-Dense · Scientific Writing](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-writing/SKILL.md) | 从原始证据到可核实的科研叙述，带写作与审稿参考。 |
| 英文写作 · Prompt | [AI Boost · Nature-Style Scientific Writing](https://github.com/ai-boost/awesome-prompts/blob/f30a0b69b0e8059bc7491e8ac1835c47c6b7ce1c/prompts/nature_style_scientific_writer.txt) | 完整的论证与文章结构指令，面向科研作者。 |
| 英文写作 · Prompt | [Academic Text Refinement Assistant](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | 明确关注自然的学术表达、原意与段落结构。 |
| 调研 · Skill | [SkillMedev · Research Synthesis](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/research-synthesis/SKILL.md) | 把多份材料按问题聚类，比对矛盾与证据缺口。 |
| 调研 · Skill | [Claude Code Recipes · Research Synthesis](https://github.com/sgharlow/claude-code-recipes/blob/9157c9adeb7d3df873e923299a7190878638202f/skills/research-synthesis/SKILL.md) | 区分来源共识与共享数据，附原作者的操作示例。 |
| 调研 · Prompt | [Claude Cowork · Cited Research Memo](https://github.com/claude-cowork-training/claude-cowork-prompts/blob/fd5ec43eb8baaabaead3d5a9808bca1f8cfae958/prompts/research-summarization.md) | 独立的多文档备忘录提示，要求引文与反证可查。 |
| 调研 · Prompt | [Claude Code Recipes · Recipe 7](https://github.com/sgharlow/claude-code-recipes/blob/9157c9adeb7d3df873e923299a7190878638202f/recipes/Recipe-007-Research-Synthesis.md) | 同一项目另有正式长版提示，可和作者自己的 Skill 对比。 |
| 摘要 · Prompt | [Research Writing Prompts · 4.2](https://github.com/dengzhe-hou/research-writing-prompts/blob/158fa3a9ac36025a3643c0790b657c956a06548e/CATALOG.md) | 用明确的证据、篇幅和论证约束写英文摘要。 |
| 摘要 · Prompt | [Academic Writing · Abstract](https://github.com/LeSinus/chatgpt-prompts-for-academic-writing/blob/909ff41a0f023eeeaac1a8b29e62412756d2234c/README.md) | 一行原版提示，与长提示对照。 |

<a id="workflows"></a>
## 按工作流查找

每条附有一个示例输入和一个可以核对的结果。阅读原文后再决定是否安装。部分项目依赖特定服务或本地工具。

| 分类 | 上游工作流 | 示例输入 | 验收要点 |
|---|---|---|---|
| 论文写作与润色 | [中文论文改稿](https://github.com/Findddx/codex-cn-paper-skills/blob/f60dc3f3613a0b4d740de793c4669d350bb48f3d/chinese-academic-writing-cn/SKILL.md) | 将“所有学生都更喜欢录播，班内20人有12人选择录播”改为论文结果段。 | 限定为该班样本，给出12人和60%，不外推所有学生。 |
| 论文写作与润色 | [中文学位论文 Word 排版](https://github.com/Findddx/codex-cn-paper-skills/blob/f60dc3f3613a0b4d740de793c4669d350bb48f3d/word-academic-docx-cn/SKILL.md) | 模板规定一级标题黑体三号、正文宋体小四。为“1 方法”和“采用配对设计。”给出样式映射与检查步骤。 | 标题使用一级大纲，正文不进入目录，给出更新目录的方法。 |
| 论文写作与润色 | [机器学习论文论证](https://github.com/Hoemr/ml-paper-writing/blob/c7fb983706c84a78fff48fe2c624b6aa14f17e54/SKILL.md) | 缓存使同一测试集平均延迟从80ms降为52ms，精度未测。起草英文结果段并指出必要对照。 | 延迟下降35%，不能声称无损，补同硬件与精度对照。 |
| 论文写作与润色 | [论文阅读报告](https://github.com/zLanqing/codex-claude-academic-skills/blob/7ed6377f0efb6a38951b48ef03b19d996e454b1f/office-academic-skill/SKILL.md) | 材料只有摘要“引入缓存”和表2“耗时12秒降至9秒”。写三条组会阅读笔记。 | 标注摘要与表2，注明仅有片段，列出未给的硬件条件。 |
| 论文写作与润色 | [论文结构设计](https://github.com/zLanqing/codex-claude-academic-skills/blob/7ed6377f0efb6a38951b48ef03b19d996e454b1f/research-writing-skill/SKILL.md) | 主题是低算力设备的图像分类。已测单一设备延迟，没测功耗。列引言三段提纲。 | 有动机、问题、贡献，不能把功耗节省列为已证贡献。 |
| 文献检索与综述 | [文献综述与筛选](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/literature-review/SKILL.md) | 只做方案。研究2022至2025年检索增强对问答事实性的影响，要求有无检索对照。给出两条检索式和筛选表头。 | 包含RAG及事实性同义词、有无检索基线、年份和排除原因，命中数留空。 |
| 调研与资料整理 | [多轮专题调研](https://github.com/AnEntrypoint/deep-research/blob/116a72361beeb62c148234a205f59640b5224582/skills/deep-research/SKILL.md) | 离线比较两款工具。甲手册说可离线编辑，乙公告只说可导出PDF。哪款适合断网写作？ | 优先甲，乙离线能力未知，建议断网新建并重开文件验证。 |
| 科研绘图与数据 | [科研架构示意图](https://github.com/plbbl/academic-diagram-skill/blob/501efb0208bf865897079fa05844c249f0736077/SKILL.md) | 画一个方法图。图像经过编码器和分类头得到预测，真实标签只参与训练损失。输出独立SVG。 | 推理链不含标签，损失有两条输入，虚线含义有图例。 |
| 流程图与白板 | [Mermaid 绘制与修复](https://github.com/henryennis/mermaid-js-for-agents/blob/ca41585818e5b8eb2ff753644afd45e1f95ad2dc/skills/mermaid-diagrams/SKILL.md) | 画支付流程。成功出单，失败仅重试一次，再失败转人工。用中文标签。 | 两次失败后必到人工，两次成功路径均可出单，无无限重试。 |
| 演示与 PPT | [可编辑 PowerPoint](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/pptx/SKILL.md) | 制作两页16比9周报。第一页标题“迭代回顾”，第二页用可编辑柱图比较三周完成数4、7、6。 | 两页，三个柱值正确，文本和图表可编辑，说明渲染情况。 |
| 演示与 PPT | [HTML 演示文稿](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md) | 生成单文件HTML三页演示，讲解输入、检索、引用三个步骤，支持键盘翻页和投屏。 | 断网可开，方向键正常，窄屏不裁掉正文，无远程资源。 |
| 图像生成与设计 | [界面设计与可用性](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/.claude/skills/ui-ux-pro-max/SKILL.md) | 为手机上的文献列表设计搜索、收藏和空结果状态，屏宽375px，给出CSS变量和布局说明。 | 能分清已收藏、未收藏，空结果提供重置，键盘焦点可见。 |
| 视频与音频 | [Seedance 视频提示词](https://github.com/bytedance/agentkit-samples/blob/0149f66b063843aaa398f1d483520ea055794640/skills/byted-sol-seedance-prompt/SKILL.md) | 写一条6秒竖屏视频提示词。陶杯在窗边，蒸汽缓慢上升，最后两秒镜头轻推。 | 前4秒固定，末2秒推进，杯子不变形，不引用未提供素材。 |
| 视频与音频 | [多平台分镜](https://github.com/ouxxyy/storyboard-scavenger/blob/96b871904d4a1217375de89653706e67bac4c807/SKILL.md) | 做9秒街景短片，黄色自行车从左到右经过书店和桥，拆三镜，分别写中文提示词。 | 每镜3秒，车身颜色与方向连续，店面到桥的过渡明确。 |
| 视频与音频 | [Remotion 视频编排](https://github.com/remotion-dev/skills/blob/2d814248b8204fd4ee081ec67a8d334f020a3b88/skills/remotion-best-practices/SKILL.md) | 用30fps规划10秒数据展示。2秒标题、6秒柱图、2秒结尾。给出TSX片段和帧表。 | 总300帧，三段起点0、60、240，最后有效帧299。 |
| 办公与 App 自动化 | [Word 文档编排](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/docx/SKILL.md) | 生成项目纪要docx。一级标题“例会”，二级标题“待办”，三列表格填写“跑回归、林、周四”。 | 标题为实际样式，负责人和截止时间分列，文件可重开。 |
| 办公与 App 自动化 | [Excel 公式与对账](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/xlsx/SKILL.md) | 生成采购表。纸2包每包18元，笔3盒每盒12元。设置小计和合计公式。 | 两个小计均36，合计72，改数量能重新计算。 |
| 办公与 App 自动化 | [PDF 内容提取](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/pdf/SKILL.md) | 先用两页模拟输入演示提取。第1页写“项目 数量，书 3”，第2页写“项目 数量，笔 5”。输出CSV并标页码。 | 只保留一次表头，书和笔分两行，来源为1和2，说明未解析真实文件。 |
| 学习与生活 | [Obsidian 笔记](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/obsidian-markdown/SKILL.md) | 把“周五组会讨论检索增强，阿林负责准备评测集”拆成会议和主题两篇互链笔记。 | 两个文件名明确，双链可对应，任务归属保留。 |
| 学习与生活 | [Obsidian 关系画布](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/json-canvas/SKILL.md) | 输出一个 .canvas 文件，节点依次为“原始数据”“清洗”“统计”，从左向右。 | 三个节点和两条有向边，ID 全部有效。 |
| 科研绘图与数据 | [Jupyter 实验笔记本](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) | 做一个教程 ipynb，输入分数 60、75、90，用标准库计算均值和中位数，写一段解读。 | 均值和中位数都是75，新内核可从头运行，未运行时不要写虚构输出。 |
| Codex 与 Agent | [浏览器验收](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright/SKILL.md) | 为这个工具库的 index.html 设计测试，覆盖搜索“分镜”、清空条件和手机宽度，先给测试表。 | 每项有操作与可观测结果，未执行的测试不写通过。 |
| Codex 与 Agent | [协作撰写技术文档](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/doc-coauthoring/SKILL.md) | 为实验室共享GPU写一页预约说明。每天上限4小时，取消规则未定，读者是新生。 | 明确时数、读者和未确认的取消规则，不代定处罚。 |
| 办公与 App 自动化 | [团队内部沟通](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/internal-comms/SKILL.md) | 写一份群公告草稿。检索页面已上线，导出仍在测试，周五请小周回归。不发送。 | 不能把导出写成已上线，保留周五与小周。 |
| Codex 与 Agent | [模型评测方案](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/11-evaluation/lm-evaluation-harness/SKILL.md) | 给模型A和B设计同一选择题任务的冒烟测试，只取10条，零样本。不实际运行。 | 配置条件一致，记录逐题预测，不把10题当成正式排名。 |
| 科研绘图与数据 | [论文数据可视化](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/20-ml-paper-writing/academic-plotting/SKILL.md) | 用 Python 画两组成功率，A 9/20，B 8/20，单栏宽85mm。请标注分母。 | 45%和40%，条形图从零开始，不添加虚构误差线。 |
| 演示与 PPT | [学术会议口头报告](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/20-ml-paper-writing/presenting-conference-talks/SKILL.md) | 做4分钟短讲提纲。问题是延迟高，方法为缓存，表1显示延迟从90ms到60ms，未测内存。 | 总240秒，明确表1和内存局限，备份页不占主讲时间。 |
| Codex 与 Agent | [系统化故障定位](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) | 函数 mean(xs) 返回 sum(xs)/len(xs)，空数组时报错。约定空输入返回None，给出最小修复与验证。 | 空数组返回None，单个零依旧返回0，普通非空数组不变。 |
| Codex 与 Agent | [测试驱动小改动](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) | 用 Python unittest 为 normalize_tag 写测试和实现。去掉首尾空格，转小写，空白输入返回空串。 | 检查大小写、空白和空串，分别记录实现前后结果。 |
| Codex 与 Agent | [交付前验证](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) | 评估发布结论。单测日志显示20项通过，集成测试未运行，构建结果未知。 | 只能确认单测通过，列出集成测试和构建缺口。 |
| 文献检索与综述 | [引文与 BibTeX 核验](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/citation-management/SKILL.md) | 离线检查两条模拟文献。a 和 b 的 DOI 均写作 10.0000/example，年份分别为 2024 和 2025，标题完全相同。 | 列为潜在重复，保留两个键与年份差异，不声称已查到真实 DOI。 |
| 论文写作与润色 | [投稿前模拟评审](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/peer-review/SKILL.md) | 只审我的模拟摘要。“模型胜率从50%提高到60%，所以在所有任务上显著更好。”给两项主要意见和修改建议。 | 指出缺少样本量、配对或检验信息，以及外推过度。保留10个百分点的描述性差异。 |
| 科研绘图与数据 | [数据表初检](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/explore-data/SKILL.md) | 字段为任务、尝试、秒数。记录为 A/1/5、A/2/3、B/1/空。列出统计单位、缺失和候选键。 | 3次尝试、2项任务、1个缺失。尝试序号单独不唯一，不直接把重试去重。 |
| 科研绘图与数据 | [汇报前复算](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md) | 甲组9/10成功，乙组1/90成功。报告把两组成功率等权平均写成“全部试次成功率”。请核算。 | 全部试次为10%，等权约45.56%，明确两者分母与用途。 |
| 科研绘图与数据 | [可筛选的数据看板](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/build-dashboard/SKILL.md) | 做一个离线页面。东区完成3/5，西区完成4/5。可以按区域筛选，有合计、柱形图和明细表。 | 初始70%，东区60%，西区80%，清空筛选后回到70%，断网可用。 |
| 流程图与白板 | [项目排期与甘特图](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/gantt-chart-visualization/SKILL.md) | 从周一开始，采集2天，清洗1天，写作2天，清洗和写作均在采集后并行，二者完成后评审1天。给出排期。 | 清洗周三，写作周三至周四，评审周五。不能把并行任务加总为6天。 |
| 流程图与白板 | [深浅主题 SVG 图解](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-diagram/SKILL.md) | 画“采集→清洗→统计”，另加从清洗到复核的分支。交付白底和深色两份 SVG 源码。 | 两版均有4个节点3条边，坐标一致，文字可编辑且分支方向正确。 |
| 图像生成与设计 | [信息图版式与提示词](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-infographic/SKILL.md) | 120人报名，90人复核，45人通过。写一张竖屏漏斗海报的版式与中文配文，暂不出图。 | 相邻环节转化率为75%和50%，总体为37.5%，标清分母。 |
| 演示与 PPT | [图片式视觉演示](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-slide-deck/SKILL.md) | 做三页“城市雨水花园”科普分享，依次讲积水、渗透、维护。每页一条画面提示词。 | 三页共用配色且主视觉有变化，明确图片式页面的编辑限制。 |
| 视频与音频 | [SRT 字幕与毫秒时间轴](https://github.com/remotion-dev/skills/blob/2d814248b8204fd4ee081ec67a8d334f020a3b88/skills/remotion-captions/SKILL.md) | 将两条模拟字幕转成 Caption 数组。00:00:00,500 至 00:00:02,000 为“开始”，00:00:01,900 至 00:00:03,000 为“下一步”。 | 两段为500–2000和1900–3000毫秒，指出重叠100毫秒，保留原始时间。 |
| 视频与音频 | [成片技术质检](https://github.com/ddfzhh/qc-video/blob/bd626d264f703d49dc876ad79cd096b16820ebdf/SKILL.md) | 以下是模拟日志，未提供视频。片头黑场0–0.6秒，画面38–42秒冻结，片尾静音2秒。按优先级列复核点。 | 优先复查中段4秒冻结，片头尾标为待看，不伪称已扫描或修过视频。 |
| 办公与 App 自动化 | [飞书日程与待办交叉检查](https://github.com/larksuite/cli/blob/c1a2a8afdbabd612be2294feb862a0f8277203f4/skills/lark-workflow-standup-report/SKILL.md) | 只用模拟日程。9:00–10:00组会，9:30–10:30讨论，10:15校对截止。整理站会卡片，不改日历。 | 标出9:30到10:00重叠30分钟和校对风险，未发送或改期。 |
| 办公与 App 自动化 | [未读邮件初筛](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-gmail-triage/SKILL.md) | 只读两条虚构邮件摘要。财务发来“差旅报销请补件”，图书馆发来“本周书讯”。给出分组和待确认点。 | 补件为待处理，材料和截止时间未知。书讯为资讯，无须真实账号。 |
| 办公与 App 自动化 | [会前一页纸](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-workflow-meeting-prep/SKILL.md) | 只用这些信息。30分钟选型会，参会人为产品和开发，备选甲乙，成本表只有链接。写会前简报。 | 总议程30分钟，成本未知，明确所需决策和需要补齐的证据。 |
| 学习与生活 | [课程笔记复习视图](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/obsidian-bases/SKILL.md) | 为 Courses 文件夹写 .base 方案，status 为 unread 或 read，review 为日期。列出未读按日期排序，未填日期单列。 | 两种视图互不重复，已读不混入未读，不修改源笔记。 |
| Codex 与 Agent | [Inspect 评测日志复盘](https://github.com/meridianlabs-ai/inspect-skills/blob/454a1bca7a9c374fdff632cb371536e284b8fb54/plugins/inspect-skills/skills/analyzing-logs/SKILL.md) | 只用摘录。运行A样本1成功、2超时，运行B样本1失败、3成功。哪些能逐样本比较？ | 只有1能配对，2和3单列，两次总体成功率相同也不能推出性能等价。 |

<a id="prompts"></a>
## 按编号查找提示词

打开对应文件，搜索第二列的章节、角色名或标题。文件很大时可以先下载再搜索。

| 提示词 | 定位 | 示例 | 验收要点 |
|---|---|---|---|
| [W01 论文中译英 LaTeX](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 中转英-latex | 保留宏和引用键，翻译“如图\ref{fig:a}所示，准确率为95\%。” | 标签、转义和百分数不变。 |
| [W02 论文英译中 LaTeX](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 英转中-latex | 翻译“We observe a small gain on set A only.” | 保留 only 对测试集的限制。 |
| [W03 Word 中文转英文](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 中转英-word | 翻译“对十名参与者开展访谈，其中七人选择方案甲。”用于 Word。 | 保持样本口径，不加 LaTeX 转义。 |
| [W04 Word 中文规范表达](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 中转中-word | 改写“我们跑了5次，感觉新版快一点，均值从2秒降到1.8秒。” | 保留次数和数值，删除主观评价。 |
| [W05 精简句子](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 缩写 | 压缩“The aim and purpose of this study is to evaluate the latency of the system.” | 保留评估延迟的目的，删掉重复措辞。 |
| [W06 补充论述](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 扩写 | 扩写“只测试一种设备。”已知另一型号暂不可用。 | 说明外推限制，不虚构其他设备性能。 |
| [W07 英文学术润色](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 表达润色（英文论文） | 润色“Under the same budget, our method gets 8 wins out of 20 trials.” | 维持相同预算和8/20，不添加新基线。 |
| [W08 中文学术润色](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 表达润色（中文论文） | 润色“我们给所有模型都分了200步，然后看它最后成没成功。” | 明确每个模型的步数预算与评价标准。 |
| [W09 论文逻辑检查](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 逻辑检查 | 检查“样本共20人，其中12人同意，所以同意比例为75%。” | 指出实际比例60%，标出冲突位置。 |
| [W10 英文自然表达](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 去 AI 味（LaTeX 英文） | 精简“It is crucial to highlight that the model may fail in low light.” | 保留 may 和低照度，不保证通过任何检测。 |
| [W11 中文自然表达](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 去 AI 味（Word 中文） | 修改“毋庸置疑，本研究极其深刻地揭示了两组均值相差2分。” | 保留2分，移除空泛评价。 |
| [W12 论文架构图](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 论文架构图 | 根据“文本经编码器取向量，再检索文档并生成答案”写制图说明。 | 展示检索文档流向生成模块，节点可辨识。 |
| [W13 选择实验图型](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 实验绘图推荐 | 三种算法各跑20次，有逐次延迟和失败标记，请推荐图型。 | 可观察分布，说明如何单独呈现失败。 |
| [W14 图注撰写](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 生成图的标题 | 为横轴训练轮数、纵轴验证准确率、阴影为三次运行标准差的图写图注。 | 说明阴影定义和运行次数。 |
| [W15 表注撰写](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 生成表的标题 | 表内列是方法、成功率、平均用时，粗体表示列最佳。写英文表注。 | 说明成功率越高越好，用时越低越好。 |
| [W16 实验结果分析](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 实验分析 | 分析同一批任务上A成功9/20，B成功8/20，未提供逐次配对结果。 | 给出5个百分点差值，不推断显著性。 |
| [W17 审稿视角复核](https://github.com/Leey21/awesome-ai-research-writing/blob/df0af726a79109b8760c1b80d5dfc36ed44a6f1f/README.md) | 论文整体以 Reviewer 视角进行审视 | 模拟审稿。论文声称“跨域泛化”，但只给同一数据集的随机划分结果。 | 指出证据缺口，建议跨域留出或收窄主张。 |
| [I01 雪豹构图演进](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Snow Leopard in Melting Spring Landscape | 用最后一版构图改写为雪豹在岩石边抬爪，阴天自然光。 | 保留动物、姿态和视线，只选一个场景。 |
| [I02 微缩城市产品图](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Miniature 3D Diorama Product Promo | 将原模板的玻璃杯与纽约换成白瓷杯与苏州水巷。 | 45度微缩场景，杯内空间和街巷比例一致。 |
| [I03 等距微缩房间](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Tiny Isometric Room with Chibi Figure | 替换氛围为雨天阅读室，加入木地板、绿台灯，输出中文提示词。 | 等距切面，家具不越过房间边界。 |
| [I04 食物涂鸦](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Kawaii Doodle Food Photo Transformation | 以我自己的吐司照片为参考，添加手绘眼睛和星星。先只给提示词。 | 保留食物主体与原始构图，明确需参考照片。 |
| [I05 民俗风格扁平插画](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Whimsical Folk Flat Illustration with Doodle Elements | 将我的花园照片转为白底民俗插画，保留植物位置，输出提示词。 | 明确参考图、平面色块和装饰纹理。 |
| [I06 运动社团标志](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Premium 3D Sports Logo from Sports Equipment | 将品牌变量统一为虚构社团 Pine Run，以跑鞋和秒表构成图标。 | 名称一致，不出现原占位符。 |
| [I07 悬浮地图插画](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Isometric Diorama of a Floating Country Map | 替换国家字段为意大利，使用建筑与田野作微缩景观，不加文字。 | 等距视角和无标签构图，标明仅作示意。 |
| [I08 咖啡豆静物摄影](https://github.com/ych-chen/awesome-nano-banana-prompts/blob/b1eed2cbcae986860a448819a5146382090571ba/data/prompts.json) | Roasted Coffee Bean Pyramid in Orange Light | 用橙色侧光、深色背景和金字塔形咖啡豆写方形主图提示词。 | 有明确微距、反光与构图要求。 |
| [R01 英文翻译教练](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | English Translator and Improver | 把原示例改成“我想把今天的报告推迟到周五”，写一版礼貌英文。 | 只给译句，保留周五。 |
| [R02 模拟面试官](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Job Interviewer | 面试数据分析实习岗位。只问第一道SQL问题，等我回答。 | 一轮一问，不抢答。 |
| [R03 表格模拟](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Excel Sheet | 将任务、负责人、截止日放入首行，再添加“复核图表、小周、周四”。 | 三列清楚，区分模拟表格与真实文件。 |
| [R04 英语口语老师](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Spoken English Teacher and Improver | 练习餐厅点单。我说“I wants a soup.”，请纠错并继续一轮。 | 指出主谓一致问题，再追问一句。 |
| [R05 旅行向导](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Travel Guide | 把示例城市换成杭州，雨天只去室内，半天步行不超过两公里。 | 交通与开放时间需核查，不代购票。 |
| [R06 故事讲述](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Storyteller | 给八岁孩子讲一个小蜗牛学会分工的睡前故事，150字内。 | 有具体困难与解决方法，适龄简短。 |
| [R07 辩题分析](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Debater | 题目为“大学课程是否应该允许开卷考试”，给双方最强理由和反例。 | 分开价值判断与经验事实。 |
| [R08 短片编剧](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Screenwriter | 写30秒无对白短片，一个人发现邻居帮他收好了雨伞。 | 用可见动作表现转折，时间总和30秒。 |
| [R09 哲学辅导](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Philosophy Teacher | 用小组作业的例子讲清必要条件和充分条件。 | 包含正例和反例，逻辑方向明确。 |
| [R10 数学辅导](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | Math Teacher | 用掷一枚公平硬币两次解释至少一次正面的概率。 | 列四种等可能结果，答案3/4。 |
| [R11 写作教练](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | AI Writing Tutor | 帮我改进论点“网课很好，因为它非常好”，先指出问题再给追问。 | 指出循环论证，询问可衡量的标准。 |
| [R12 交互设计顾问](https://github.com/f/prompts.chat/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) | UX/UI Developer | 给五十篇读书笔记设计手机导航，允许按标签筛选。 | 说明主路径、筛选反馈和空结果。 |
| [L01 精简角色模板](https://github.com/langgptai/LangGPT/blob/c8864d748e7cb8437427721eed756f6e578e6c9b/LangGPT/templates/miniRole.md) | miniRole.md | 写中文阅读助手提示词，输入摘录，输出论点和出处，缺页码写未知。 | 保留可替换字段和缺失值规则。 |
| [L02 基础角色模板](https://github.com/langgptai/LangGPT/blob/c8864d748e7cb8437427721eed756f6e578e6c9b/LangGPT/templates/baseRole.md) | baseRole.md | 为社团活动排班助手写角色定义，输入可用时段、人数和场地。 | 有约束、冲突处理与输出表头。 |
| [L03 完整角色模板](https://github.com/langgptai/LangGPT/blob/c8864d748e7cb8437427721eed756f6e578e6c9b/LangGPT/templates/Role.md) | Role.md | 为论文图表核对员写结构化模板，区分原始数据、图注、错误位置和建议。 | 包含输入、能力边界、检查顺序、验收条件。 |
| [L04 多阶段任务模板](https://github.com/langgptai/LangGPT/blob/c8864d748e7cb8437427721eed756f6e578e6c9b/LangGPT/templates/autoGPT.md) | autoGPT.md | 把资料整理分成清点、去重、目录草稿三步，只规划，不写入或删除文件。 | 设置停止条件，未授权操作只列建议。 |
| [F01 论文结论速读](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/analyze_paper_simple/system.md) | system.md | 用给定摘要“小样本20人，随机分为两组，只记录了满意度，未测学习成绩”概括发现和证据边界。 | 不能把满意度写成学习效果，标明仅有摘要。 |
| [F02 主张与证据拆解](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/analyze_claims/system.md) | system.md | 分析“上线搜索后留存上升，因此搜索带来全部增长”，同期还调整了新手指引。只依据材料。 | 区分先后关系与因果，保留新手指引这个混杂因素。 |
| [F03 用户反馈分类](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/analyze_product_feedback/system.md) | system.md | 整理三条原话。“导出要点四次”“导出太难找”“夜间界面刺眼”。 | 导出问题两条、夜间体验一条，不外推到全体用户。 |
| [F04 演讲主线诊断](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/analyze_presentation/system.md) | system.md | 这份三分钟演讲用两分钟讲历史，50秒讲方法，10秒报数字，没解释数字。请提出修改意见。 | 定位缺少解释的问题，给出总时长不变的调整建议。 |
| [F05 课程概念关系图](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_conceptmap/system.md) | system.md | 根据“训练集用于拟合参数、验证集用于选模型、测试集用于最终评估”制作概念图。 | 三种数据角色不混淆，测试集不参与选模型。 |
| [F06 Markmap 大纲脑图](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_markmap_visualization/system.md) | system.md | 把“立项、实施、验收”整理为可粘贴到 Markmap 的 Markdown。实施包含开发和测试。 | 单一根节点，三阶段同级，开发和测试位于实施之下。 |
| [F07 视频章节时间码](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_video_chapters/system.md) | system.md | 根据转写生成章节。00:00:00 开场，00:02:30 演示，00:05:00 问答，00:06:00 结束。 | 起点依次为0、150、300秒，不编造超出6分钟的片段。 |
| [F08 三阶段阅读计划](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_reading_plan/system.md) | system.md | 只用给定资料。第一份是图论入门讲义，第二份是算法教材，第三份是最短路案例集。分三周阅读。 | 每周有范围和检验理解的练习，无虚构书名或章节。 |
| [F09 无答案自测题](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_quiz/system.md) | system.md | 为刚学统计的学生出三道有关均值、中位数和异常值的自测题，暂不公布答案。 | 有作答位置，先不泄露答案。 |
| [F10 概念复习卡](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_flash_cards/system.md) | system.md | 材料为“准确率是预测正确比例，召回率是找回正例的比例”。制成两条中文问答卡。 | 每张只考一个概念，两个分母不混用。 |
| [F11 正式邮件起草](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_formal_email/system.md) | system.md | 帮我写封邮件，向老师说明周三与实验冲突，希望改到周五下午。仅输出草稿。 | 有主题、冲突原因、备选时段，不虚构老师同意或发信状态。 |
| [F12 需求转验收条件](https://github.com/danielmiessler/Fabric/blob/3329b7cc723b48621684690df37f3e36d2326cfd/data/patterns/create_user_story/system.md) | system.md | 需求为“用户希望切换目录后保留搜索词，并能一键清空”。写用户故事和验收用例。 | 同时覆盖切换目录、无匹配结果与清空后的列表恢复。 |
