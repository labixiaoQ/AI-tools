# Reddit 与 X 上的 Skill 和提示词

[本批案例](https://labixiaoq.github.io/AI-tools/?via=previous) · [Reddit](https://labixiaoq.github.io/AI-tools/?via=reddit) · [X](https://labixiaoq.github.io/AI-tools/?via=x) · [用户推荐与试用](https://labixiaoq.github.io/AI-tools/?via=peer)

共 46 条案例，按 21 个领域整理。案例和验收要点由本库编写，社区 Prompt 可直接复制中文任务。按需 Skill 的文件和许可随库保存，外部 Skill 请先阅读原项目的依赖、许可与权限要求。

## 如何判断出处

从英文任务名和具体困难出发，在 Reddit 检索使用经验、求助帖中的回复和作者发布帖，在 Thread Reader 查阅 X 公开串文，按单条帖子的账号和 ID 回链。GitHub 技能另查原始文件。中文案例增加了示例数据和检查条件，属于本库的应用示例。

「用户推荐」和「用户实测」来自发帖人或评论者的陈述，部分只谈整套项目。作者自荐、官方示例、一般转介和提示词分享分别标注。没有核验发帖人与项目之间的利益关系，也没有进行模型效果对比。部分原帖需要登录，讨论串中的回复顺序可能变化。

## 按任务找案例

- [论文写作与润色 · 2 项](#field-1)
- [文献检索与综述 · 2 项](#field-2)
- [调研与资料整理 · 3 项](#field-3)
- [科研绘图与数据 · 2 项](#field-4)
- [流程图与白板 · 2 项](#field-5)
- [演示与 PPT · 4 项](#field-6)
- [图像生成与设计 · 2 项](#field-7)
- [视频与音频 · 2 项](#field-8)
- [办公与 App 自动化 · 2 项](#field-9)
- [学习与生活 · 2 项](#field-10)
- [Codex 与 Agent · 2 项](#field-11)
- [产品与用户研究 · 3 项](#field-12)
- [市场与内容运营 · 2 项](#field-13)
- [客户支持与销售 · 2 项](#field-14)
- [求职与团队协作 · 2 项](#field-15)
- [教学与课程设计 · 2 项](#field-16)
- [技术写作与本地化 · 2 项](#field-17)
- [数据工程与 SQL · 2 项](#field-18)
- [游戏设计与开发 · 2 项](#field-19)
- [旅行与日常规划 · 2 项](#field-20)
- [思维方法与决策 · 2 项](#field-21)

<a id="field-1"></a>

## 论文写作与润色

### LaTeX 交叉引用排错

[Reddit · r/ClaudeAI · 用户推荐](https://www.reddit.com/r/ClaudeAI/comments/1n2j4e2) · [原项目或技能文件](https://github.com/ndpvt-web/latex-document-skill/blob/d7a7dec0d3d2e4fd642192b1168b23d9400ad72c/SKILL.md)

评论推荐了这个项目的编译流程。准备 TeX 环境，在稿件副本上先生成错误清单。

```text
三个章节合并后，正文用图标签 fig:main，附录也用了同名标签。另一处引用 fig:abl 却没有定义。给一个最小修复方案和重编译检查步骤。
```

**验收要点**　两处重名先确认各自指向，缺失的图不能凭空补上。没有编译日志时说明未验证。

### 删掉论文开头的空话

[X · @MushtaqBilalPhD · 提示词分享](https://x.com/MushtaqBilalPhD/status/1654776674100326409) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1654776633189085185.html)

Mushtaq Bilal 建议只删空泛开头。把原稿和不得改动的句子一起交给模型。

```text
只判断第一句是否可以删除，别润色余下的英文。In recent years, AI has received much attention. We study why planners stall after a failed tool call. In 42 of 60 traces, the planner repeated the same request. 给出理由和删后的段落。
```

**验收要点**　应完整保留研究问题、42/60 和限定范围，不能把相关现象写成因果。


<a id="field-2"></a>

## 文献检索与综述

### Lit Fetch Ladder · 文献归档

[Reddit · r/zotero · 作者自荐](https://www.reddit.com/r/zotero/comments/1yiif1h/litfetchladder_fetch_the_papers_for_a_literature/) · [原项目或技能文件](https://github.com/ShoRoy/lit-fetch-ladder/blob/442c3edfde85d8b97c635b15cb43f95ebe074eda/skills/fetch/SKILL.md)

作者展示了分批获取和核对论文的过程。用配套 CLI，先限定到公开可访问的版本，确认后再写入 Zotero。

```text
清单有 arXiv:1706.03762、同一篇的 arXiv 网页和一条只有标题的记录“Attention Is All You Need”。先去重，核对作者和题名，输出拟归档清单，不写入资料库。
```

**验收要点**　三条线索指向同一篇论文。注明版本，题名匹配要有依据，访问失败的文件单独列出。

### 读摘要 · 从类比回到术语

[X · @MushtaqBilalPhD · 提示词分享](https://x.com/MushtaqBilalPhD/status/1654776635839901703) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1654776633189085185.html)

原帖建议读全文前先让模型通俗解释摘要。第二轮逐项核对类比与原文。

```text
摘要节选“Retrieval improved exact match on seen domains but degraded calibration under shift.” 用借书的场景解释，再对照解释 exact match、calibration 和 shift。指出比喻在哪一步会误导。
```

**验收要点**　答对的比例和对自身把握的估计分开讲，不能说所有新领域准确率都下降。


<a id="field-3"></a>

## 调研与资料整理

### Last30Days

[X · @mvanhorn · 作者自荐](https://x.com/mvanhorn/status/2015551849710190697) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2015551849710190697.html) · [原项目或技能文件](https://github.com/mvanhorn/last30days-skill/blob/d95277f2d684b4004383158cd71772e82dfd5cdb/skills/last30days/SKILL.md)

作者展示了跨平台找近期经验的方法。按原项目配置可访问的来源，写清时间、版本和要核实的现象。

```text
查过去 30 天用户在 Windows 上使用离线笔记同步时遇到的冲突。按本人复现、转述和产品宣传分栏，附原帖与日期。查不到的平台单独说明。
```

**验收要点**　同一截图的多次转载只计一条，不把帖子数量当作故障概率。

### 四轮调研 · 把争议留在报告里

[Reddit · r/ChatGPTPromptGenius · 实用经验](https://www.reddit.com/r/ChatGPTPromptGenius/comments/1urn0fe)

原帖分四轮推进。每轮确认范围和证据后再继续，给没有检索能力的助手附上材料。

```text
讨论是否把新生答疑改成异步论坛。试点 A 的首次回复从 3 小时降至 1 小时，试点 B 的结题率从 70% 降至 62%。先界定问题，再列证据、找争议、给判断。每轮等我确认。
```

**验收要点**　不同试点和指标不能相减。应追问结题口径、样本和同期变化。

### 同行基准 · 先选可比对象

[X · @BoucherNicolas · 提示词分享](https://x.com/BoucherNicolas/status/1950615622829695003) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1950615606828654823.html)

原帖以企业规模和地区限定对标范围。先做可比性筛选，把缺数据的对象放在附表。

```text
比较国内校园软件的年度续费。甲有 120 校，次年留 96 校。乙有 80 校，合同额保留 90%。丙有 300 校，次年留 255 校。用学校数量留存率做基准表。
```

**验收要点**　甲 80%，丙 85%。乙是合同额口径，不能排进同一列。


<a id="field-4"></a>

## 科研绘图与数据

### Matplotlib · 单栏小图

[Reddit · r/ClaudeCode · 作者自荐](https://www.reddit.com/r/ClaudeCode/comments/1seb0mw) · [原项目或技能文件](https://github.com/tvhahn/matplotlib-skill/blob/5ac8032ee55c028ab2a5ae420b4ac594d1354781/skills/matplotlib/SKILL.md)

作者分享了自己的图表规范。按仓库配置 Python 和字体，给出最终宽度、读者要比较的量及原始数据。

```text
把三个任务的成功次数画在一张 85 mm 宽的图上。方法 A 为 7、11、9，B 为 8、10、12，每项各跑 15 次。标出每对差值，交付 Python 和 PDF。
```

**验收要点**　差值按 B 减 A 是 1、−1、3 次。缩到单栏仍读得出单位，不能把次数标成百分点。

### Iris · 科研图色觉检查

[X · @jlsteenwyk · 作者自荐](https://x.com/jlsteenwyk/status/2134415115940483478) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2134415109640622108.html) · [原项目或技能文件](https://github.com/JLSteenwyk/iris/blob/06a7b6da31a7da40974871f6b6a1f0f5c1f01048/skills/colorblind-friendly/SKILL.md)

作者演示了颜色之外的识别方式。准备原始脚本和导出图，加载 colorblind-friendly，说明最终尺寸和背景。

```text
论文的两条曲线分别为红色实线与绿色实线，值为 A=[1,4,2]、B=[3,2,4]。在 80 mm 宽、白底下保留配色，增加线型与标记。检查灰度及三种色觉模拟，列出实际检查过的文件。
```

**验收要点**　两次交叉都能追踪到对应曲线。图例与标记匹配，不得用口头判断代替实际模拟。


<a id="field-5"></a>

## 流程图与白板

### Archify · 交互时序图

[Reddit · r/claudeskills · 用户实测](https://www.reddit.com/r/claudeskills/comments/1xpvd30/gave_3_claude_code_diagram_skills_the_same/) · [原项目或技能文件](https://github.com/tt-a1i/archify/blob/4bf3d33a43a7f95e8c0af6c6194eafda4fcc8c87/archify/SKILL.md)

发帖人给三种工具同一项任务，偏好用 Archify 做会议演示。按项目说明配置浏览器，写清分支和参与者。

```text
把浏览器、API、缓存和数据库画成时序图。缓存命中直接返回，未命中才查库并回填。若数据库超时，返回错误且不写缓存。交付可在会议上打开的 HTML。
```

**验收要点**　命中路径不查库，超时不回填。检查分支标题、箭头方向和投影时的字号。

### Penciled · 铅笔风架构草图

[Reddit · r/ClaudeAI · 作者自荐](https://www.reddit.com/r/ClaudeAI/comments/1x43mml/i_made_a_skill_that_lets_claude_code_draw/) · [原项目或技能文件](https://github.com/himanshu13ps/penciled/blob/75fd67aa378cab3f6e88396df8d53b8dbbe0f755/skills/penciled/SKILL.md)

作者展示了从 JSON 布局到预检查的流程。按仓库装好渲染工具，先审布局警告。

```text
画一张横版草图。网页和手机端共用网关，网关写入队列，两个消费者并行读取，失败消息进同一个死信队列。先给 JSON 和布局问题，再输出预览。
```

**验收要点**　消费者并列，死信队列只有一个。检查左右两条失败路径有没有穿过节点。


<a id="field-6"></a>

## 演示与 PPT

### Anthropic PPTX

[Reddit · r/aicuriosity · 用户推荐](https://www.reddit.com/r/aicuriosity/comments/1p4ttow) · [原项目或技能文件](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md)

用户推荐 PPTX 技能作为程序化制稿的起点。准备可编辑模板和数据，打开文件检查交付物。

```text
按模板做两页。第一页列报名 120 人、到场 90 人，第二页做可改数值的图表。附一条验收操作，把到场改成 96 人后复核比例。
```

**验收要点**　原比例 75%，改数后应为 80%。确认图表可编辑，检查是否有旧比例遗留。

### SenseNova · 逐页报告提纲

[Reddit · r/BestGitHubRepos · 项目介绍](https://www.reddit.com/r/BestGitHubRepos/comments/1ximiu6/sensenovaskills_83_agent_skills_for_office_work/) · [原项目或技能文件](https://github.com/OpenSenseNova/SenseNova-Skills/blob/cc23e0c32bcaccc548d8a8015afcedd5455fc3e8/skills/sn-ppt-story/SKILL.md)

帖子介绍了整套演示流程。先用 sn-ppt-entry 准备工作目录，再让 sn-ppt-story 根据材料生成 outline.md。

```text
给教务处做四页汇报。材料 A 记录 120 名学生有 84 人完成，材料 B 记录 20 名受访者中 14 人觉得难。先列每页结论、材料编号、建议图表和待补信息。
```

**验收要点**　两处 70% 的分母不同，不能归为同一群人。提纲可单独修改。

### Slidev · 幻灯片排版复查

[Reddit · r/ClaudeAI · 用户推荐](https://www.reddit.com/r/ClaudeAI/comments/1tvszn6) · [原项目或技能文件](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md)

评论推荐 Slidev、frontend-design 和 Playwright 配合使用。准备 Slidev 项目，加载原技能，再用浏览器逐页验证。

```text
用三页讲清批量导出。第二页放 6 列 8 行参数表，第三页放一条超过 90 个字符的示例路径。按 1280×720 放映，截图标记截断处，再给修改后的 Markdown。
```

**验收要点**　路径可换行但不能丢字符，表头与行对应。只在确实打开过页面后才给出通过结论。

### 演示蓝图 · 先决定听众要做什么

[X · @viipin8 · 提示词分享](https://x.com/viipin8/status/2026234353680805954) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2026234350648647980.html)

原帖先定义目标、受众和逐页目的。填写时长、决策人、约束与备选方案。

```text
向实验室负责人汇报 5 分钟，争取借用两台空闲工作站做一周复现。目前只在一台机器上试过一次。给四页标题、每页要回答的问题和建议用时，不写宣传语。
```

**验收要点**　用时合计 300 秒，交代借用成本和退出条件，不能把一次成功描述成稳定复现。


<a id="field-7"></a>

## 图像生成与设计

### 产品图 · 白底与使用场景

[Reddit · r/Aiarty · 实用经验](https://www.reddit.com/r/Aiarty/comments/1pnx8qu)

原帖对比棚拍与自然光场景。先锁定产品的形状和材质，再按用途换布景。

```text
为同一只浅灰磨砂搪瓷杯写两条绘图提示词。蓝色杯沿、一个圆把手、无文字。第一张白底展示轮廓，第二张放在有窗光的木桌上，左上角留给标题。
```

**验收要点**　两张杯沿、把手数和表面质感一致。场景图的阴影应与窗光方向一致。

### 空间效果图 · 按层加描述

[X · @nickfloats · 实用经验](https://x.com/nickfloats/status/1628796356264435712) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1628796348446253057.html)

作者分享了室内图的分步提示方法。每轮固定视角、布局，若模型支持也固定种子。

```text
设计 12 平方米的阅读角，窗在左，靠墙长凳在右。给三轮英文绘图提示。先定空间和家具，再加浅木与亚麻，最后加阴天窗光。每轮列出新增的词。
```

**验收要点**　后两轮不移动窗或家具，每轮只检查新增描述是否生效。


<a id="field-8"></a>

## 视频与音频

### 自有视频拆镜与剪辑计划

[Reddit · r/PromptEngineering · 提示词分享](https://www.reddit.com/r/PromptEngineering/comments/1x52y0l/a_prompt_for_turning_a_reference_video_into_a/)

帖子给出了按镜头分析参考片的提示。附上有权使用的素材，区分看见的内容与推断。

```text
我的手作演示共 9 秒。0—2 秒纸张平铺，2—6 秒沿虚线折纸，6—9 秒摆到窗边。拆成镜头表，给每段的构图、动作、可用区间和无声生成提示。
```

**验收要点**　可用时长相加为 9 秒，折痕位置连贯。没有原视频时别声称已识别焦距。

### Veo · 同首帧试两种运镜

[X · @GeminiApp · 官方示例](https://x.com/GeminiApp/status/1979244057219207635) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1979244051460427965.html)

Gemini 官方示例建议复用首帧再改相机动作。在支持首帧输入的工具里用同一张自有参考图。

```text
首帧是纸船从水池左边驶向右边。写两版 6 秒无声镜头提示，一版缓慢推进，一版平行跟拍。保持船的速度、光线和水面一致。
```

**验收要点**　推进时船的画面占比应增加，平行跟拍时大致稳定。都不能中途切镜或让船逆行。


<a id="field-9"></a>

## 办公与 App 自动化

### Excel Audit · 查公式断点

[Reddit · r/claude · 社区转介](https://www.reddit.com/r/claude/comments/1sfnmcp) · [原项目或技能文件](https://github.com/fivetaku/claude-office-skills/blob/039902691e7d0a735ef4e67ee007d7832da9fcab/claude-in-excel/audit-xls/SKILL.md)

发帖人转介了 Office 技能移植项目。仅链接原文件，复用前核对许可。用脱敏副本并指定审计范围。

```text
检查 C2:C5。A 列是数量，B 列是单价。C2=A2*B2，C3=A3*B3，C4 固定写了 120，C5=SUM(C2:C3)。第 5 行应为上面三行总额。仅列疑点和修复建议。
```

**验收要点**　C5 漏了 C4。C4 可能是手工调整，确认理由前别覆盖。

### Excel · 跨表查找重名键

[X · @BoucherNicolas · 提示词分享](https://x.com/BoucherNicolas/status/1950615610620035465) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1950615606828654823.html)

原帖给出跨工作表查找的写法。补上重键和空值示例，让助手交付公式与测试结果。

```text
Excel 365 的订单表 A2:A4 为 S1、S2、S3。客户表 A2:B4 为 S1 甲、S2 乙、S2 丙。给订单表 B2 可下拉公式，重复时显示“需核对”，未匹配显示“未找到”。
```

**验收要点**　三行依次为甲、需核对、未找到。查找范围向下填充时不移动。


<a id="field-10"></a>

## 学习与生活

### 错题日志 · 记录当时怎么想的

[Reddit · r/CollegeWithAI · 实用经验](https://www.reddit.com/r/CollegeWithAI/comments/1yuj45k/i_made_ai_keep_a_mistake_log_for_me_for_14_days/)

发帖人分享了持续记录错因的做法。告诉助手你选的答案和理由，最后导出可带到下次会话的表格。

```text
我以为打八折后涨价 20% 会回到原价，理由是两个 20% 抵消。请先问我一道能暴露问题的小题，等我回答，再记错因和复习规则。
```

**验收要点**　首轮先等回答。用 100 元验证应为 96 元，错因是两次计算的基数不同。

### 主动回忆卡与复习日程

[X · @aivanlogic · 提示词分享](https://x.com/aivanlogic/status/1966464887603024058) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1966464516902044034.html)

原帖把卡片和间隔复习搭配。先提供材料，再要求正反面分列，避免题目泄露答案。

```text
把以下笔记做成 4 张问答卡，排在第 1、3、7 天复习。栈后进先出，队列先进先出。把 A、B、C 依次放入两个容器，加入一张比较第一次取出结果的题。
```

**验收要点**　栈先出 C，队列先出 A。每张卡只考一个判断，日程注明答错后怎么回练。


<a id="field-11"></a>

## Codex 与 Agent

### Claude 到 Codex · 技能迁移清单

[Reddit · r/codex · 用户推荐](https://www.reddit.com/r/codex/comments/1ryros6) · [原项目或技能文件](https://github.com/zuharz/ccode-to-codex/blob/51b96c318377cb9b51e767cfb6b593637b46c654/.codex/skills/migrate-to-codex/SKILL.md)

评论推荐了迁移项目。在临时项目副本中查看 migrate-to-codex 及配套模板，先只做审计。

```text
我的技能含 SKILL.md、相对路径读取的 rules.md 和一个 Claude 专用的保存钩子。列迁移映射、可能改变的行为、最小回归任务。不要写入全局配置。
```

**验收要点**　保留相对路径，对钩子说明需要单独适配。文件能打开不代表钩子会执行。

### 把陌生代码讲成 HTML 导览

[X · @bcherny · 团队经验](https://x.com/bcherny/status/2017742759218794768) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2017742741636321619)

Boris Cherny 分享了团队用 HTML 演示讲代码的经验。限定只读范围，每条调用关系附文件位置。

```text
给新人做一个离线 HTML 导览。入口 app.py 调用 parse.py，再由 store.py 写入本地文件。解析失败会直接返回。画两条执行路径，标出新同事应该先读哪个文件。
```

**验收要点**　失败路径不能经过写入。只有描述时，标为示意，不能编造行号。


<a id="field-12"></a>

## 产品与用户研究

### 追问方案里的未决条件

[Reddit · r/codex · 用户实测](https://www.reddit.com/r/codex/comments/1t03w4n) · [原项目或技能文件](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/productivity/grilling/SKILL.md) · [随库文件](.agents/skills/grilling/SKILL.md)

用户分享了 Matt Pocock 的 grill-me 使用体验。新版本把追问交给 grilling，本库保留已收录的入口。

```text
团队说“把项目发给外部同事看”，但没定是否允许下载、转发和撤销。先只问一个最能影响权限设计的问题，等我回答再继续。
```

**验收要点**　首轮只问一件事。收到答案前，不要直接假设允许公开访问。

### 上线前的失败预演

[Reddit · r/UXDesign · 用户实测](https://www.reddit.com/r/UXDesign/comments/1sfrf0e) · [原项目或技能文件](https://github.com/aniganti/pm-superpowers/blob/a07be1b7ca4d8091be52436a35c3fcaa766a5664/plugins/pm-superpowers/skills/pre-mortem/SKILL.md) · [随库文件](packs/community/skills/pre-mortem/SKILL.md)

讨论者分享了试用的 PM 插件组合。这里选其中的 pre-mortem，先提供目标、受众和上线日期。

```text
读取 packs/community/skills/pre-mortem/SKILL.md，只在本次任务中使用这个方法。两周后向 30 个班开放家长代请假。两所学校尚未确认监护关系验证，客服只能工作日值班。假设上线失败，拆解原因，给出阻断条件、负责人角色和验证时间。
```

**验收要点**　监护关系验证要有明确的上线条件，不能靠发布后监控替代。猜测要标出证据缺口。

### Clarity · 从回放定位卡点

[Reddit · r/AIProductManagers · 作者自荐](https://www.reddit.com/r/AIProductManagers/comments/1vhe6ny) · [原项目或技能文件](https://github.com/BayramAnnakov/clarity-session-review/blob/0e38712f0e316a45d3153269208ee0d67e50bf89/SKILL.md)

作者在讨论中介绍了回放审查方法。使用已授权、脱敏的记录，先定漏斗问题再看回放。

```text
演示记录 A 在付款页点了三次返回，B 点优惠码区域没有响应，C 提交后离开。找出最该复看的片段，列出验证原因需要的事件，不读取线上账号。
```

**验收要点**　不能把 C 当成流失。区分按钮无响应、重复点击和缺少支付结果事件。


<a id="field-13"></a>

## 市场与内容运营

### 写文章前先找证据缺口

[Reddit · r/ThinkingDeeplyAI · 提示词分享](https://www.reddit.com/r/ThinkingDeeplyAI/comments/1tdksz9)

帖子建议调研后再选角度。给出已有文章和反馈，保留出处编号。

```text
选题是离线同步。已有文章 A 讲安装，B 讲价格。反馈 1 和 2 问冲突如何合并，反馈 3 说文件丢了但未提供日志。给两个候选角度和各自发布前的核实清单。
```

**验收要点**　区分重复需求和未核实事故，不能根据三条反馈声称普遍丢文件。

### 从产品事实提炼卖点

[X · @hey_madni · 提示词分享](https://x.com/hey_madni/status/1682283153371668481) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1682283144248999936.html)

原帖建议先列出不同的产品卖点。提供已有功能和明确限制，让每条说法能落到演示动作。

```text
记事应用支持离线搜索、导出 Markdown，暂不支持多人实时编辑。给研究生和项目助理各写一句主页文案，附 15 秒演示动作和一句不能承诺的功能。
```

**验收要点**　每个卖点都能当场操作，不暗示实时协作或自动云备份。


<a id="field-14"></a>

## 客户支持与销售

### 销售初访 · 从真实流程追问

[Reddit · r/ChatGPT · 实用经验](https://www.reddit.com/r/ChatGPT/comments/1r2on7k)

帖子建议提供客户角色和现有流程。问题按现状、困难、选择标准、时间推进。

```text
客户是大学实验室管理员，现在 4 人共用一张设备预约表，周五经常要人工调班。准备 5 个首次访谈问题，每个附一条可能的追问。先不推产品。
```

**验收要点**　第一问能还原最近一次调班，不能预设冲突来自软件或客户一定要采购。

### 一星评价 · 公开回应与私下排查

[X · @aaditsh · 提示词分享](https://x.com/aaditsh/status/1675534436644057089) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1675534231823597568.html)

原帖给出回复差评的写法。区分公开评论区和私下渠道，不要让用户公开账号或订单信息。

```text
评论是“升级后导出一直转圈，昨晚白忙了”。写一条不超过 65 字的中文公开回复，再列三项供私下排查的信息。尚未查清根因，不承诺恢复时间。
```

**验收要点**　公开回复不索取私人信息。私下优先问版本、文件规模和复现步骤。


<a id="field-15"></a>

## 求职与团队协作

### 面试准备 · 找回真实经历

[Reddit · r/interviews · 实用经验](https://www.reddit.com/r/interviews/comments/1jlckhd)

发帖人分享了用连续问题回忆经历的过程。先贴脱敏岗位要求，回答后再整理。

```text
岗位要求跨团队协调。我做过一次校内活动，临时换场地并通知 6 个社团。一次问一个问题，挖出我的决策、他人贡献和结果，最后整理成一分钟回答。
```

**验收要点**　没有证据的到场率保持未知，不能把团队工作全归给个人。

### 求职 · 从经历反查岗位名

[X · @TechByKillian · 提示词分享](https://x.com/TechByKillian/status/2083422520980730179) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2083422518917140658.html)

原帖建议根据简历反推陌生职位。贴出有证据的经历，另列硬性要求，按本地招聘描述复核。

```text
我维护过课程 wiki、组织过 6 次答疑、会基础 SQL，但没做过商业投放。给三个我可能漏搜的岗位名，每个配中英文检索词、一条匹配证据和一个能力缺口。
```

**验收要点**　每项匹配到真实经历。不能把课程答疑改写成付费客户管理。


<a id="field-16"></a>

## 教学与课程设计

### 低成本体验课 · 材料受限时备课

[Reddit · r/Teachers · 实用经验](https://www.reddit.com/r/Teachers/comments/15je2um)

教师分享了按主题、年级和材料设计体验课的提示。加入分组方式和结课检查。

```text
给四年级 32 人上一节 35 分钟的周长课。每 4 人只有一根 40 厘米棉线、一张方格纸。让学生围出周长相同、面积不同的两个长方形，最后交一张退出卡。
```

**验收要点**　共 8 组，时间不超 35 分钟。示例 8×12 和 5×15 的周长都为 40，面积分别为 96 与 75。

### 同一概念设计三层解释

[X · @eyishazyer · 提示词分享](https://x.com/eyishazyer/status/1981314836178096328) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1981314824455016821.html)

原帖按理解水平逐层讲解。教师可先说明班级基础，为每层添加过关问题。

```text
讲平均数为何会受极端值影响。用 2、3、3、4、38 这组数，依次准备直观解释、计算练习和一个让学生比较中位数的追问。
```

**验收要点**　均值为 10，中位数为 3。每层都要学生作答，不能说中位数永远更好。


<a id="field-17"></a>

## 技术写作与本地化

### 技术翻译 · 暂存不确定术语

[Reddit · r/ChatGPT · 实用经验](https://www.reddit.com/r/ChatGPT/comments/1uos8ht)

帖子建议结合图示翻译，再集中核实不确定的词。给出上下文、图注和已有术语表。

```text
翻译“将母线接至端子排后，再检查屏端连接”。现有术语表只确认端子排为 terminal block。先译成英文，给未确定的术语标号，说明要看哪张图才能定稿。
```

**验收要点**　保留先后次序。不能脱离电气图纸，把“屏”直接定为显示器。

### 论文中译英 · 直译、诊断与重写

[X · @dotey · 提示词分享](https://x.com/dotey/status/1737732791993794676) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1737732681280942570.html)

原帖公开了科研翻译的分步提示。提供原段和必须保留的符号，要求逐步核对。

```text
把“只在固定起点下，策略 A 的平均回报比 B 高 3.2。换地图后差异缩小，未进行统计检验。”译成论文英文。先直译，再指出可能误读处，最后交一版结果段。
```

**验收要点**　3.2 不带百分号。保留固定起点、换地图后差异缩小和未检验三个限定。


<a id="field-18"></a>

## 数据工程与 SQL

### dbt · 从 SQL 补字段说明

[Reddit · r/dataengineering · 社区转介](https://www.reddit.com/r/dataengineering/comments/1skz7kh/claude_skills_for_dbt/) · [原项目或技能文件](https://github.com/AltimateAI/data-engineering-skills/blob/9026f3cd03d3c5795f36da89a9d325bce5f3dbdb/skills/dbt/documenting-dbt-models/SKILL.md) · [随库文件](packs/community/skills/documenting-dbt-models/SKILL.md)

讨论列出了 AltimateAI 工具集。这里选文档技能，提供模型 SQL、同目录 YAML 和一条样例数据。

```text
读取 packs/community/skills/documenting-dbt-models/SKILL.md，只在本次任务中使用这个方法。模型按 user_id 聚合已支付订单，计算 SUM(amount_cents) AS paid_total，排除 cancelled。给 schema.yml 补模型粒度、字段单位与排除条件，未知币种标待确认。
```

**验收要点**　每位用户一行，金额单位保留分。不能直接写成美元或把缺失用户补成零。

### dbt · 给边界情况补单测

[Reddit · r/dataengineering · 用户推荐](https://www.reddit.com/r/dataengineering/comments/1skz7kh/claude_skills_for_dbt/) · [原项目或技能文件](https://github.com/dbt-labs/dbt-agent-skills/blob/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/adding-dbt-unit-test/SKILL.md)

评论推荐 dbt Labs 技能包。这里选 adding-dbt-unit-test，附模型与上游引用，先确认项目版本。

```text
模型 orders_net 左连退款表，按订单汇总后计算净额。A 金额 100，退款 20 和 10；B 金额 50，无退款。请给 dbt 单测的输入和期望行，解释它能抓到哪两类错误。
```

**验收要点**　A 为 70，B 为 50。可发现订单被重复累加、无退款记录导致空值的情况。


<a id="field-19"></a>

## 游戏设计与开发

### Godot · 排查重复触发

[Reddit · r/aigamedev · 社区转介](https://www.reddit.com/r/aigamedev/comments/1p2uwp9/how_to_make_ai_agents_work_reliably_with_godot/) · [原项目或技能文件](https://github.com/SufficientDaikon/godot-kit/blob/6c8a69b6e791174f6dea2766f1481eac92dd8541/skills/godot-debugging/SKILL.md) · [随库文件](packs/community/skills/godot-debugging/SKILL.md)

讨论给出了 Godot Kit 仓库链接。这里选其中的调试技能，先说明引擎版本和最短复现路径。

```text
读取 packs/community/skills/godot-debugging/SKILL.md，只在本次任务中使用这个方法。Godot 4 中第一次拿金币加 1，重开关卡后每枚加 2。积分由常驻节点维护。给三个可区分的原因、每个原因一条观察方法，再给最小修复方向。
```

**验收要点**　区分重复实例、重复发射与多个监听者。没有运行日志时不能直接断言原因。

### Game Studios · 数值平衡检查

[Reddit · r/aigamedev · 用户推荐](https://www.reddit.com/r/aigamedev/comments/1xj5z85/any_claude_code_skills_youd_recommend_for/) · [原项目或技能文件](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/.claude/skills/balance-check/SKILL.md)

用户推荐整套游戏开发技能。这里选 balance-check，在项目副本中准备规则表和比较条件。

```text
原创游戏里，剑每击 12 点、间隔 1 秒；弓每击 8 点、间隔 0.5 秒。敌人每击固定减伤 5 点，最低伤害 1，忽略首击。比较有甲和无甲的持续秒伤，别改配置。
```

**验收要点**　无甲时剑 12、弓 16。有甲时剑 7、弓 6。说明排名为何反转。


<a id="field-20"></a>

## 旅行与日常规划

### 行李清单 · 只带一个小包

[Reddit · r/ChatOn_AI · 实用经验](https://www.reddit.com/r/ChatOn_AI/comments/1rw9krg)

原帖分享了按目的地和天数列行李的提示。加入容量、可清洗日期和住宿已提供的物品。

```text
三晚四天去海边写生，只带 20 L 包。第二晚能洗衣并晾干，住处有毛巾，画板占 6 L。分身上穿、包内带和可省略三栏，列最少换洗件数。
```

**验收要点**　可用空间剩 14 L。清楚区分穿着与装包数量，估算体积要注明假设。

### 旅行备用路线 · 下雨或闭馆

[X · @codeby_abir · 提示词分享](https://x.com/codeby_abir/status/2105989625877852472) · [Thread Reader 展开页](https://threadreaderapp.com/thread/2105989566800994347.html)

原帖建议分晴天与受阻两套方案。提供地点间移动时间、预约和最迟抵达时间。

```text
模拟行程 10 点从酒店出发，公园和书店各距酒店 20 分钟，两地到餐厅都要 30 分钟。12 点午餐已订。晴天逛公园，雨天换书店，两条路线均留 10 分钟缓冲。
```

**验收要点**　两条路线最迟 11:20 离开景点，最多停留 60 分钟。未给营业时间时标待核。


<a id="field-21"></a>

## 思维方法与决策

### 反方审查 · 找出推理断点

[Reddit · r/ChatGPTPromptGenius · 提示词分享](https://www.reddit.com/r/ChatGPTPromptGenius/comments/1mj2b9k)

原帖让助手主动质疑推理。先写出结论和现有证据，再要求指出什么信息能改变判断。

```text
我认为“给网站每周多加 100 个工具，用户就更容易找到好工具”，依据是新条目的访问量高。请指出最关键的隐含假设、一个替代解释和能分辨两者的实验。
```

**验收要点**　要考虑首页曝光带来的流量。指标至少包含找到合适工具的时间或任务完成率。

### 决策利弊 · 找到改选的临界点

[X · @heykahn · 提示词分享](https://x.com/heykahn/status/1656269625821392897) · [Thread Reader 展开页](https://threadreaderapp.com/thread/1656269623166382080.html)

原帖建议先列利弊。这里增加可计算的时间成本，让使用者看清多久值得改选。

```text
每周整理资料手工要 50 分钟。自动化要先花 3 小时，此后每周维护 20 分钟。分别按使用 4 周和 12 周列利弊，并算出何时能省时间。
```

**验收要点**　第 6 周持平，第 7 周开始节省。4 周多花 60 分钟，12 周省 180 分钟。
