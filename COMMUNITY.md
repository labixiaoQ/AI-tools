# 中文社区补查与用例

[在线选择](https://labixiaoq.github.io/AI-tools/?via=roundcn) · [只看有中文推荐或清单收录的项目](https://labixiaoq.github.io/AI-tools/?via=cn) · [检索方法与局限](reports/discovery.md) · [第三方许可](THIRD_PARTY.md)

共 70 个案例，出自 57 个仓库。其中 38 个仓库有中文推荐文章或清单记录，其他来自原仓库及作者说明。推荐可能面向整个仓库。案例由本库编写，检查项供读者试用时核对，未做效果排名。

按需 Skill 可以从项目根目录直接读取。上游 Prompt 可以打开本库文本后复制。外部项目需要读原仓库的安装说明，尤其注意脚本、账号和数据权限。

- [论文写作与润色 · 4 项](#case-1)
- [文献检索与综述 · 3 项](#case-2)
- [调研与资料整理 · 3 项](#case-3)
- [科研绘图与数据 · 4 项](#case-4)
- [流程图与白板 · 4 项](#case-5)
- [演示与 PPT · 4 项](#case-6)
- [图像生成与设计 · 3 项](#case-7)
- [视频与音频 · 4 项](#case-8)
- [办公与 App 自动化 · 3 项](#case-9)
- [学习与生活 · 3 项](#case-10)
- [Codex 与 Agent · 3 项](#case-11)
- [产品与用户研究 · 3 项](#case-12)
- [市场与内容运营 · 3 项](#case-13)
- [客户支持与销售 · 4 项](#case-14)
- [求职与团队协作 · 3 项](#case-15)
- [教学与课程设计 · 3 项](#case-16)
- [技术写作与本地化 · 3 项](#case-17)
- [数据工程与 SQL · 4 项](#case-18)
- [游戏设计与开发 · 3 项](#case-19)
- [旅行与日常规划 · 3 项](#case-20)
- [思维方法与决策 · 3 项](#case-21)

<a id="case-1"></a>

## 论文写作与润色

### 说人话 · 按原稿修订

先标出中文套话，再按作者原来的口气改写。

[MrGeDiao/shuorenhua · 原文件](https://github.com/MrGeDiao/shuorenhua/blob/74358ec363d0b7272aa3372a42d6ef4a0fe6ebb0/skills/shuorenhua/SKILL.md) · [本库原文](packs/community/skills/shuorenhua/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L111) · [清单收录 · Jason-Mar1/awesome-academic-research-skills](https://github.com/Jason-Mar1/awesome-academic-research-skills/blob/c02149950bb4a561d80dd2ec5b37bc1f88648953/README.zh-CN.md?plain=1#L140) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L130)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/shuorenhua/SKILL.md，只在本次任务中使用这个方法。先列出问题，然后给一版修订。“本研究创新性地构建了强大框架，为未来开辟新路径。我们在 3 个数据集中的 2 个上降低了误差。”
```

检查时看这几点　保留 2/3 的范围，不代写第三个数据集的结果。

### Humanizer 中文版

清理模板化表达，同时保留结论强度。

[op7418/Humanizer-zh · 原文件](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) · [本库原文](packs/community/skills/humanizer-zh/SKILL.md) · [作者推荐 · 程序员阿Kai · 自媒体技能试用](https://www.cnblogs.com/AKaii/articles/24010565) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L740) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L112) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L116)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/humanizer-zh/SKILL.md，只在本次任务中使用这个方法。把“值得注意的是，本方法无疑展现了卓越能力。20 次试验里多完成了 2 次任务，未做显著性检验”改成自然的中文结果段。
```

检查时看这几点　保留次数和未检验的限定，不把两次换成两个百分点。

### 审稿回复前的证据梳理

按审稿人关切整理回应方案，给作者复核。

[TobiasLee/Rebuttal-Skill · 原文件](https://github.com/TobiasLee/Rebuttal-Skill/blob/7315391c54b73df96cda47da2a19a5235484c36b/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L403) · [清单收录 · Jason-Mar1/awesome-academic-research-skills](https://github.com/Jason-Mar1/awesome-academic-research-skills/blob/c02149950bb4a561d80dd2ec5b37bc1f88648953/README.zh-CN.md?plain=1#L43)

按上游说明加载 academic-rebuttal。先附上完整审稿意见、对应实验表和回复字数上限。把预算与硬件配置列在一起，让助手逐条关联证据。

```text
审稿人说训练预算不公平。A 用 8 小时，B 用 6 小时，限 48 小时回复。按可核查事实、缺口、可补实验列清单，先不写回信。
```

检查时看这几点　保留两小时差距。等预算实验只能列为计划，不能声称已经完成。

### Paper Proof 投稿前复核

查 LaTeX 表格、正文中的提升幅度与引用。

[zch6a/paper-proof · 原文件](https://github.com/zch6a/paper-proof/blob/e9e89fc2db547fa7ed59d89348c845004f24faa7/plugin/skills/paper-proof/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L363)

按上游说明加载 paper-proof。在 LaTeX 项目副本里指定主文件、表格编号和指标方向，先要求报告文件位置，确认后再改正文。

```text
表 2 写基线 71.0、本文 73.0，但基线加粗，正文称“提高 2%”。找出要复核的地方，注明修订依据。
```

检查时看这几点　核实指标方向，区分 2 个百分点和相对增幅，未查原文的引用标待核。


<a id="case-2"></a>

## 文献检索与综述

### 批判性整合综述

用争议和机制组织文献，适合理论性综述。

[ozzyzhou99/critical-integrative-review-skill · 原文件](https://github.com/ozzyzhou99/critical-integrative-review-skill/blob/0751e26affe862cbfcace5afa60f74acccc41198/write-critical-literature-review/SKILL.md) · [本库原文](packs/community/skills/write-critical-literature-review/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L65)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/write-critical-literature-review/SKILL.md，只在本次任务中使用这个方法。甲研究追踪一个学期，乙只测课后即时成绩，两者对反馈效果看法相反。先搭一个综合矩阵并列出需补的材料。
```

检查时看这几点　测量时间和研究对象分列，避免把不同结局当矛盾，也不要声称全面覆盖。

### 知网检索 · CNKI Search

按中文关键词、年份和来源整理知网题录。

[cookjohn/cnki-skills · 原文件](https://github.com/cookjohn/cnki-skills/blob/20d65f660456daf53ad0f7c74494ac3b829b925f/skills/cnki-search/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L63)

按上游说明加载 cnki-search。在能访问知网的浏览器里准备检索环境，输入中文检索词，再按年份和期刊筛选。无全文权限时只整理题录。

```text
检索 2021—2025 年“项目式学习”与“形成性评价”同时出现的论文，只列能打开题录的前 10 条并记录检索式。
```

检查时看这几点　需可用的浏览器和知网访问权限。逐条核对题名与年份，访问受限时保留检索式。

### Wenxian 文献标识转 BibTeX

从 DOI、arXiv ID 等生成可核对的书目。

[njzjz/wenxian · 原文件](https://github.com/njzjz/wenxian/blob/fc365238b834803787b9aebe53df28147948173f/skill/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L97)

按上游说明加载 wenxian。准备 Python 3.10 或更新版，按原仓库配置工具。每行放一个标识符或链接，输出格式选 BibTeX。

```text
把 arXiv:1706.03762 和同一个地址的网页链接整理为 BibTeX。给出合并重复记录的理由。
```

检查时看这几点　需要上游工具和网络。核对作者顺序、题名与版本，重复输入只保留一条。


<a id="case-3"></a>

## 调研与资料整理

### 最近 30 天 · 中文社区

从中文平台收集近期使用反馈和原帖。

[Jesseovo/last30days-skill-cn · 原文件](https://github.com/Jesseovo/last30days-skill-cn/blob/b25467906a772e61d699690b3ceaf1c15f3dd1a4/skills/last30days/SKILL.md)

按上游说明加载 last30days-cn。按上游说明配置可访问的平台，明确截止日期与搜索词。先看命中帖及链接，再汇总分歧，单列访问失败的平台。

```text
整理近 30 天关于“离线笔记同步冲突”的第一手经历，剔除同一截图的搬运帖，按平台和日期列出原链接。
```

检查时看这几点　先核对平台权限。区分亲历、转述和推广，不能用发帖数估计故障率。

### Benchmark 评测协议调研

提取论文中的任务、指标、数据划分和评测细节。

[HengtaoWu/benchmark-research-skill · 原文件](https://github.com/HengtaoWu/benchmark-research-skill/blob/b620e27108a43f33c0a0554a55b9381a58344720/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L209)

按上游说明加载 benchmark-research-skill。附上三篇论文和附录，指定对照的任务与版本。先把一篇的评测设置整理成表，确认列名后再补其余两篇。

```text
从我提供的三份智能体论文中提取任务成功判据、动作上限、重试次数和超时处理。哪些结果不能直接横比？
```

检查时看这几点　报告对应页码或表号，未说明的重试规则不能按零处理。

### 花叔 · 研究报告编排

把资料、图表和证据组织成便于审阅的报告。

[alchaincyf/huashu-report · 原文件](https://github.com/alchaincyf/huashu-report/blob/0956bb6b84e79d7b4efa9c7dcad2b5ca520b4561/SKILL.md)

按上游说明加载 huashu-report。把访谈笔记、产品说明和简报读者放在一起。先让助手给每个结论标上材料编号，确认后再排版。

```text
为部门选型写两页简报。访谈 8 人中 5 人要离线功能，现有两款产品仅一款写明支持。先做证据表和逐页标题。
```

检查时看这几点　访谈结果限于样本。区分明确支持、明确不支持和文档未提及。


<a id="case-4"></a>

## 科研绘图与数据

### 如何展示一组偏态数据

用原版可视化模板选择图型与标注。

[dalingdao/awesome-ai-prompts-zh · 原文件](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L98-L117) · [本库原文](patterns/chart-choice/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/chart-choice/PROMPT.md 中的完整提示词，用于下面的材料。比较三种算法各 20 次运行的耗时，少量试次超过一分钟。我要投到单栏论文，怎样同时展示典型水平和长尾？
```

检查时看这几点　看方案有没有交代超时点、样本量、单位及对数坐标的含义。

### OpenTikZ 论文矢量图

用可编辑的 TikZ 组织论文结构图。

[opentikz/opentikz · 原文件](https://github.com/opentikz/opentikz/blob/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/skills/using-opentikz/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L197)

按上游说明加载 using-opentikz。准备可编译 TikZ 的 LaTeX 环境，告诉助手版心宽度和节点关系。先选接近的图例再改源码，编译后按印刷尺寸检查。

```text
为双栏论文做 85 毫米宽的模型图。编码器共享参数，两条支路分别预测类别和置信度，附可编译源码。
```

检查时看这几点　共享模块只画一次，检查缩到单栏后文字和箭头是否仍清楚。

### CCF-Figure 科研配图

从计算机论文方法描述整理科研插图方案。

[Deepshare-Official/CCF-Figure · 原文件](https://github.com/Deepshare-Official/CCF-Figure/blob/37f46a77ba620b2c1e7b722f41b80809f8d958ff/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L189)

按上游说明加载 scientific-figure-generator。分开写训练、推理时的数据流，在调用绘图服务前先审阅提示词中的标签与箭头。

```text
训练时用教师模型指导学生，推理时只保留学生。给我一张能看出两阶段差异的图的绘制提示，先别生图。
```

检查时看这几点　检查教师、损失和监督信号是否只出现在训练区，避免生成虚构数据。

### Academic Figure · 方法图

把论文中的技术流程拆成图形元素与关系。

[TingxiYu/academic-figure-skill · 原文件](https://github.com/TingxiYu/academic-figure-skill/blob/1df9940dd01ac939f072b12fe28d6353b79b90f9/SKILL.md) · [清单收录 · Jason-Mar1/awesome-academic-research-skills](https://github.com/Jason-Mar1/awesome-academic-research-skills/blob/c02149950bb4a561d80dd2ec5b37bc1f88648953/README.zh-CN.md?plain=1#L39)

按上游说明加载 academic-figure-skill。附上方法段和图注，明确哪些步骤只在训练集执行。核对节点和连线后再选导出格式。

```text
输入数据先去重，再按用户分训练集和测试集，归一化只拟合训练集。请先输出图的节点和边。
```

检查时看这几点　图中不能出现从测试数据回流到拟合步骤的箭头。渲染前核实模型依赖。


<a id="case-5"></a>

## 流程图与白板

### FlowMotion 口述转流程

把会议口述或字幕整理为流程与分步讲解。

[julilaoshi/flowmotion-skill · 原文件](https://github.com/julilaoshi/flowmotion-skill/blob/cc730ec7f70c92aa6b2731f8fd3c4dedb5f01a6e/skill/SKILL.md) · [本库原文](packs/community/skills/flowmotion-skill/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/flowmotion-skill/SKILL.md，只在本次任务中使用这个方法。把口述“先查库存，缺货先登记，到货再通知，有货则付款，付款失败回到订单”整理成一张图和三步讲解。
```

检查时看这几点　缺货和支付失败要回到不同节点，不能省略等待过程。

### 信息图转可编辑 SVG

归藏的图像转 SVG 原版提示词。

[op7418/guizang-s-prompt · 原文件](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Text/%E4%BF%A1%E6%81%AF%E5%9B%BE%E8%BD%AC%E5%8F%AF%E7%BC%96%E8%BE%91SVG.md?plain=1#L22-L39) · [作者原帖](https://x.com/op7418/status/1983170448272900480) · [本库原文](patterns/infographic-svg/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/infographic-svg/PROMPT.md 中的完整提示词，用于下面的材料。附上我画的三列信息图。标题“周报”、三列数字 18、12、6 都要保留成可编辑文本。
```

检查时看这几点　在矢量编辑器中单独改掉 12，核对其余元素没有被栅格化或错位。

### Draw.io 可编辑流程图

从流程或代码结构生成 draw.io 源文件。

[Agents365-ai/drawio-skill · 原文件](https://github.com/Agents365-ai/drawio-skill/blob/64032d259abf538cd31233abb202ee51c4b0519f/skills/drawio-skill/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L191) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L259)

按上游说明加载 drawio-skill。明确指定使用此技能，写清每个判断条件和退回路径。输出 .drawio 后用 diagrams.net 拖动节点检查连接线。

```text
画请假审批。一天内直属负责人批准，超过一天再交人事；退回后允许修改重提。给可编辑文件。
```

检查时看这几点　打开文件后能独立移动节点。分别走一遍恰好一天和超过一天的路径。

### 从截图重建 draw.io

根据已有流程图恢复图形和连接线。

[HKUSTDial/Supervisor-Skills · 原文件](https://github.com/HKUSTDial/Supervisor-Skills/blob/30759eb2fb907f7263cbae40e2d9720f5294a526/others/drawio-reconstruction/SKILL.md) · [清单收录 · neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills/blob/093e2e1303cd38df1eef61b098bb2afe1c2da673/README.zh-CN.md?plain=1#L193)

按上游说明加载 drawio-reconstruction。上传清晰的原图，注明虚线、泳道和文字的含义。打开生成的 .drawio，对照原图逐条检查跨泳道连线。

```text
用我自己画的白板照片还原流程，保留虚线、泳道和节点名称，识别不了的文字标问号。
```

检查时看这几点　逐个移动两个节点，确认线条仍连接在形状上，核对箭头方向和不确定文字。


<a id="case-6"></a>

## 演示与 PPT

### Academic PPTX 学术报告

从论证顺序安排研究报告，配有逐页版式说明。

[Gabberflast/academic-pptx-skill · 原文件](https://github.com/Gabberflast/academic-pptx-skill/blob/9f2b703ffe8d1449851617665ab1ffb3516d54ac/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L659)

技能文件声明为专有许可，与仓库许可信息不一致，复用前请向作者确认。试排时准备论文、主图表编号与报告时长。

```text
把一篇有两张主表、一张失败案例图的论文压成 8 分钟报告。先给逐页时间、结论和引用图号。
```

检查时看这几点　总时长留出过渡。实际制作文件还需要上游所列的 PPTX 工具。

### 手绘技术演示页

中文手绘演示的整页图片方案。

[helloianneo/ian-handdrawn-ppt · 原文件](https://github.com/helloianneo/ian-handdrawn-ppt/blob/31d29adf430b8342cf8733161f7051e77bb14505/ian-handdrawn-ppt/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L113) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L227)

按上游说明加载 ian-handdrawn-ppt。提供技术流程、听众和画面比例，先选一页确定线条、字体和颜色，再沿用图例扩展到其他页。

```text
用同一组图例说明缓存命中和未命中，先做封面和一张正文的草图说明，标题不超过 12 个字。
```

检查时看这几点　检查图例颜色前后一致。输出为整页图像，需要改字时保留文案源稿。

### 可编辑毕业答辩 PPTX

从论文 PDF 或 LaTeX 制作答辩演示。

[zouchenzhen/thesis-defense-pptx-skill · 原文件](https://github.com/zouchenzhen/thesis-defense-pptx-skill/blob/52cadd2b55e2f9a065fd6e4e3e4f7dbf342e7400/skills/thesis-defense-pptx/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L768)

按上游说明加载 thesis-defense-pptx。准备论文 PDF 或 LaTeX 工程和现有 PPTX 模板。标出必讲的图表编号，导出后试改一个标题和一格数据。

```text
本科答辩只有 6 分钟。保留论文图 3 和表 4，正文最多 7 页，附录放推导，标出每页的证据出处。
```

检查时看这几点　用 PowerPoint 测试改标题、表格单元格和图注，检查中文字体与公式。

### 大师 PPT · 浏览器排版

先在浏览器检查和编辑演示页。

[chuspeeism/dashi-ppt-skill · 原文件](https://github.com/chuspeeism/dashi-ppt-skill/blob/d2b75389ca056a3a8fb5b997b79a098acce0c189/skills/dashi-ppt/SKILL.md) · [清单收录 · HelloGitHub 第 125 期](https://github.com/521xueweihan/HelloGitHub/blob/a2a1c5fd59703b3bd845a66c27c23a7807ce2f8f/content/HelloGitHub125.md?plain=1#L126) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L563) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L215)

按上游说明加载 dashi-ppt。给出页面数、投影比例和最长的标题，先生成一页 HTML。在浏览器断网预览，检查字体与图片后再导出。

```text
把季度复盘做成五页，试排一张含两条长中文标题的页面，投影比例 16:9，现场可能断网。
```

检查时看这几点　检查最长标题、字体与本地资源。需要交付 PPTX 时另测可编辑性。


<a id="case-7"></a>

## 图像生成与设计

### 归藏 · 材质插画

把概念或图表改成有材质感的解释图。

[op7418/guizang-material-illustration · 原文件](https://github.com/op7418/guizang-material-illustration/blob/cf26e194ce075cd205329abab29cc71fda3e78b2/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L66) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L300)

按上游说明加载 guizang-material-illustration。提供三个动作、参考材质和文字留白位置。先看构图草案，再把确认的描述交给绘图模型。

```text
为社区图书交换画一张纸张拼贴插画，顺序是带书、贴签、换书，留出三块可后期加字的区域。
```

检查时看这几点　不依靠小字也能看清三个动作。只使用自有素材。

### 极简小志海报

为独立出版物或活动生成留白明确的海报方案。

[LiamGvchi/gc-minimal-zine-poster · 原文件](https://github.com/LiamGvchi/gc-minimal-zine-poster/blob/ddb0d66b24a94f9c4fdd1f02835a836a2db3774e/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L73) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L116)

按上游说明加载 gc-minimal-zine-poster-v0-3。给出纸张尺寸、主题、颜色和最终要排的文字。先看缩略图的视觉重心，再在实际尺寸下检查留白。

```text
周末旧书市集要一张 A3 海报。主体是折角书页，右下留给时间地点，限用黑色和砖红色。
```

检查时看这几点　换上真实信息后仍能读清时间和地点，印刷前复核尺寸。

### 城市天气卡片提示词

从社区图例中选取天气卡片模板，定位到原帖及图例。

[PicoTrex/Awesome-Nano-Banana-images · 原文件](https://github.com/PicoTrex/Awesome-Nano-Banana-images/blob/2558bf0bb825be150c5d1aeab918cd90004882d3/README.md?plain=1#L1036-L1048) · [作者原帖](https://x.com/dotey/status/1995720976068137048) · [清单收录 · GitHubDaily/GitHubDaily](https://github.com/GitHubDaily/GitHubDaily/blob/5108d021a173c2e53684b39b5972e6c2b2750c71/README.md?plain=1#L964)

复制原文中的天气卡片提示词，替换城市与天气字段。演示时移除实时查询要求，再附上以下数据。

```text
使用演示数据，城市杭州，阴天，18—23℃。设计一张天气卡片，注明“示例”，不查询实时天气。
```

检查时看这几点　逐字检查城市、单位、温度范围和示例标识，避免把合成图当实况。


<a id="case-8"></a>

## 视频与音频

### 产品标志一镜到底

归藏的 Seedance 标志动画提示词模板。

[op7418/guizang-s-prompt · 原文件](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Video/Seedance%202.0%20%E4%BA%A7%E5%93%81%20Logo%20%E5%AE%A3%E4%BC%A0%E5%8A%A8%E7%94%BB.md?plain=1#L21-L75) · [作者原帖](https://x.com/op7418/status/2043681071565517238) · [本库原文](patterns/logo-motion-brief/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/logo-motion-brief/PROMPT.md 中的完整提示词，用于下面的材料。给自制的茶叶形标志写 15 秒静音镜头提示，叶片从纸面轻轻抬起，最后回到原始轮廓，背景米白。
```

检查时看这几点　输出可交给视频生成器的提示词，保留轮廓、时长和镜头连续性。

### 归藏 · 软件更新视频

利用现有产品界面编排版本更新演示。

[op7418/guizang-product-video-skill · 原文件](https://github.com/op7418/guizang-product-video-skill/blob/18842e0f49a9eb2b8c00cc065ec37b314e235aaa/SKILL.md)

按上游说明加载 guizang-product-video-skill。附上自有录屏、更新说明与目标时长，把关键动作按时间排序。先核对分镜，确认后再准备渲染环境。

```text
用自有录屏讲清“文件夹可批量改名”，总长 18 秒。先标出选择、预览和撤销三个动作的起止秒数，静音。
```

检查时看这几点　三个操作都能从录屏中找到，首尾有停留，不虚构按钮和成功提示。

### 手绘日记分镜

把中文故事或有序图片拆成连续画面。

[gnipbao/story-to-handdrawn-video · 原文件](https://github.com/gnipbao/story-to-handdrawn-video/blob/198aefa9b298af3a20d3bd757c93433623d38ccd/skill-package/story-to-handdrawn-video/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L103) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L115) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L131)

按上游说明加载 story-to-handdrawn-video。按顺序给草图编号，说明画面光源和角色不变的特征。先把每个镜头对应到草图，再检查衔接。

```text
用四张自有草图讲纸船从书桌到水盆的故事，12 秒，只有一盏台灯。先做无声分镜。
```

检查时看这几点　四个镜头时长相加等于 12 秒，检查折痕、光源和运动方向。

### 纸片拼贴视频

用分层素材和时间轴组织短片，支持分阶段预览。

[cyberlesterr/paper-collage-video · 原文件](https://github.com/cyberlesterr/paper-collage-video/blob/d6b9a422d6e1cc0ee9e4170fc9c0c5340c0d458e/plugins/paper-collage-video/skills/make-paper-collage-video/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L118)

按上游说明加载 make-paper-collage-video。在 Remotion 项目副本中给透明素材分层命名。先预览第一帧和最后一帧，检查循环接缝后再渲染。

```text
用我画的云、山、火车三层素材做 6 秒循环。先给层级、运动速度和预览检查项，不渲染。
```

检查时看这几点　远山慢于近景，尾帧接首帧不跳动。渲染需准备对应视频环境。


<a id="case-9"></a>

## 办公与 App 自动化

### 把临时做法写成 SOP

把多次重复的工作拆成可以交接的操作说明。

[Ronnie2025/ai-workflow-prompts-zh · 原文件](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L240-L249) · [本库原文](patterns/sop-cn/PROMPT.md) · [清单收录 · langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts/blob/c8e5dbd3bc01740728fd1ab8f8d4f654a17e3697/README.md?plain=1#L1173)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/sop-cn/PROMPT.md 中的完整提示词，用于下面的材料。每周五从两份表合并报名记录，邮箱去重，缺邮箱单列，超过 40 人进入候补。请写新人能照着做的步骤。
```

检查时看这几点　说明同邮箱保留哪条、并列时如何处理、名单交给谁复核，未知规则留待确认。

### 会议记录里的待办与疑问

从口语记录提取决定和下一步。

[Ronnie2025/ai-workflow-prompts-zh · 原文件](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L89-L100) · [本库原文](patterns/action-list-cn/PROMPT.md) · [清单收录 · langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts/blob/c8e5dbd3bc01740728fd1ab8f8d4f654a17e3697/README.md?plain=1#L1173)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/action-list-cn/PROMPT.md 中的完整提示词，用于下面的材料。“林周五出初稿。预算可能由张看，但还没问。上线日期等评审。”整理为可发给参会者确认的清单。
```

检查时看这几点　林的任务有截止日。张的责任和上线日期保持未确认，不自动发送。

### 花叔 Excel · 脏表核账

先检查字段和金额口径，再清洗并对账。

[alchaincyf/huashu-excel · 原文件](https://github.com/alchaincyf/huashu-excel/blob/99356b40eeb74e59185aa3742a6d611df1c5f261/SKILL.md)

按上游说明加载 huashu-excel。在工作簿副本中注明每张表一行代表什么、订单键和退款口径。先让助手列出重复键，核实后再汇总。

```text
销售表中订单 A 有两行商品 60 和 40，订单金额列均为 100。退款表另有 20。请在副本上算净额并说明口径。
```

检查时看这几点　正确净额为 80。不要直接对重复的订单金额列求和，保留原始行号。


<a id="case-10"></a>

## 学习与生活

### 家庭收纳规划

把空间尺寸和日常使用习惯变成收纳方案。

[dalingdao/awesome-ai-prompts-zh · 原文件](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L106-L123) · [本库原文](patterns/storage-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/storage-cn/PROMPT.md 中的完整提示词，用于下面的材料。玄关宽 90 厘米，已有深 30 厘米的柜子，常用六双鞋和两把伞。尽量不买新家具，安排雨天的湿物区。
```

检查时看这几点　区分净空与柜深，门扇方向未知时先问，别假定能增加一排柜子。

### 费曼式学习追问

用朴素解释和反例检查自己是否真正理解。

[alchaincyf/feynman-skill · 原文件](https://github.com/alchaincyf/feynman-skill/blob/7e88fc461db85a794b87cfa117ec94dc37683e37/SKILL.md) · [清单收录 · iwanderleo/everythingskill.net](https://github.com/iwanderleo/everythingskill.net/blob/30f489a81cb6e0b9527bb45be96a27924c5fe1f5/app/data/skills.json?plain=1#L375)

按上游说明加载 feynman-perspective。先用自己的话解释一个概念，让助手指出解释在哪个例子上会失效。补全解释后，再做一道不同情境的题。

```text
我解释递归是“函数不停调用自己”。请找出这句话遗漏的关键条件，用一个三层目录举例，并出一道迁移题。
```

检查时看这几点　应能说清停止条件，并展示一次实际返回过程。

### 跨会话考试复习

从讲义定位考点，保留复习进度和错题。

[ZeKaiNie/universal-examprep-skill · 原文件](https://github.com/ZeKaiNie/universal-examprep-skill/blob/5a9e16c03e220d5d1a1e8117509a75950f86dccb/full/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L770) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L148)

按上游说明加载 universal-exam-cram-coach-full。提供考试范围、错题和每天可用时间。每次结束保存已练习的题、错误原因和下次起点，换会话时重新附上。

```text
距考试 5 天，每天 40 分钟。讲义只有第 2、4 章，错题集中在条件概率。先排两天并给下一次继续所需的记录。
```

检查时看这几点　每项任务有讲义出处，没提供的章节不编页码。进度文件不含学生身份信息。


<a id="case-11"></a>

## Codex 与 Agent

### 从代码仓库整理 Skill

把一个可复用工具的入口、依赖和示例整理成技能。

[YangYuHou/github-skill-forge · 原文件](https://github.com/YangYuHou/github-skill-forge/blob/a4d9926c230c13a77fc4582e89bf18f1090cdca6/github-skill-forge/SKILL.md) · [作者推荐 · 沉默王二 · 6 个实用 Skills](https://www.cnblogs.com/qing-gee/p/20166109)

按上游说明加载 github-skill-forge。指定自己维护的仓库和版本，先读 README、入口和参数定义。检查生成的技能草稿及脚本权限后再决定是否安装。

```text
只阅读我维护的 CSV 去重工具，先整理参数、依赖和三条测试输入。不要安装依赖或执行上游脚本。
```

检查时看这几点　每条命令都能回到现有帮助文档，区分已验证与待验证的步骤。

### 把手册变成按需指南

从自有文档中提取原则、操作步骤和反例。

[virgiliojr94/book-to-skill · 原文件](https://github.com/virgiliojr94/book-to-skill/blob/ef3421a7a25f858c45e86119afc33eaba158de8e/SKILL.md) · [作者推荐 · WaytoAGI · Codex 技能推荐](https://www.waytoagi.com/kb/ai-coding/codex-best-15-skills) · [清单收录 · HelloGitHub 第 125 期](https://github.com/521xueweihan/HelloGitHub/blob/a2a1c5fd59703b3bd845a66c27c23a7807ce2f8f/content/HelloGitHub125.md?plain=1#L150) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L651)

按上游说明加载 book-to-skill。提供有权使用且带页码的手册，圈定希望助手执行的章节。先核对提炼的规则和例外，再保存技能草稿。

```text
我有一份团队排版规范，只有 8 页。整理成一份只在排版时使用的技能草稿，每条要求带页码。
```

检查时看这几点　抽查三条规则，确保没有把示例扩成强制要求，保留原规范中的例外。

### Rust 编程陪练

通过短练习和进度记录学习 Rust。

[Akvicor/code-tutor-skills · 原文件](https://github.com/Akvicor/code-tutor-skills/blob/66bc8566dd52e099a3431a2568a2d6cb768ced5e/rust-tutor/SKILL.md) · [作者原帖](https://www.cnblogs.com/akvicor/p/20136420)

按上游说明加载 rust-tutor。说明熟悉的语言和 Rust 经验。要求一次只展示一个编译错误，先自己判断，再对照编译器输出。

```text
我会 Python，刚学 Rust。用一段所有权转移失败的小程序让我先猜错误，只在我回答后展示修复。
```

检查时看这几点　区分移动、借用和复制，不能把未经编译的推测写成实测输出。


<a id="case-12"></a>

## 产品与用户研究

### 用户反馈归纳

把重复反馈、少数意见和建议分开。

[jnMetaCode/agency-agents-zh · 原文件](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/product/product-feedback-synthesizer.md) · [本库原文](patterns/feedback-cn/PROMPT.md) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L118)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/feedback-cn/PROMPT.md 中的完整提示词，用于下面的材料。工单 01、03 来自同一人，吐槽导出慢；02 要链接过期；04 是管理员反对默认公开。给一页分析。
```

检查时看这几点　保留工单号，分别统计独立用户和工单次数，不能丢掉权限异议。

### 用户访谈教学

围绕真实行为组织追问，把推测留给后续核实。

[lifafa0616/yinxi-user-research-skills · 原文件](https://github.com/lifafa0616/yinxi-user-research-skills/blob/67ef831608190703c814188e602548009c893d8e/Skill/yinxi-user-research/yinxi-user-research-interview/SKILL.md)

按上游说明加载 yinxi-user-research-interview。给出研究问题和用户原话。按发生时间追问实际行为，演练时让同事扮演受访者，记录哪些问题暗示了答案。

```text
用户说“这个导出太麻烦了”。帮我准备五个不诱导对方的追问，从最近一次操作开始。
```

检查时看这几点　能问到触发场景、替代做法和成本，避免预设用户一定需要新按钮。

### 假设地图

按影响和证据强度筛选产品假设。

[deanpeters/Product-Manager-Skills · 原文件](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/plugins/pm-discover/skills/assumption-mapping/SKILL.md) · [作者推荐 · 狂师 · 测试场景选用产品经理技能](https://www.cnblogs.com/jinjiangongzuoshi/p/19833779) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L317)

按上游说明加载 assumption-mapping。提供决策、已知证据和开发成本，分别评估每条假设的影响及不确定性，选一条最值得先验证的假设。

```text
我们想上线批量审批。仅两名管理员提过需求，但预计工程要三周。列出需求、权限和采用率风险。
```

检查时看这几点　找出最该先验证的未知项并设计低成本测试，不能把两次反馈当总体比例。


<a id="case-13"></a>

## 市场与内容运营

### 长文改小红书草稿

用中文模板提炼可发布的具体经验。

[Ronnie2025/ai-workflow-prompts-zh · 原文件](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L49-L61) · [本库原文](patterns/rednote-cn/PROMPT.md) · [清单收录 · langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts/blob/c8e5dbd3bc01740728fd1ab8f8d4f654a17e3697/README.md?plain=1#L1173)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/rednote-cn/PROMPT.md 中的完整提示词，用于下面的材料。原文说图书馆延时开放只试行两周，周一闭馆，需携带校园卡。写成面向新生的短帖，避免营销口吻。
```

检查时看这几点　三项限制都在，别把试行说成长期开放。

### 归藏 · 多平台图文卡片

将同一主题做成小红书轮播和公众号封面。

[op7418/guizang-social-card-skill · 原文件](https://github.com/op7418/guizang-social-card-skill/blob/64d02d435fb092d3b403455a875e842fc8f29b8b/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L62)

按上游说明加载 guizang-social-card-skill。明确平台比例和不能删的活动信息。把标题、正文与报名方式分配到各页，再检查封面裁切。

```text
周末公益修车活动免费，限 20 人，需预约。做三张轮播文案和横、方两种封面的布局说明。
```

检查时看这几点　所有尺寸保留预约信息，不能暗示到场就能参加。

### 长文章拆成社媒短帖

给同一篇材料找多个独立叙述角度。

[JeffLi1993/content-repurposing-skills · 原文件](https://github.com/JeffLi1993/content-repurposing-skills/blob/64bd0ad95c658412a2a06df133e01f48eef5c210/long-blog-to-viral-social-posts/SKILL.md) · [清单收录 · BigPengSays/awesome-creator-skills](https://github.com/BigPengSays/awesome-creator-skills/blob/c9ce965cbfc23fc4742a70d975bf4f780cd3a326/README.md?plain=1#L85)

按上游说明加载 long-blog-to-viral-social-posts。附上原文和目标读者，圈出必须保留的限制条件。逐条对照短帖中的数字与原段落。

```text
一篇复盘写了注册率增长、退款率上升和数据缺口。拆成两条给产品同行的短帖，每条保留一项限制。
```

检查时看这几点　数据能定位回原文，不能只选增长数据或自行补上因果。


<a id="case-14"></a>

## 客户支持与销售

### 客服回复与升级判断

先澄清客户的困难，再给能验证的下一步。

[jnMetaCode/agency-agents-zh · 原文件](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/support/support-support-responder.md) · [本库原文](patterns/support-cn/PROMPT.md) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L118)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/support-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“昨晚付了款，今天还是试用版”，看不到订单号。写首封回复，说明最少需要核对的信息，别承诺退款。
```

检查时看这几点　不得索取密码、完整卡号或验证码。说明哪些情况需转人工。

### 售前需求访谈教练

从已有通话找出未问到的业务问题。

[jnMetaCode/agency-agents-zh · 原文件](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/sales/sales-discovery-coach.md) · [本库原文](patterns/sales-discovery-cn/PROMPT.md) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L118)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/sales-discovery-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“想上自动化”，只知道有 8 名操作员。给出 15 分钟访谈提纲，优先问今天怎么做和上次卡在哪里。
```

检查时看这几点　覆盖现有流程、失败成本和决策标准，不预设采购预算。

### 客户材料转方案初稿

基于已有材料写出项目边界和需确认事项。

[Ronnie2025/ai-workflow-prompts-zh · 原文件](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L108-L124) · [本库原文](patterns/proposal-cn/PROMPT.md) · [清单收录 · langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts/blob/c8e5dbd3bc01740728fd1ab8f8d4f654a17e3697/README.md?plain=1#L1173)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/proposal-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户想把表格周报改为看板。只确认了三张表和每周更新，权限、预算、上线日都未定。先给一页方案。
```

检查时看这几点　没有承诺交付日期，清楚区分确定范围与可选工作。

### Cordys CRM 销售跟进

从已有记录整理下一步和待确认事项。

[1Panel-dev/CordysCRM-skills · 原文件](https://github.com/1Panel-dev/CordysCRM-skills/blob/ac6926a998075bea4dc18ac30f070646061c67d1/skills/cordys-crm/SKILL.md)

按上游说明加载 cordys-crm。练习只需匿名记录，保持 CRM 断开。查真实商机时再按原仓库配置 Cordys CLI 和只读访问权限。

```text
用演示数据复盘客户甲。4 日收到报价，8 日提过数据导出，未约下次会议。仅给跟进计划，禁止发送、写回或改阶段。
```

检查时看这几点　接入实际系统需授权。报价不等于成交，下一步需确认联系人和时间。


<a id="case-15"></a>

## 求职与团队协作

### 简历项目深挖提问

用技术面试提示词检验经历中的证据。

[itMrBoy/resumePolice · 原文件](https://github.com/itMrBoy/resumePolice/blob/86e64f2e6c15dfd746f088cbb1cb546bb58e9e0a/prompt/question_v2_Zh.md) · [本库原文](patterns/resume-interview-cn/PROMPT.md) · [清单收录 · GitHubDaily/GitHubDaily](https://github.com/GitHubDaily/GitHubDaily/blob/5108d021a173c2e53684b39b5972e6c2b2750c71/README.md?plain=1#L453)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/resume-interview-cn/PROMPT.md 中的完整提示词，用于下面的材料。匿名简历写“通过缓存把 P95 从 800 毫秒降到 300 毫秒”。生成一组围绕测量环境和归因的递进问题，不评价候选人人格。
```

检查时看这几点　问题能核查样本、基线、并发与回退。不得把缺少细节直接当作造假。

### 真实面试复盘

把实际回答、事后补充和下一轮准备分开。

[chengzicv/chengzicv-career-skills · 原文件](https://github.com/chengzicv/chengzicv-career-skills/blob/05a24744048ff1884c6121f6e541fc0263bb181a/chengzicv-interview-review/SKILL.md)

按上游说明加载 chengzicv-interview-review。把面试官原问、你的原答与事后补充分别列出，先定位没有答到的追问点，再重答一次。

```text
面试官问“重试为什么不会重复扣款”，我只答了“做了缓存”。复盘遗漏，并给一条下次练习题。
```

检查时看这几点　建议方案不能冒充我做过的实现，区分知识缺口与表达缺口。

### 面试工具箱 · 逐轮演练

从岗位要求和项目证据出发追问。

[chen3tu/interview-master-skill · 原文件](https://github.com/chen3tu/interview-master-skill/blob/9e4405a9743e7d3b2d2a4f73d5c4ccd40136ae05/skills/interview-practice/SKILL.md) · [清单收录 · shishirui/awesome-claude-skills-zh](https://github.com/shishirui/awesome-claude-skills-zh/blob/960c0a04c7bcb7edf6b28dfcbb91ab63fc409bce/README.md?plain=1#L215)

按上游说明加载 interview-practice。贴出脱敏的岗位要求和真实履历，指定轮数。答完第一题再让助手追问，最后核对有无虚构经历。

```text
岗位要求 SQL 和指标分析。我整理过 200 行报名表，没做过线上看板。按真实经历模拟两轮，每轮先等我回答。
```

检查时看这几点　追问去重口径和校验过程，不暗示我主导过未参与的系统。


<a id="case-16"></a>

## 教学与课程设计

### 讲义转课后作业

把一段讲义改成能在半小时内完成的练习。

[Ronnie2025/ai-workflow-prompts-zh · 原文件](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L175-L190) · [本库原文](patterns/homework-cn/PROMPT.md) · [清单收录 · langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts/blob/c8e5dbd3bc01740728fd1ab8f8d4f654a17e3697/README.md?plain=1#L1173)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/homework-cn/PROMPT.md 中的完整提示词，用于下面的材料。讲义要点是“平均数易受极端值影响”。用 3、4、5、6、102 出一道小任务，要求学生解释为什么选中位数。
```

检查时看这几点　提交格式与评分点明确，平均数为 24，中位数为 5。

### 初中语文 · 预判误解

备课时预想学生会在哪里误读。

[ichangting/taotao-skills · 原文件](https://github.com/ichangting/taotao-skills/blob/4d6f67f4d88bcabc1f4f1fd857e0d92e7fb67575/skills/anticipated-misconceptions/SKILL.md)

按上游说明加载 anticipated-misconceptions。提供年级、节选和学生典型误答，让助手先设计能区分两种理解的提问，再准备纠偏活动。

```text
七年级学生常把第一人称叙述者等同于作者。准备两条诊断问题、典型误答和一段纠偏活动。
```

检查时看这几点　问题应让学生回到具体文本找证据，区分叙事身份和作者观点。

### 数学课堂即时检查

根据典型误解编一至三道形成性评价题。

[anthropics/k12-teacher-skills · 原文件](https://github.com/anthropics/k12-teacher-skills/blob/48a3b672c2a5ee785140c27695de97848a69fcf1/plugin/skills/k12-check-for-understanding/SKILL.md) · [清单收录 · yzfly/awesome-skills-zh](https://github.com/yzfly/awesome-skills-zh/blob/6a2fb3d73872d133c99129bc518b78810ea31205/README.md?plain=1#L414)

按上游说明加载 k12-check-for-understanding。写出学习目标和常见误算。每个选项对应一种思路，按学生的选择准备不同的追问。

```text
五年级比较 1/4 和 1/6。设计两道题，干扰项对应不同错误思路，并给出教师下一步怎么追问。
```

检查时看这几点　答案明确，能区分只看分母和不理解等分，给出各自的补讲方法。


<a id="case-17"></a>

## 技术写作与本地化

### 中文技术文档与界面文案

统一操作说明、术语和错误提示。

[gzhanlei/tech-doc-style-chinese · 原文件](https://github.com/gzhanlei/tech-doc-style-chinese/blob/31793ce681fe1d9c87377abae30fc056ad73ed16/SKILL.md)

按上游说明加载 tech-doc-style-chinese。附上界面原文、失败原因、允许的操作和字数限制。把改稿放回弹窗检查，确认下一步可执行。

```text
改写“提交失败，请稍后重试”。已知原因是文件超过 10 MB，支持 CSV，失败时原文件仍保留。
```

检查时看这几点　说明失败原因、上限和可执行的补救办法，不能要求无意义地重试。

### 长文翻译与术语表

按章节管理自有文档的翻译进度和术语。

[deusyu/translate-book · 原文件](https://github.com/deusyu/translate-book/blob/f3af32cc06c1bea17ec91bb3180345f2afaad576/SKILL.md) · [清单收录 · shishirui/awesome-claude-skills-zh](https://github.com/shishirui/awesome-claude-skills-zh/blob/960c0a04c7bcb7edf6b28dfcbb91ab63fc409bce/README.md?plain=1#L115)

按上游说明加载 translate-book。先提供一节原稿、已有术语表和禁止翻译的字段。校对试译并更新术语表，再交给下一节沿用。

```text
先翻我写的两节使用手册。workspace 统一为“工作区”，命令、文件路径和变量名保持不变，列出歧义词。
```

检查时看这几点　抽查两个章节的术语和命令。完整项目涉及文件处理，先用副本。

### 简化技术英语 ASD-STE100

用受控英语减少英文操作说明的歧义。

[danyuchn/asd-ste100-skill · 原文件](https://github.com/danyuchn/asd-ste100-skill/blob/d0840dcf1696a499e86b80a1f49af674b53f419c/SKILL.md) · [清单收录 · HelloGitHub 第 127 期](https://github.com/521xueweihan/HelloGitHub/blob/a2a1c5fd59703b3bd845a66c27c23a7807ce2f8f/content/HelloGitHub127.md?plain=1#L130)

按上游说明加载 asd-ste100。先说明动作主体、操作顺序和代词指代的对象，再逐句简化。涉及正式合规要求时仍需按适用版本人工复核。

```text
改写“If the file is invalid, retry it after checking it.” 已知应先校验输入文件，再重新运行导入命令。
```

检查时看这几点　消除两个 it 的歧义，明确操作顺序，不新增权限或前置条件。


<a id="case-18"></a>

## 数据工程与 SQL

### 从表结构写 SQL

用真实表结构和小样本检查聚合口径。

[dalingdao/awesome-ai-prompts-zh · 原文件](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L61-L78) · [本库原文](patterns/sql-request/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/sql-request/PROMPT.md 中的完整提示词，用于下面的材料。PostgreSQL 表 events(uid, day)。数据是 (A,1)、(A,1)、(B,1)、(A,2)。按天算去重活跃人数，给只读查询和预期结果。
```

检查时看这几点　第一天为 2，第二天为 1。不要把事件行数当成用户数。

### 数据管道设计评审

从采集、重跑和质量检查审视数据处理方案。

[jnMetaCode/agency-agents-zh · 原文件](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/engineering/engineering-data-engineer.md) · [本库原文](patterns/data-engineer-cn/PROMPT.md) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L118)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/data-engineer-cn/PROMPT.md 中的完整提示词，用于下面的材料。同一批订单可能晚到 48 小时，任务每天跑一次。设计能安全重跑的处理流程，先列唯一键和回补窗口。
```

检查时看这几点　用同一批次重放两次，说明怎样验证总额不变，以及晚到数据如何修正。

### SQL 列级血缘追踪

从已有 SQL 找到报表字段的上游来源。

[SeverusZh/sql-lineage-skill · 原文件](https://github.com/SeverusZh/sql-lineage-skill/blob/44a47cc628373ece20ede3949d14f9e6e4afe5b5/skill/SKILL.md)

按上游说明加载 lineage-trace。需 Python 3.9+ 和 lineage CLI。提供 SQL 仓库根路径、已建立索引的 .db 路径与目标表字段。逐步查 CLI 返回的 JSON，缺少索引时先停下。

```text
查询先按 order_id 汇总退款，再把订单金额减退款记为 net，最后按月汇总。请画出 net 的列级来源，标出空值风险。
```

检查时看这几点　分别追到订单和退款表，指出未匹配退款时的处理。仅分析本地 SQL。

### 阿里云数据分析任务编排

把周期性分析的业务问题、指标与依赖表写成可复用规范。

[aliyun/data-agent-skill · 原文件](https://github.com/aliyun/data-agent-skill/blob/7d0e92d86e6afeeda89c4c637c9e1b8941473a6a/data-agent-arcvis-skill/SKILL.md)

按上游说明加载 data-agent-arcvis-skill。准备脱敏的字段字典和分析目标，按上游 quest 包规范整理任务说明、分析步骤和验收条件。用空目录试做即可。

```text
为每周复购分析设计任务目录。只有 orders 和 users 两表，复购窗口 30 天。只列口径、字段和质量检查，不接线上库。
```

检查时看这几点　区分首次购买和复购时间，明确退款和窗口未满的用户怎么处理。


<a id="case-19"></a>

## 游戏设计与开发

### 游戏背包与物品交易

原作者标明为草稿，适合先推演容量与交易规则。

[Whaocaii/ai-game-skills · 原文件](https://github.com/Whaocaii/ai-game-skills/blob/c3d7a12947c0f97fe6654573ad7bf7ce48a09817/skills/inventory-system/SKILL.md) · [本库原文](packs/community/skills/inventory-system/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/inventory-system/SKILL.md，只在本次任务中使用这个方法。背包只有两个格子，第一格 9 个苹果，每格最多 10 个，第二格放钥匙。捡 3 个苹果时分别设计整批拒绝和部分接收的规则。
```

检查时看这几点　整批拒绝仍是 9 个；部分接收为 10 个，地上应剩 2 个。存档后不重复发放。

### 关卡设计师

用空间、节奏和观察线索安排新手关。

[jnMetaCode/agency-agents-zh · 原文件](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/game-development/level-designer.md) · [本库原文](patterns/level-design-cn/PROMPT.md) · [清单收录 · sanhuang520-ship-it/awesome-chinese-ai-tools](https://github.com/sanhuang520-ship-it/awesome-chinese-ai-tools/blob/55226c44d639516f49cde677f065829f71ea0d15/SKILLS.md?plain=1#L118)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/level-design-cn/PROMPT.md 中的完整提示词，用于下面的材料。原创送信游戏只有移动和按铃。设计一个三分钟教学关，玩家先看到门铃的效果，再独立完成一次投递。
```

检查时看这几点　首个障碍无需文字说明，失败可以重试，不会把信件永久丢失。

### 迷宫挖掘小游戏提示词

从中文游戏提示词提取可玩原型的规则。

[yaojingang/yao-open-prompts · 原文件](https://github.com/yaojingang/yao-open-prompts/blob/e1186e099dfb3d3f9fbb29d33c478c838231b46b/prompts/05-ai-education/children-games/child-game-maze-digging.md)

打开项目原文，取出迷宫玩法描述，换成下方尺寸和动作限制。先走通测试地图再编写界面。

```text
把挖掘迷宫缩成 7×7 方格，只要移动、挖开泥土、拿到钥匙、到达出口四个动作，先给一张可通关测试地图。
```

检查时看这几点　手动走出一条合法路径，检查挖掘次数、边界和重启后的初始状态。


<a id="case-20"></a>

## 旅行与日常规划

### 带老人和孩子的慢旅行

围绕午睡、步行距离和体力安排出行。

[iriswong31/family-travel-skills · 原文件](https://github.com/iriswong31/family-travel-skills/blob/213435cee623b01b82c79288782511c55099074e/family-slow-travel-planner/SKILL.md) · [本库原文](packs/community/skills/family-slow-travel-planner/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

```text
读取 packs/community/skills/family-slow-travel-planner/SKILL.md，只在本次任务中使用这个方法。三代人同行，幼儿 13 至 15 点午睡，老人每次最多步行 15 分钟。一天只排两个点，给雨天替代。
```

检查时看这几点　核对步行分段、午睡和返程余量。营业时间与无障碍条件列为行前核实项。

### 旅行规划输入模板

先填偏好、约束和预算，再让助手排路线。

[dalingdao/awesome-ai-prompts-zh · 原文件](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L29-L55) · [本库原文](patterns/trip-plan-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/trip-plan-cn/PROMPT.md 中的完整提示词，用于下面的材料。两人周六上午到站、周日下午离开。住宿已付，餐饮和市内交通合计上限 600 元。给出预算表和删减顺序。
```

检查时看这几点　预算总额不能按人重复放大，去掉住宿费用，未查到的价格明确标估算。

### 把行程放到地图上

把地点清单、先后顺序和交通安排放进交互地图。

[hiyeshu/trip-map-builder · 原文件](https://github.com/hiyeshu/trip-map-builder/blob/195fff619cb6bc68cf02b64f53456dd922babf46/SKILL.md)

按上游说明加载 trip-map-builder。先提供城市、完整地址和预约时间。核对同名地点后再连接地图服务，分享前去掉住宿等私人位置。

```text
已有酒店、博物馆、晚餐三处地址，博物馆 14 点预约。做地图前先列同名地点和缺失坐标，别猜经纬度。
```

检查时看这几点　链接和地名一致，留足换乘时间。调用地图或社区服务前确认权限。


<a id="case-21"></a>

## 思维方法与决策

### 购物决策清单

用决策模板明确硬约束、维护成本与偏好。

[dalingdao/awesome-ai-prompts-zh · 原文件](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L306-L329) · [本库原文](patterns/buy-or-skip/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

```text
读取 patterns/buy-or-skip/PROMPT.md 中的完整提示词，用于下面的材料。租房书桌宽 90 厘米，候选显示器 A 宽 94 厘米、B 宽 72 厘米。两款都在预算内，不能加支架。如何取舍？
```

检查时看这几点　先排除放不下的选项，再列还需核对的桌深、底座和接口。

### 逆向推演与激励检查

从失败条件和利益冲突检查一项决定。

[alchaincyf/munger-skill · 原文件](https://github.com/alchaincyf/munger-skill/blob/c2b7b9c590498aa7e22aba10a137319ed1e319db/SKILL.md) · [清单收录 · iwanderleo/everythingskill.net](https://github.com/iwanderleo/everythingskill.net/blob/30f489a81cb6e0b9527bb45be96a27924c5fe1f5/app/data/skills.json?plain=1#L352)

按上游说明加载 munger-perspective。说明奖励规则、谁能影响指标以及谁承担后果。先找出最容易取巧的做法，再用过去一周的记录试算修订后的指标。

```text
团队想按每周新收录工具数量奖励维护者。请先推演它怎样诱发重复收录，再设计两项能查证的纠偏指标。
```

检查时看这几点　解释行为和激励之间的关系，不能把模拟观察当作当事人真实观点。

### 用极端情境检查计划

识别单点依赖和损失不对称。

[alchaincyf/taleb-skill · 原文件](https://github.com/alchaincyf/taleb-skill/blob/6045c4d8ad1ea3a6e4b0872421c755c36782d1c8/SKILL.md) · [清单收录 · iwanderleo/everythingskill.net](https://github.com/iwanderleo/everythingskill.net/blob/30f489a81cb6e0b9527bb45be96a27924c5fe1f5/app/data/skills.json?plain=1#L421)

按上游说明加载 taleb-perspective。画出共用依赖和恢复时限，选一个会同时影响多个项目的事件。逐项检查备用方案能否脱离原服务独立运行。

```text
三个项目共用一家云服务，演示前可能断网一天。先分析哪些环节不可恢复，再给最低成本的备选方案。
```

检查时看这几点　区分短时延迟与不可逆损失，给出离线演练步骤，不编故障概率。
