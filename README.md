# AI Tools · 中文 AI 工具手册

从一段论文、一份客户反馈或一张数据表开始，找到能用的 Skill、提示词和工具。每个本地条目都有中文用法、可替换的案例和检查结果的方法。

**GitHub 版覆盖 20 个领域，包含 21 个 Codex Skill、72 条提示词和 221 个外部资源条目。** 部分外部条目也有本地副本。

[**在线搜索与复制**](https://labixiaoq.github.io/AI-tools/) · [逐项来源](SOURCES.md) · [GitHub 高星与推荐](POPULAR.md) · [下载 ZIP](https://github.com/labixiaoQ/AI-tools/archive/refs/heads/main.zip) · [10 个完整案例](WORKFLOWS.md) · [按领域找用法](library/README.md) · [更多原始出处](UPSTREAM.md) · [第三方许可](THIRD_PARTY.md)

每条卡片都能点「来源」回到原文。中文用法、试用任务和验收要点由本库编写。第三方原文、项目推荐与本库原创分别标注。

## 第一次使用

- **在 GitHub 上直接看**　打开 [10 个案例](WORKFLOWS.md)，挑一个和手头工作最接近的，把示例数据换成自己的。
- **在线使用**　打开 [AI Tools 网页](https://labixiaoq.github.io/AI-tools/)，按任务或关键词筛选，点「用法与案例」。提示词可以直接复制到聊天框。带 `$` 的 Codex 调用需要相应 Skill。
- **离线使用**　下载 ZIP，完整解压后双击 `index.html`。可以离线搜索「润色」「分镜」「SQL」或「教案」。GitHub 文件预览不运行网页。
- **在 Codex 里用**　打开解压后的根目录，保留隐藏的 `.agents` 文件夹。也可以先运行 `git clone https://github.com/labixiaoQ/AI-tools.git`，再打开 `AI-tools`。

试着在 Codex 里输入其中一条。

```text
$prioritize-features 这周有 5 人天。批量下载要 3 天，影响 15 个客户。链接到期功能要 4 天，是 2 个续约客户的要求。还缺哪些信息才能排期？
$lesson-plan-builder 给初中生上 40 分钟的概率课。只有硬币和白板。设计一次能暴露“连出三次正面后更容易出反面”误解的活动。
$scientific-writing 修改英文结果段 “Our method is consistently superior.” 数据是三个任务分别提高 4、下降 2、持平，单位为百分点。保留负结果。
```

| 想做什么 | 入口 | 怎么开始 |
|---|---|---|
| 直接用现有大模型 | [中文提示词](PROMPTS.md) | 复制一条并替换【】。标有“直接生图”“直接文生视频”“直接图生视频”的条目可以交给相应生成器。 |
| 选工具、看原始来源 | [外部资源清单](CATALOG.md) | 每项有类型、用途、上手建议、来源链接和查阅日期。 |
| 交给 Codex 反复执行 | [本地 Skill](.agents/skills/) | 先看[按类别整理的案例](library/README.md)，在本项目中调用。 |
| 补充资源 | [外部资源表](data/resources.tsv) · [本地技能表](data/skills.tsv) | 修改源文件并运行生成脚本。 |

## 先按任务选一条路线

下表是推荐的使用顺序。可以只取其中一步，具体功能与账号、地区、模型和所用客户端有关。

| 任务 | 从哪里开始 | 怎么验收 |
|---|---|---|
| [论文写作与润色](CATALOG.md#group-1) | 提供段落和结果表 → 用「英文润色与 LaTeX 保真」→ 用 paper-claim-edit 核对 | 数值、否定、引用键和结论强度不漂移 |
| [文献检索与综述](CATALOG.md#group-2) | Elicit 初筛 → ResearchRabbit 扩展 → Zotero 去重 → 相关工作证据矩阵 | 每个结论能追溯到原文，预算不同的结果分组 |
| [调研与资料整理](CATALOG.md#group-3) | 查官方说明和独立测评 → source-comparison → 列试用任务 | 版本、日期、数据范围和冲突都有记录 |
| [科研绘图与数据](CATALOG.md#group-4) | CSV + 字段说明 → Codex 写 Matplotlib 脚本 → 保存矢量图 | 从原数据复算两个点，图注说明样本量和误差 |
| [流程图与白板](CATALOG.md#group-5) | 「业务流程转 Mermaid」→ Mermaid Live Editor 预览 → 保留源文件 | 走通一次正常路径和一次异常路径 |
| [演示与 PPT](CATALOG.md#group-6) | figure-to-slides 编排内容 → Gamma 快速排版或 PptxGenJS 批量生成 | 检查图号、可编辑性、遮挡和总时长 |
| [图像生成与设计](CATALOG.md#group-7) | 从无字海报提示词开始 → 即梦或 Firefly 出底图 → 手动叠字 | 留白够用，素材有权使用，信息准确 |
| [视频与音频](CATALOG.md#group-8) | shot-continuity 拆镜 → 可灵试做单镜 → Remotion 编排字幕 | 镜头方向、道具和时长一致，精确文字后期添加 |
| [办公与 App 自动化](CATALOG.md#group-9) | 飞书妙记 → 「会议纪要转行动项」→ 人工确认后再接入工作流 | 明确责任人，重复输入不重复创建任务 |
| [学习与生活](CATALOG.md#group-10) | 笔记转 Anki、口语陪练、旅行备选、库存变菜单 | 抽查答案，核实开放时间、预算或库存 |
| [Codex 与 Agent](CATALOG.md#group-11) | 单次任务先用 Prompt，稳定后沉淀成 Skill，需要访问外部系统时再接入工具 | 用典型样例、缺失输入和冲突信息各测一次 |
| [产品与用户研究](CATALOG.md#group-12) | 合并同一客户的重复工单 → 分析需求 → 排优先级 | 数清独立客户，保留工单号 |
| [市场与内容运营](CATALOG.md#group-13) | 播客转章节笔记 → 改写成邮件简报 | 时间戳能定位，链接可打开 |
| [客户支持与销售](CATALOG.md#group-14) | 整理通话记录 → 起草回复 → 提炼知识库条目 | 区分用户原话和推测，核对承诺 |
| [求职与团队协作](CATALOG.md#group-15) | 拆解岗位要求 → 找到项目证据 → 模拟追问 | 简历里的数字都有来源 |
| [教学与课程设计](CATALOG.md#group-16) | lesson-plan-builder 设计活动 → quiz-generator 出题 | 每题对应一个目标，答案可解释 |
| [技术写作与本地化](CATALOG.md#group-17) | 试走安装流程 → 写快速开始 → 翻译 README | 命令和参数原样保留 |
| [数据工程与 SQL](CATALOG.md#group-18) | 确认表粒度和时区 → 写 SQL → 用小表核账 | 检查重复订单、退款和月底边界 |
| [游戏设计与开发](CATALOG.md#group-19) | 确定核心玩法 → 写最小原型 → 试玩 | 能完成一局，失败后可重开 |
| [旅行与日常规划](CATALOG.md#group-20) | 记录时间和交通约束 → 排行程 → 准备雨天备选 | 出发前核实营业时间与预约要求 |

## 在 Codex 中使用

1. 在 Codex 打开本工具库的根目录，保留隐藏的 `.agents` 文件夹。点击 [按类别查看全部用法与案例](library/README.md)，或用浏览器打开 [index.html](index.html)。
2. 点击「用法与案例」，复制 Codex 案例。将输入换成自己的材料。在 CLI 或 IDE 中也可以输入 `$` 选择技能。项目发现机制见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。
3. 先用不敏感的资料测试，对照验收要点检查结果。案例使用教学输入。费用、兼容性和真实任务效果取决于使用环境。制作文件、访问网页、生成图片视频等取决于当前可用工具。

五个原创工作流可直接用。例如在对话框里输入以下任意一行。

```text
$paper-claim-edit A 成功12/20，B 成功10/20，未检验。请修改“我们显著提升了10%”。
$source-comparison 甲称可离线编辑，乙只说支持导出。仅据上述材料，哪款更适合断网写作？
$figure-to-slides 写3分钟组会逐页稿。图1是流程，表2为10次试验成功6次，未设基线。
$shot-continuity 蓝色小球由左向右过桥，滚入纸盒。拆成12秒竖屏三个镜头。
$paired-run-audit 用自带 demo.csv 对比 A、B 两组，列出预算不一致和漏跑的样本。
```

## 这次补充了什么

[本轮新增](https://labixiaoq.github.io/AI-tools/?recent=1&sort=stars) 60 个外部项目、4 个可直接调用的 Skill 和 2 条原版提示词。打开 [万星项目](https://labixiaoq.github.io/AI-tools/?stars=10000) 或 [作者推荐](https://labixiaoq.github.io/AI-tools/?via=author)，可以继续按领域和关键词缩小范围。网页里的「本轮新增」可以和这些条件叠加。

- [查引文](.agents/skills/citation-verification/SKILL.md) 和 [改英文套话](.agents/skills/humanizer/SKILL.md) 可以分两步做。保留数字、负结果和样本限制。
- [grilling](.agents/skills/grilling/SKILL.md) 会分轮追问计划中的关键选择。[code-simplification](.agents/skills/code-simplification/SKILL.md) 适合简化已有实现。
- 论文写作提示词有[中文](patterns/academic-concise-zh/PROMPT.md)和[英文](patterns/academic-concise-en/PROMPT.md)两个原版。建议只用来删掉重复辩解，别把有实质意义的局限一起删掉。

公开版的 21 个 Skill 中有 5 个原创工作流，72 条提示词中有 57 条中文原创模板。其余 31 份第三方原文按各自的 MIT 许可收录，中文案例单独维护。[来源和许可](THIRD_PARTY.md) 可核对具体版本。其他材料请从[原始出处](UPSTREAM.md)访问。本轮只整理用法，不对效果排名。

## 用示例数据核对配对结果

项目自带一个不用模型也能运行的 [配对实验复核工具](.agents/skills/paired-run-audit/SKILL.md)。在项目根目录用 Python 3.9+ 运行下面两条命令，分别检查默认和异常计失败的结果。

```sh
python3 .agents/skills/paired-run-audit/scripts/audit.py .agents/skills/paired-run-audit/assets/demo.csv A B
python3 .agents/skills/paired-run-audit/scripts/audit.py .agents/skills/paired-run-audit/assets/demo.csv A B --count-errors-as-failures
```

[模拟样本](.agents/skills/paired-run-audit/assets/demo.csv) 中，默认只有两对计分，A 为 1/2，B 为 2/2。异常计失败后，两组都是 2/3。种子 104 预算不同，105 和 106 各缺一方，两种口径都不应把它们纳入配对分母。

## 维护基础内容

- [外部清单](data/resources.tsv) 用制表符分隔，按名称和网址去重。查看维护者原页后填写查阅日期。
- [原创提示词](PROMPTS.md) 按二级分类、三级标题组织。新增时在 [配套案例](data/local-cases.tsv) 添加同名记录。
- [原创技能](data/skills.tsv) 对应 `.agents/skills/<名称>/SKILL.md`。保留现有元数据格式，在表中填写示例和验收要点。
- [第三方原文清单](data/curated.json) 记录来源版本、文件摘要、用法和案例。更新原文时请同步检查许可和配套文件，更新 [署名表](THIRD_PARTY.md)。
- [GitHub 星标快照与推荐来源](data/github.json) 以仓库为单位。维护者登录 GitHub CLI 后，可运行 `python3 scripts/github_stats.py` 更新星标和归档状态，再重新生成页面。推荐记录需人工核实。普通浏览不请求 GitHub API。
- [本轮更新清单](data/latest.json) 用技能目录名、上游提示词编号、原创模板标题和外部条目名称标记新增内容。新一轮可替换此清单，历史条目仍可搜索。
- 生成器要求 Python 3.9 或更高版本，仅用标准库。修改数据后在根目录运行下面的命令。请直接修改源文件，生成的目录和页面会被覆盖。

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/build.py --pack
```

`AI-toolkit.zip` 为基础分享包，包含原创内容、随附许可的第三方原文、案例、外部索引和生成器。外部工具可能需要账号、授权或独立运行环境。请核对资料使用权限并在提交给模型前脱敏。
