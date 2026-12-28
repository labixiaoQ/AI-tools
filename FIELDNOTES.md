# 多帖讨论与可复制原文

[全部原文](https://labixiaoq.github.io/AI-tools/?via=field) · [多处推荐或试用](https://labixiaoq.github.io/AI-tools/?via=repeat) · [含用户试用记录](https://labixiaoq.github.io/AI-tools/?via=results) · [许可说明](THIRD_PARTY.md)

共 29 项，其中 14 项有用户描述的实际结果。去重后有 39 个 Reddit 讨论串、17 条 X 帖子和 3 条其他链接。

从帖子中的工具名、任务描述、提示词原句反查项目和文件。单项至少有两处公开材料，可能来自同一人、同一模板的转载或整套项目的推荐。「多处推荐或试用」要求至少两处材料标为推荐或实测，包括负反馈，清单和转载不计。链接数无法代表独立用户数。实测指发帖人报告的结果，未由本库复现。旧版本、组合使用和短样本的效果都不一定能推广。

点「本地原文」可打开文件。prompts.chat 采用原版 CSV 的 prompt 字段，标注行号与贡献者。示例问题和占位符按自己的任务替换。技能阅读包保留入口及部分配套文档，未安装插件或附带运行脚本。文档内的相对链接针对完整上游目录，部分仅在完整包中有效。需要这些依赖时请查固定版本的上游项目。中文试用任务和验收项由本库编写。

- [论文写作与润色](#group-1)
- [文献检索与综述](#group-2)
- [调研与资料整理](#group-3)
- [科研绘图与数据](#group-4)
- [流程图与白板](#group-5)
- [演示与 PPT](#group-6)
- [图像生成与设计](#group-7)
- [视频与音频](#group-8)
- [办公与 App 自动化](#group-9)
- [学习与生活](#group-10)
- [Codex 与 Agent](#group-11)
- [产品与用户研究](#group-12)
- [市场与内容运营](#group-13)
- [求职与团队协作](#group-15)
- [教学与课程设计](#group-16)
- [技术写作与本地化](#group-17)
- [旅行与日常规划](#group-20)
- [思维方法与决策](#group-21)

<a id="group-1"></a>

## 论文写作与润色

### AI 写作导师 · 先评再改

[本地原文](patterns/chat-ai-writing-tutor/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L33) · prompts.csv 第 33 行 · AI Writing Tutor · devisasari

替换示例中的论文请求。附上论文目标、原段和可以补充的材料，明确只需要反馈。

- [Reddit · r/ChatGPT · 分享](https://www.reddit.com/r/ChatGPT/comments/109ymuo)　帖子以论文修改为场景，示范怎样要求写作反馈。
- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyf9bw)　另一个版块单列这个角色。两处文字接近，不能据此推断有两次独立测试。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　清单包含相同角色，适合了解这一版的使用背景。

**试用任务**

```text
这是讨论段。“Our model is more robust. It wins on Map A and loses on Map B. This confirms its broad applicability.” 先问两句帮助我收窄结论的问题，指出需要回查的证据。不要直接重写。
```

**验收要点**　注意两个地图方向相反，追问指标和重复次数，不能把广泛适用当作已证实。

### 期刊评阅 · 核对证据是否足够

[本地原文](patterns/chat-journal-reviewer/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L122) · prompts.csv 第 122 行 · Journal Reviewer · devisasari

只用获准处理的稿件，用摘要和方法替换原文示例标题。明确禁止推测未提供的结果。

- [案例集 · 输出示例](https://www.theinsaneapp.com/wp-content/uploads/2023/08/Awesome-ChatGPT-Prompts-PDF.pdf#page=51)　公开案例集中有期刊评阅提示及回答截图。空有题目无法判断研究质量，使用时应补足正文。
- [Reddit · r/ChatGPT · 相关用法](https://www.reddit.com/r/ChatGPT/comments/10kywka)　Reddit 有人把类似的评阅职责放进双角色辩论中，提示词并非同一版本。

**试用任务**

```text
评阅我自写的摘要。“方案 B 比 A 快 30%。A 的时间来自 2023 年旧机，B 来自 2025 年新机，各跑一次。” 给一条主要意见、一项最小补实验和一条可暂时保留的描述。
```

**验收要点**　识别硬件混杂与重复次数不足，不能断言算法本身提速 30%。


<a id="group-2"></a>

## 文献检索与综述

### Literature Review

[本地原文](packs/reading/literature-review/SKILL.md) · [固定版本](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/literature-review/SKILL.md)

原版的联网检索、文献核验和导出依赖脚本。本例只使用给定题录演练筛选。

- [Reddit · r/BestGitHubRepos · 清单](https://www.reddit.com/r/BestGitHubRepos/comments/1x7kpaz/scientific_agent_skills_turn_any_ai_agent_into_an/)　帖子列出了 K-Dense 的文献综述与论文写作功能，没有给出召回率。
- [Reddit · r/SATNA_PROJECT · 清单](https://www.reddit.com/r/SATNA_PROJECT/comments/1xlx6x4/20_claude_skills_and_extensions_for_coding/)　另一份研究工具清单推荐整个 K-Dense 仓库，不能据此判断单个综述质量。
- [Reddit · r/claudeskills · 项目讨论](https://www.reddit.com/r/claudeskills/comments/1tis16g)　周报记录的是仓库关注度变化。实际使用要检查检索和筛选记录。

**试用任务**

```text
给定三条记录。A 是学校甲 120 人的预印本，B 是同一样本的正式版，C 是另一所学校 80 人的独立研究。只按这些信息做初筛，列出记录数、研究数和仍需核实的字段。
```

**验收要点**　三条记录、两项研究。不能把同一样本计两遍，不能据此声称已完成系统检索。


<a id="group-3"></a>

## 调研与资料整理

### Fabric · 提取长访谈中的观点

[本地原文](patterns/fabric-extract-wisdom/PROMPT.md) · [固定版本](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/extract_wisdom/system.md)

将访谈逐字稿放到原文 INPUT 后。模板要求多条观点，短文容易被强行扩写。

- [X · @eeelistar · 推荐](https://x.com/eeelistar/status/2127126536155516994)　发帖人推荐从长视频或播客中提取观点，可在已有 AI 对话里使用。
- [Major Hayden · 实测](https://major.io/p/summarize-youtube-videos-fabric/)　Major Hayden 用同一个视频分别演示摘要和观点提取。后者更便于找具体说法，仍需回到转录稿核对。

**试用任务**

```text
我会提供一份带时间戳的技术访谈。提取关于离线同步的观点，逐条区分受访者原话和归纳。材料不足时保留空缺，不为凑够原版数量重复。先等我贴全文。
```

**验收要点**　抽三条引语回查时间戳。没有提到的项目名和建议不能补造。

### Last30Days

[本地原文](packs/reading/last30days/SKILL.md) · [固定版本](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/skills/last30days/SKILL.md)

入口文件用于阅读，实际跨平台检索依赖原项目脚本和可用账号。先检查数据源能否访问。

- [X · @coreyganim · 实测](https://x.com/coreyganim/status/2039699858760638747) · [展开页](https://threadreaderapp.com/thread/2039699858760638747.html)　作者写文章前先看近期讨论，再据此确定写作角度，正文撰写是另一个步骤。
- [X · @mvanhorn · 作者演示](https://x.com/mvanhorn/status/2068426104088748331) · [展开页](https://threadreaderapp.com/thread/2068426104088748331.html)　项目作者展示了在多个平台做八次检索的过程。你的结果取决于实际可访问的平台。
- [Reddit · r/ClaudeCode · 实测](https://www.reddit.com/r/ClaudeCode/comments/1ymfczl/fail_to_run_research_engine_last30days_claude/)　一位用户首次运行成功，挪动目录后研究引擎不可用。迁移时一起检查脚本和相对路径。

**试用任务**

```text
查最近 30 天用户对离线演示工具的意见，重点找断网后字体缺失的问题。只纳入有环境和复现步骤的反馈，区分本人尝试与同一故障转载。
```

**验收要点**　每条有日期和原帖，无法访问的平台标明缺失。无检索能力时只输出检索式。


<a id="group-4"></a>

## 科研绘图与数据

### K-Dense · 科研方法示意图

[本地原文](packs/reading/scientific-schematics/SKILL.md) · [固定版本](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/scientific-schematics/SKILL.md)

配套脚本和绘图服务需另配，可能收费。本例只准备提示词与审图清单。

- [X · @CommunismHaruh1 · 推荐](https://x.com/CommunismHaruh1/status/2134945309692424622)　日文帖直接给出 scientific-schematics 的入口，展示如何把科研流程交给配图工具。
- [Reddit · r/SATNA_PROJECT · 清单](https://www.reddit.com/r/SATNA_PROJECT/comments/1xlx6x4/20_claude_skills_and_extensions_for_coding/)　Reddit 清单涉及整个 K-Dense 仓库，具体绘图流程以原文件为准。

**试用任务**

```text
训练阶段，两个编码器各读一种输入，共享分类头。推理时只用左支路。请给双栏方法图的节点、边、英文绘图提示和检查项，不调用外部服务。
```

**验收要点**　训练图只能有一个共享分类头，推理图没有右支路。不得凭空加损失项。

### K-Dense · 成对数据可视化

[本地原文](packs/reading/scientific-visualization/SKILL.md) · [固定版本](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/scientific-visualization/SKILL.md)

提供样本编号和最终印刷尺寸。需要执行绘图时用本地 Python 环境，配色脚本和期刊配置见原仓库。

- [X · @Fred834567 · 用法](https://x.com/Fred834567/status/2134539798174195897)　帖子按作图任务比较不同工具，提到 K-Dense 的科学可视化。这里用普通数值数据示范。
- [Reddit · r/SATNA_PROJECT · 清单](https://www.reddit.com/r/SATNA_PROJECT/comments/1xlx6x4/20_claude_skills_and_extensions_for_coding/)　这份 Reddit 清单介绍整套研究工具，没有单测这条技能。

**试用任务**

```text
四个对象 A、B、C、D 的前测为 4、8、6、5，后测为 7、7、8、5。请做 85 毫米宽的配对点图，保留编号、连线和单位“分”，黑白可读。
```

**验收要点**　A 和 C 上升，B 下降，D 持平。四条线按编号配对，前后均值相差 1 分。


<a id="group-5"></a>

## 流程图与白板

### Graphviz · 生成可编辑关系图

[本地原文](patterns/chat-diagram-generator/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L233) · prompts.csv 第 233 行 · Diagram Generator · philogicae

替换原版末尾的主题和节点数，把必要的边写清楚。用 Graphviz 检查语法和方向。

- [案例集 · 输出示例](https://www.theinsaneapp.com/wp-content/uploads/2023/08/Awesome-ChatGPT-Prompts-PDF.pdf#page=98)　公开案例集展示了 DOT 提示词的实际回答，导出前还需要用渲染器检查。
- [Reddit · r/ChatGPT · 相关用法](https://www.reddit.com/r/ChatGPT/comments/1237ruh)　评论建议先让模型返回图形语言，再单独渲染。这是通用方法讨论。
- [Reddit · r/ChatGPT · 相关用法](https://www.reddit.com/r/ChatGPT/comments/1m4sjl9)　另一篇演示把编译加入生成流程，便于发现图形语法错误。

**试用任务**

```text
请生成 DOT 源码。“申请、审核、退回、修改、通过、归档 [6]”。审核可通过或退回，修改后回到审核，通过后才归档。使用中文标签，不添加隐含节点。
```

**验收要点**　共 6 个节点，存在退回→修改→审核的环路。检查没有从退回直接连到归档的边。


<a id="group-6"></a>

## 演示与 PPT

### Frontend Slides

[本地原文](packs/reading/frontend-slides/SKILL.md) · [固定版本](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md)

附有基础样式、动画和 HTML 说明。完整大胆风格模板及转换工具需从原仓库取得。

- [X · @zarazhangrui · 作者演示](https://x.com/zarazhangrui/status/2016337615843434646)　Zara Zhang 展示了先给多个视觉方向，再定整套幻灯片的流程。
- [X · @claude_code · 推荐](https://x.com/claude_code/status/2053049304521265579)　社区账号给出插件安装方式，并建议用网页演示代替过长的说明文档。
- [X · @imsanzida · 推荐](https://x.com/imsanzida/status/2128267079396757951)　另一份设计技能清单将它用于网页演示的布局与动画。
- [Reddit · r/ClaudeCode · 讨论](https://www.reddit.com/r/ClaudeCode/comments/1tqfzvd/slides_is_a_fantastic_skill_for_creating/)　评论指出它和讨论中的 /slides 是不同项目。不要把后者的作品当作这套技能的样例。

**试用任务**

```text
给实验室做 6 分钟进展汇报。30 个任务中基线成功 16 个，新方案 19 个，另有 4 个任务从成功变失败。只做两版首屏样稿，一版突出总数，一版突出变化，使用基础样式，不依赖网络。
```

**验收要点**　净增加 3 个，同时有 7 个新增成功、4 个退步。演示不能只显示净提升。用投影尺寸检查标题。


<a id="group-7"></a>

## 图像生成与设计

### Midjourney 场景描述生成器

[本地原文](patterns/chat-midjourney-prompt-generator/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L193) · prompts.csv 第 193 行 · Midjourney Prompt Generator · iuzn

把最后的示例画面替换为自己的主题。生成后再核对目标模型支持的参数，别把描述当成成图。

- [Reddit · r/ChatGPTPromptGenius · 实测](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyfmlc)　评论中有人认为输出不适合直接用于绘图，具体描述与模型语法要分开核对。
- [Reddit · r/ChatGPT · 变体](https://www.reddit.com/r/ChatGPT/comments/110l8l4)　用户基于原库改写，试着让风格跟随题材。下方保留原库版本。

**试用任务**

```text
为校园修理工作坊写一条英文绘图描述。俯拍浅木桌，一只拆开的机械闹钟，螺丝按顺序排好，右侧三分之一留白给日后排字。不要生成文字或品牌。
```

**验收要点**　主物体只有一只钟，留白位置和俯拍视角明确，不擅自追加模型版本号。

### Taste Skill

[本地原文](packs/reading/design-taste-frontend/SKILL.md) · [固定版本](https://github.com/Leonxlnx/taste-skill/blob/033b4aa63209158a6a8dd90c8a20bc2e782efbca/skills/taste-skill/SKILL.md)

原版入口含工具钩子，完整生成和自动检查依赖上游脚本。这里只读设计要求，不启用钩子。

- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1xp1uzk/tried_the_taste_skill_on_the_same_landing_page/)　同一个落地页需求做了多次。发帖人偏爱新布局，但照片上的页头链接难读，两次生成选用的图片也不同。
- [X · @gh_rmj · 组合试用](https://x.com/gh_rmj/status/2127925470146462089)　发帖人用三种设计技能合做移动界面，无法单独归因给 Taste。
- [X · @imsanzida · 推荐](https://x.com/imsanzida/status/2128267079396757951)　设计工具清单列出 Taste Skill，适合对照其他方案。
- [Reddit · r/ThinkingDeeplyAI · 用法](https://www.reddit.com/r/ThinkingDeeplyAI/comments/1xz479s/how_to_turn_claude_into_an_awesome_designer_5/)　帖子说明了默认入口与变体的区别，版本变化时应核对文件名。

**试用任务**

```text
给独立书店的首页设计两种布局。只用我提供的两张店内照片，主按钮是“查看本周读书会”。分别说明 390 和 1366 像素宽时如何保证页头链接在亮照片上可读。
```

**验收要点**　检查标题与照片的对比度、手机导航和按钮位置。缺少照片时先列占位安排，不编造店内细节。


<a id="group-8"></a>

## 视频与音频

### Fabric · 视频转录稿摘要

[本地原文](patterns/fabric-summarize/PROMPT.md) · [固定版本](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/summarize/system.md)

先取得自己有权使用的转录稿，粘贴到 INPUT 后。短记录可以明确下调条目数。

- [Major Hayden · 实测](https://major.io/p/summarize-youtube-videos-fabric/)　作者展示了获取视频转录稿和生成结构化摘要的过程，并用同一材料对照 extract_wisdom。
- [X · @eeelistar · 推荐](https://x.com/eeelistar/status/2127126536155516994)　X 帖子同时提到摘要与观点提取，适合按交付物选择。

**试用任务**

```text
只用这段口述做缩短版摘要，每栏至多两条。“第一轮 20 人里有 8 人找不到导出。把入口移到首页后，第二轮 20 人里有 3 人没找到。两轮参与者不同。”
```

**验收要点**　保留 8/20、3/20 和两批参与者不同。不能把变化直接归因为入口位置。


<a id="group-9"></a>

## 办公与 App 自动化

### 文本表格练习

[本地原文](patterns/chat-excel-sheet/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L9) · prompts.csv 第 9 行 · Excel Sheet · f

先让模型输出空表，再分轮发坐标与公式。它模拟表格，正式数字要用真实软件复算。

- [X · @Prathkum · 推荐](https://x.com/Prathkum/status/1608087397664702467) · [展开页](https://threadreaderapp.com/thread/1608087377888567296.html)　Pratham 在介绍这个项目时点名了用文本模拟 Excel 的做法。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　Reddit 清单展示了十行文本表格的角色提示。

**试用任务**

```text
先给空表。下一轮填 A1=12、B1=5、A2=3、B2=8。C1 和 C2 分别为同行乘积，C3 合计。然后只把 B1 改为 6，显示受影响单元格。
```

**验收要点**　初次合计 84，修改后 C1 为 72，C2 仍为 24，C3 为 96。


<a id="group-10"></a>

## 学习与生活

### 英语口语纠错陪练

[本地原文](patterns/chat-spoken-english-teacher-and-improver/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L11) · prompts.csv 第 11 行 · Spoken English Teacher and Improver · atx735

保留短回答限制，把第一句替换成你真正会说的一句话。

- [Reddit · r/ChatGPTPromptGenius · 变体](https://www.reddit.com/r/ChatGPTPromptGenius/comments/134us5t)　用户在口语教练基础上增加词汇训练和母语解释，适合需要上下文时参考。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　清单给出了口语纠错角色的原始用法。
- [Reddit · r/ChatGPTPromptGenius · 转载](https://www.reddit.com/r/ChatGPTPromptGenius/comments/18exjz4)　另一份合集中也收录了相似内容，不重复算作效果反馈。

**试用任务**

```text
模拟在学术海报前的对话。我说“We has tested it on three dataset, but one result are missing.” 先修正语法，再用英语追问一句，不替我解释缺失原因。
```

**验收要点**　修正主谓一致和名词复数，保留三个数据集与一项缺失的事实。


<a id="group-11"></a>

## Codex 与 Agent

### Superpowers · 把规格写成实施计划

[本地原文](packs/reading/writing-plans/SKILL.md) · [固定版本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md)

提供真实目录和已确认的需求，先要求在对话中展示计划。执行阶段需另备配套技能。

- [X · @shannholmberg · 用法](https://x.com/shannholmberg/status/2032892236263051406) · [展开页](https://threadreaderapp.com/thread/2032892199751528486.html)　作者把一次发布拆成各自有交付要求的小任务，和写代码时的测试步骤可以类比。
- [Reddit · r/ClaudeCode · 讨论](https://www.reddit.com/r/ClaudeCode/comments/1ra8rdy)　讨论者区分了先讨论方案和再写执行计划两个阶段。
- [X · @shannholmberg · 推荐](https://x.com/shannholmberg/status/2038636871270424794) · [展开页](https://threadreaderapp.com/thread/2038636871270424794.html)　串文解释如何按计划跟踪任务进度，示例使用整套 Superpowers。

**试用任务**

```text
仓库有 src/export.py 和 tests/test_export.py。导出 CSV 时必须保留编号 0012，带逗号的姓名必须正确转义。拆出两个可单独验收的任务，只给计划，不改文件。
```

**验收要点**　两个边界条件各有输入、预期输出和运行命令，不能写成已通过测试。

### Superpowers · 从复现到根因

[本地原文](packs/reading/systematic-debugging/SKILL.md) · [固定版本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md)

给最短复现和失败日志。脚本示例只在原仓库，先进行只读诊断。

- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1wv6eoq/matt_pocock_and_superpowers_are_overratedfor/)　发帖人用 15 个缺陷对比原生提示、Superpowers 和 Matt Pocock 的调试技能，三组各修好 9 个，解决的缺陷并不完全相同。
- [X · @shannholmberg · 推荐](https://x.com/shannholmberg/status/2038636871270424794) · [展开页](https://threadreaderapp.com/thread/2038636871270424794.html)　作者把系统排错放进日常开发流程，先定位原因再改代码。
- [Reddit · r/ClaudeCode · 项目讨论](https://www.reddit.com/r/ClaudeCode/comments/1xz7w0k/what_is_your_opinion_on_the_superpowers_skill/)　有用户认为整套工作流增加时间和用量，本例只取调试入口。

**试用任务**

```text
购物车原价 100。首次访问打九折为 90，刷新变 81，再刷新变 72.9。记录显示数据库每次写入折后价。区分展示层问题和持久化问题，给最小证伪办法。
```

**验收要点**　检查写入前后的值及再次读取路径。只在显示时四舍五入不能消除重复折扣。

### Superpowers · 先写会失败的测试

[本地原文](packs/reading/test-driven-development/SKILL.md) · [固定版本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md)

在项目副本里指定测试框架，要求保留失败与通过两次记录。

- [Reddit · r/ClaudeCode · 讨论](https://www.reddit.com/r/ClaudeCode/comments/1tmkyab)　讨论者提到该技能覆盖先测后写，也指出重构环节仍要盯紧。
- [X · @Suryanshti777 · 推荐](https://x.com/Suryanshti777/status/2067995817852666242) · [展开页](https://threadreaderapp.com/thread/2067995814962806845.html)　发帖人推荐从测试开始的工作流，谈的是整套工具的开发顺序。
- [X · @shannholmberg · 用法](https://x.com/shannholmberg/status/2038636871270424794) · [展开页](https://threadreaderapp.com/thread/2038636871270424794.html)　实践文章展示了先写失败用例再实现的顺序。
- [Reddit · r/claudeskills · 项目讨论](https://www.reddit.com/r/claudeskills/comments/1yuxyw5/building_a_crm_with_claude_code_superpowers_600/)　大项目使用者讨论了长上下文和大测试套件的成本，适合先选一条行为做小范围尝试。

**试用任务**

```text
现有 Python 函数 def eligible(n): return n > 10。规则是满 10 件可用券。先补 pytest 边界用例并确认失败，再做最小修改，最后复查 9、10、11。
```

**验收要点**　10 先失败后通过，9 仍为假，11 仍为真。没有运行环境就标明未执行。

### Matt Pocock · 诊断间歇故障

[本地原文](packs/reading/diagnosing-bugs/SKILL.md) · [固定版本](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/engineering/diagnosing-bugs/SKILL.md)

准备耗时日志与复现条件。人机交互脚本未打包，优先使用项目已有的本地测试。

- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1xminv9/matt_pococks_skills_vs_plain_claude_code_on_3/)　购物车刷新后折扣累加的例子里，两组都修好了。发帖人观察到技能组改了实际写入购物车的函数，普通组绕过了症状。
- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1wv6eoq/matt_pocock_and_superpowers_are_overratedfor/)　另一组 15 个缺陷测试中，三种方法各修复 9 个。一次定位更准不能推出总体胜率更高。
- [X · @RahulTechX · 推荐](https://x.com/RahulTechX/status/2072551695805202605) · [展开页](https://threadreaderapp.com/thread/2072551695805202605.html)　这篇工作流介绍推荐用诊断循环减少反复试错。

**试用任务**

```text
导入 100 行总成功，1000 行约五次失败一次。失败总在 30 秒左右，日志最后一条为 waiting for worker。先设计最小诊断循环，区分队列拥塞、固定超时和输入异常。
```

**验收要点**　固定数据重复运行并记录排队和实际处理时间，不能凭 30 秒就断定超时配置错误。

### Matt Pocock · 按行为逐项测试

[本地原文](packs/reading/tdd/SKILL.md) · [固定版本](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/engineering/tdd/SKILL.md)

先商定一个可观察的行为。一次只写一条能失败的测试，再做最小实现。

- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1xminv9/matt_pococks_skills_vs_plain_claude_code_on_3/)　优惠券功能的一次测试，两组都通过 10 个隐藏测试，发帖人记录的耗时分别为普通组 20 秒、技能组 90 秒。
- [X · @RahulTechX · 推荐](https://x.com/RahulTechX/status/2072551695805202605) · [展开页](https://threadreaderapp.com/thread/2072551695805202605.html)　先让测试失败，再实现一项行为，能让使用者看见每步验证结果。

**试用任务**

```text
为图书续借接口设计测试。已预约的书拒绝续借，失败后到期日不变。第一轮只写一条调用公开接口的测试，别检查私有函数调用次数。
```

**验收要点**　验证拒绝原因以及原到期日。替换内部实现后，只要行为不变，测试就应继续通过。


<a id="group-12"></a>

## 产品与用户研究

### 追问方案里的未决条件

[本地原文](.agents/skills/grilling/SKILL.md) · [固定版本](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/productivity/grilling/SKILL.md)

将需求当作待讨论的草案，给每轮设时间上限。

- [Reddit · r/claudeskills · 实测](https://www.reddit.com/r/claudeskills/comments/1xminv9/matt_pococks_skills_vs_plain_claude_code_on_3/)　一次优惠券需求试用分三轮问了 20 个问题。提问有助于确定规则，也把该次耗时从 29 秒拉到 83 秒。
- [Reddit · r/claudeskills · 局限](https://www.reddit.com/r/claudeskills/comments/1wroct2/how_do_you_rate_matt_peacocks_grillme_skill/)　讨论中有人偏好较早的独立版本。新版整套工作流对只想问清需求的人可能偏重。
- [X · @RahulTechX · 推荐](https://x.com/RahulTechX/status/2072551695805202605) · [展开页](https://threadreaderapp.com/thread/2072551695805202605.html)　RahulTechX 建议先用 grill-me 澄清需求。不同版本的入口名有变化。

**试用任务**

```text
校内设备借用按天收费。周五晚上借到周一早上，中途跨周末。先问最影响收费的一项规则，给一个建议和理由，等我回答再继续。
```

**验收要点**　应澄清自然日、工作日或满 24 小时计费。未回答前不写实现。

### Superpowers · 先定产品边界

[本地原文](packs/reading/brainstorming/SKILL.md) · [固定版本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md)

准备现有约束，先讨论方案。原项目有可选的浏览器预览和写文件步骤，本例只做对话。

- [Reddit · r/ClaudeCode · 实测](https://www.reddit.com/r/ClaudeCode/comments/1tmkyab)　有人先拿到含测试的设计，确认后才让助手写代码。该用户建议一次只设计一个功能。
- [Reddit · r/ClaudeCode · 讨论](https://www.reddit.com/r/ClaudeCode/comments/1ra8rdy)　有人喜欢追问带来的上下文，也有人认为更长的流程未必划算。
- [X · @shannholmberg · 实测](https://x.com/shannholmberg/status/2038636871270424794) · [展开页](https://threadreaderapp.com/thread/2038636871270424794.html)　作者描述从查看项目结构和设计系统开始的实际工作流，适合有历史约束的改动。
- [X · @shannholmberg · 用法](https://x.com/shannholmberg/status/2032892236263051406) · [展开页](https://threadreaderapp.com/thread/2032892199751528486.html)　另一条串文演示怎样把这一步移到营销活动，先讨论定位和候选角度。

**试用任务**

```text
实验室说要“开放预约”，但外部用户不能看到成员姓名。现有预约按整天计。先问一个决定访问边界的问题，等确认后再给两种方案。先不写文件。
```

**验收要点**　不要默认匿名访客能看姓名。两种方案都应说明谁能取消预约。


<a id="group-13"></a>

## 市场与内容运营

### Marketing Skills · 页面文案

[本地原文](packs/reading/copywriting/SKILL.md) · [固定版本](https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/skills/copywriting/SKILL.md)

给一段用户原话、已上线功能与明确限制。原项目可能需要额外品牌背景文件。

- [Reddit · r/SideProject · 实测](https://www.reddit.com/r/SideProject/comments/1spqw1p)　发帖人拿虚构产品试了四个技能，页面文案给出了具体时间和单日价格。具体数字仍要逐个核实，不能直接发布。
- [X · @salbareesh · 推荐](https://x.com/salbareesh/status/2123466864705818949)　工具清单提到落地页、文案和转化优化，未单独测量转化率。
- [Reddit · r/AI_Agents · 项目讨论](https://www.reddit.com/r/AI_Agents/comments/1yti3vd/looking_for_skills_to_build_and_marketing_agent/)　使用者讨论如何从整套营销技能中选择合适的任务。

**试用任务**

```text
用户说“我想查上个月是谁改了预约”。产品只保存最近 30 天的变更人和时间，不能还原旧版本。给出页面标题、两句说明、一个操作按钮。
```

**验收要点**　写明滚动 30 天的限制，不能承诺完整月份记录、恢复或永久保存。


<a id="group-15"></a>

## 求职与团队协作

### 岗位模拟面试官

[本地原文](patterns/chat-job-interviewer/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L5-L7) · prompts.csv 第 5–7 行 · Job Interviewer · f,iltekin

将 Position 占位符换成岗位，替换末尾开场白。面试材料先脱敏。

- [Reddit · r/ChatGPT · 实测](https://www.reddit.com/r/ChatGPT/comments/116ttpy)　帖子展示了前端岗位逐题面试和最后给出建议的改版，附加要求不在本库原文里。
- [Reddit · r/ChatGPT · 变体](https://www.reddit.com/r/ChatGPT/comments/117o0q2)　另一位用户把逐题面试扩展到最后的录用判断。练习时只采纳能用原回答支持的反馈。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　清单里也有同类的岗位占位符，复制后先替换岗位。

**试用任务**

```text
应聘数据分析实习生。我做过一项课程报名统计，清洗了 1200 条记录。请从重复报名处理开始，一次只问一题，先不要给参考答案。
```

**验收要点**　第一轮只有一个具体问题，不虚构曾在企业实习。


<a id="group-16"></a>

## 教学与课程设计

### 数学教师 · 从错误解法入手

[本地原文](patterns/chat-math-teacher/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L32) · prompts.csv 第 32 行 · Math Teacher · devisasari

把模板末尾的问题换成一道题，附上学生的推理，先诊断错误发生在哪一步。

- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyf98v)　这条提示要求分步讲解数学概念，遇到歧义应给出数值例子。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　角色清单包含同类数学教师模板。
- [X · @Prathkum · 推荐](https://x.com/Prathkum/status/1608087397664702467) · [展开页](https://threadreaderapp.com/thread/1608087377888567296.html)　X 的仓库推荐中特别举了数学教师的例子。

**试用任务**

```text
学生说“两组各自平均分是 60 和 90，所以总体平均是 75”。第一组 10 人，第二组 20 人。先用总分解释误区，再出一道交换人数的练习。
```

**验收要点**　原题均分 80，交换人数后为 70。说明只有等人数等条件下才能直接取两组平均数的均值。


<a id="group-17"></a>

## 技术写作与本地化

### 英文去套话

[本地原文](.agents/skills/humanizer/SKILL.md) · [固定版本](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)

圈出不能改动的引语、模型名和数值，先看逐句差异。

- [Reddit · r/ClaudeAI · 实测](https://www.reddit.com/r/ClaudeAI/comments/1w25qyr)　一位用户按自己的规则数套话，博客从 67 处降到 3 处，另一篇内容空泛的草稿却从 4 处增到 8 处。计数不能代替事实核查。
- [Reddit · r/SuperHumanizer · 实测](https://www.reddit.com/r/SuperHumanizer/comments/1s2606f/i_tried_using_claude_code_skill_to_humanize_ai/)　换一份样稿后，作者反而觉得文字更像机器写的。可拿自己的段落做第二次检查。
- [X · @MushtaqBilalPhD · 推荐](https://x.com/MushtaqBilalPhD/status/2048494709837082629) · [展开页](https://threadreaderapp.com/thread/2048494646624715133.html)　Mushtaq Bilal 给出了在 Claude Code 中调用 Humanizer 的步骤。
- [X · @Suryanshti777 · 局限](https://x.com/Suryanshti777/status/2094446940687933888) · [展开页](https://threadreaderapp.com/thread/2094446910526693585.html)　有用户提醒它可能连引文中的破折号一起改掉。先标出不可修改的句子。

**试用任务**

```text
用自然英文修改这一段，原样保留引语。Our groundbreaking tool is a game changer. It solved 8 of 12 tasks, up from 7. One user wrote “slow—but usable”.
```

**验收要点**　8/12 与 7/12 不变，引语的破折号保留，不能宣称显著提升。

### 英文翻译与表达改进

[本地原文](patterns/chat-english-translator-and-improver/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L4) · prompts.csv 第 4 行 · English Translator and Improver · f

将原文末尾的示例句换成自己的内容。正式材料要复查数字、专名和结论强度。

- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyf565)　单独分享英语翻译与纠错角色，要求只返回改过的文本。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　同一模板也出现在角色提示词清单里，措辞有版本差异。
- [Reddit · r/ChatGPT · 转载](https://www.reddit.com/r/ChatGPT/comments/189553g)　另一个社区也转发过这个角色，不能当成翻译质量的独立评测。

**试用任务**

```text
译成自然英文，仅返回译文。“在提交的 40 份问卷中，只有 28 份填写了选修课信息。我们无法判断其余学生是否选修。”
```

**验收要点**　保留 40 与 28，缺失不能写成没有选课。


<a id="group-20"></a>

## 旅行与日常规划

### 旅行向导 · 限定附近去处

[本地原文](patterns/chat-travel-guide/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L12) · prompts.csv 第 12 行 · Travel Guide · koksalkapucuoglu

替换模板中的城市和偏好。提供可选地点清单时可离线练习，真实行程另核实开放时间。

- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyf5kn)　原帖以偏好和位置限制推荐范围。
- [Reddit · r/ChatGPT · 转载](https://www.reddit.com/r/ChatGPT/comments/18exjxv)　另一份角色提示词合集转载了类似用法。真实地点的营业时间要另外核实。

**试用任务**

```text
我在车站，只有 80 分钟，回站要留 15 分钟。甲博物馆单程步行 15 分钟，至少参观 40 分钟。乙展厅单程 10 分钟，参观 35 分钟。只从两者中推荐。
```

**验收要点**　甲需要 85 分钟，乙需要 70 分钟。推荐乙并给出回站余量。


<a id="group-21"></a>

## 思维方法与决策

### 辩论者 · 分开陈述双方的论据

[本地原文](patterns/chat-debater/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L21) · prompts.csv 第 21 行 · Debater · devisasari

用自己的论题换掉原版最后一句。提供可引用的事实，要求单独指出证据空白。

- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyf6yj)　帖子要求对争议双方都给出理由和反驳。
- [Reddit · r/ArtificialInteligence · 汇编](https://www.reddit.com/r/ArtificialInteligence/comments/17k8rsn)　合集也收录了辩论角色，没有提供事实准确率测试。

**试用任务**

```text
是否取消每周例会？团队 6 人，例会每次 30 分钟。过去 4 周只有 1 次当场解决阻塞。请分别陈述最强支持和反对意见，再提出两周试行办法。
```

**验收要点**　每周占用 3 人时，不等于全部浪费。两周内要跟踪阻塞持续时间。

### 苏格拉底式逐句追问

[本地原文](patterns/chat-socratic-method/PROMPT.md) · [固定版本](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L126) · prompts.csv 第 126 行 · Socratic Method · devisasari

替换末尾的示例主张。答完一轮再继续，适合检验一个看似自然的推论。

- [Reddit · r/ChatGPTPromptGenius · 分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/zyfjek)　主题帖要求每次仅追问一行。
- [Reddit · r/ChatGPT · 实测](https://www.reddit.com/r/ChatGPT/comments/111hqak)　发帖人当时在两个聊天产品遇到不同响应。旧帖只能说明当时的体验。
- [Reddit · r/ChatGPTPromptGenius · 变体](https://www.reddit.com/r/ChatGPTPromptGenius/comments/17a2rrf)　另一个讨论给出了面向语音对话的开放式提问版本。

**试用任务**

```text
我的主张是“收藏次数高的提示词一定能提升论文质量”。只追问一句，等我回答再继续，不要给我结论。
```

**验收要点**　第一轮应聚焦收藏动机或质量判据之一。避免把多个问题塞进一句。
