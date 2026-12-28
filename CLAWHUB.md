# ClawHub 分领域选用手册

> 本文为历史调研档案，保留原始统计和试用记录。当前展示的条目见 [精选手册](CATALOG.md) 和 [工具导航](TOOLS.md)。

[优先试用](https://labixiaoq.github.io/AI-tools/?via=hubpick) · [精选专题](https://labixiaoq.github.io/AI-tools/?via=focus) · [读取原文](https://labixiaoq.github.io/AI-tools/?via=hubdirect) · [社区讨论](https://labixiaoq.github.io/AI-tools/?via=voices) · [案例验证](https://labixiaoq.github.io/AI-tools/?via=hubtests)

在仓库根目录打开 Codex，输入 `$clawhub-guide` 加技能名和任务。只想看看用法，可以在网页复制中文案例。没有项目技能时，让 Codex 直接读取下方链接里的本地文件。联网工具还需要服务、脚本和相应权限。

## 从哪里开始

- 修论文和课件时，先用 word-docx 核对编号与样式，用 powerpoint-pptx 查版面。后者帮助查出了下方 PPT 样例的页码问题。制作前后的检查比“是否成功导出”更有用。
- 做数据分析时，先用 excel-xlsx 保住标识列，再用 data-analysis 核对分母。示例中合并时 B 比 A 低 14 个百分点，同权时反而高 10 个百分点。
- 跨会话调研时，可先试 planning-with-files。要找旧结论再考虑 QMD。后者有本地索引依赖，也有人报告索引延迟。
- 需要公开网页搜索时，可看 Tavily。社区对结果精度有分歧。重要结论应回到原网页核对。

## 筛选口径与限制

2026 年 12 月 28 日按 [ClawHub 下载量接口](https://clawhub.ai/api/v1/skills?sort=downloads&limit=100) 连续读取 12 页，得到 1,191 个不同的作者与标识组合。依据任务覆盖、下载与收藏以及与现有库的差异，检查了 [72 个候选版本](data/clawhub-screen.tsv)的文件清单和扫描结果。按领域选择 26 个新条目，另为 10 个已有条目回查平台数据。共 14 个手册分类。不同作者的同名版本不合并，未覆盖全站。

优先试用的 10 项要求至少 3 万次下载、60 次平台收藏、有文件检查、数据复算或至少两处相关社区讨论，并有明确的试用目标。优先考虑依赖少、可用非敏感输入核对的任务。原脚本有已知缺陷的项目放在案例区。本次下载和收藏按技能累计，不能视作独立推荐人数。见 [API 说明](https://github.com/openclaw/clawhub/blob/main/docs/http-api.md)。

14 项附 32 条社区引用，涉及同一项目、工具或工作方法，也保留反例。未确认帖子使用的具体版本。ClawTrust 页面为模型评价，单独列出。社区讨论和模型评论均不能证明当前版本的增益。没有社区证据的条目只按下载和场景列为备选。

18 份新原文按 MIT-0 版本记录归档，额外附带的许可按原文件保留。逐一比对压缩包元数据与版本清单及包内每个声明文件的 SHA-256。8 项未在版本清单找到明确许可，只提供链接与本站案例。网站分发入口及部分配套说明，未将可执行脚本、钩子或密钥装进项目技能目录。版本状态为 clean 的条目仍可能带警告。详见 [记录](data/openclaw.json) 和 [许可](THIRD_PARTY.md#clawhub)。

## 验证记录

验证均使用教学输入。仅 pptx-generator 运行了上游程序，在限制网络和写入范围的临时目录执行未经修改的生成脚本。其余为按原文方法做的样例检查、渲染或独立复算。没有进行模型对照实验。这里的“通过”只限具体检查条件。

- **word-docx · 文档检查**　按原文的最小修改原则编辑并解包。18 个文件中只有 document.xml 改变，差异仅为 20 改成 12。没有用 Word 客户端检查分页。 [before.docx](reports/clawhub/before.docx) · [after.docx](reports/clawhub/after.docx)
- **excel-xlsx · 工作簿检查**　保存后重新打开，两个编号均为文本。折扣引用为 $H$1，两行公式各指向本行。独立验算得到 35.82、94.50，未在 Excel 客户端触发重算。 [orders.xlsx](reports/clawhub/orders.xlsx)
- **powerpoint-pptx · 版面检查**　按说明核对对象边界，发现四个页码都在画布外。两组图表数值与内嵌工作簿一致。关闭页码后未再检出越界对象。未检查字体替换。 [sample.pptx](reports/clawhub/sample.pptx) · [fixed.pptx](reports/clawhub/fixed.pptx)
- **data-analysis · 数据复算**　按渠道先核对分母，再算汇总和等权平均。B 相对 A 从低 14 个百分点变成高 10 个百分点。需要统一渠道构成后再决定是否扩大试点。 [slides.json](reports/clawhub/slides.json) · [fixed.pptx](reports/clawhub/fixed.pptx)
- **pptx-generator · 原脚本实跑**　在无网络的隔离目录运行原版脚本两次。每次生成 4 页，原生表和可编辑图表正确。页码纵坐标误用页宽，默认设置下 4 个页码全部越界。关闭页码、页脚留空后越界数为 0。尚未验证不同字体下的遮挡。 [slides.json](reports/clawhub/slides.json) · [sample.pptx](reports/clawhub/sample.pptx) · [no-numbers.json](reports/clawhub/no-numbers.json) · [fixed.pptx](reports/clawhub/fixed.pptx)
- **mermaid-diagrams · 示例渲染**　根据原版流程图语法编写中文案例，使用 Mermaid 11.12.0 在 Chrome 渲染，检查到 7 个节点和 8 条边。超时返回查状态，计次逻辑要求同一业务键唯一。未运行实际队列。 [queue.mmd](reports/clawhub/queue.mmd) · [queue.png](reports/clawhub/queue.png)
- **caldav-calendar · 时间复算**　用 Python zoneinfo 读取柏林和上海时区，同一当地时间在两周分别换算为北京时间 16 点、15 点。未连接日历。
- **remotion-best-practices · 时间线复算**　按 24 FPS 计算三段起点 0、48、216，结束边界为 288。仅核对帧数，未启动 Remotion。
- **automation-workflows · 工时复算**　5 周共节省 300 分钟，扣掉开发的 360 分钟还差 60 分钟。未接入自动化平台。
- **travel-manager · 时间复算**　两车间隔 75 分钟。扣掉两端各 15 分钟，只剩 45 分钟转场，通常有 10 分钟余量，拥堵时差 10 分钟。未查实时交通。

## 论文写作与润色

### 核对英文论文中的结论与引用 · academic-writing

[ClawHub · @teamolab · 1.0.0](https://clawhub.ai/teamolab/skills/academic-writing) · 下载 12,782 · 收藏 16 · [版本清单](https://clawhub.ai/api/v1/skills/academic-writing/versions/1.0.0?ownerHandle=teamolab) · clean（有警告） · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/teamolab/academic-writing)

原文含特定输出标签和编号式引用，先确认目标期刊格式。只使用已提供的文献。

> 两组独立试验里准确率分别提高 2 个百分点和下降 1 个百分点，没做显著性检验。改写 “Our method consistently and significantly outperforms all baselines.” 并列出需要补的证据。

验收时检查　分别报告方向，不写普遍领先或显著。没有题录时不添加参考文献。

## 调研与资料整理

### 用 Tavily 查证版本变化 · openclaw-tavily-search

[ClawHub · @jacky1n7 · 0.2.1](https://clawhub.ai/jacky1n7/skills/openclaw-tavily-search) · 下载 113,023 · 收藏 269 · [版本清单](https://clawhub.ai/api/v1/skills/openclaw-tavily-search/versions/0.2.1?ownerHandle=jacky1n7) · clean（有警告） · [本地原文](packs/openclaw/hub/openclaw-tavily-search/SKILL.md)

此包来自 jacky1n7，在线检索需 Tavily 密钥和 Python 脚本。只提交可公开的关键词。

> $clawhub-guide openclaw-tavily-search 调查一个开源项目何时开始支持离线导出。先写两个查询，再用发布说明和实际文档交叉核对。列出有证据的首个版本和检索盲区。

验收时检查　区分计划、合并和发布。无法访问网络时保留查询式，不能断言首发版本。

[工具体验](https://www.reddit.com/r/openclaw/comments/1rqfeqx)　有用户反馈 Tavily 的免费方案能满足日常查找。

[工具推荐](https://www.reddit.com/r/openclaw/comments/1qtmhb0)　在替代搜索服务的讨论中，有读者推荐 Tavily。

[使用局限](https://www.reddit.com/r/openclaw/comments/1s8ztah)　一位使用 Tavily 和 Firecrawl 的用户觉得结果过于笼统。

### 把异构资料转成 Markdown · markdown-converter

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/markdown-converter) · 下载 51,682 · 收藏 189 · [版本清单](https://clawhub.ai/api/v1/skills/markdown-converter/versions/1.0.0?ownerHandle=steipete) · clean（有警告） · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/steipete/markdown-converter)

实际转换依赖 MarkItDown 等工具。提取文字后要核对表格、脚注和阅读顺序。

> 一份双栏 PDF、一个含合并单元格的表和一份含备注的幻灯片，要合并到知识库。设计抽检清单，保留页码、工作表和幻灯片号。

验收时检查　重点核对双栏串行、合并表头和备注丢失，不把纯文本当作原版排版。

### 在多个搜索服务间分配查询 · web-search-plus

[ClawHub · @robbyczgw-cla · 5.0.1](https://clawhub.ai/robbyczgw-cla/skills/web-search-plus) · 下载 25,509 · 收藏 99 · [版本清单](https://clawhub.ai/api/v1/skills/web-search-plus/versions/5.0.1?ownerHandle=robbyczgw-cla) · clean（有警告） · [本地原文](packs/openclaw/hub/web-search-plus/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/robbyczgw-cla/web-search-plus)

按查询类型选择提供商，留意服务费、结果缓存和第三方数据流向。

> $clawhub-guide web-search-plus 要判断某工具是否适合作论文检索。分别设计官方 API 查询、寻找相似论文和查用户反例的检索路径。若一个服务失效，怎样保留可复核记录？

验收时检查　列出服务选择理由、回退条件、去重规则和查阅日期，避免把同一转载算两次。

### 把公开网页整理成可读资料 · jina-reader

[ClawHub · @ericsantos · 0.0.2](https://clawhub.ai/ericsantos/skills/jina-reader) · 下载 11,351 · 收藏 5 · [版本清单](https://clawhub.ai/api/v1/skills/jina-reader/versions/0.0.2?ownerHandle=ericsantos) · clean（有警告） · [本地原文](packs/openclaw/hub/jina-reader/SKILL.md)

Jina Reader 会把网址提交到外部服务。只用于公开、允许读取的页面。

> $clawhub-guide jina-reader 分别读取项目的旧版与新版公开文档。只比较导出格式，排除导航、重复页脚与示例中的旧参数，给每项差异附小节名。

验收时检查　给出原始网页位置。动态表格未读取时标明缺失，不能据此断言功能删除。

## 科研绘图与数据

### 识别汇总数据里的反转 · data-analysis

[ClawHub · @ivangdavila · 1.0.2](https://clawhub.ai/ivangdavila/skills/data-analysis) · 下载 45,193 · 收藏 130 · [版本清单](https://clawhub.ai/api/v1/skills/data-analysis/versions/1.0.2?ownerHandle=ivangdavila) · clean · [本地原文](packs/openclaw/hub/data-analysis/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/ivangdavila/data-analysis)

先写决策问题、分母与分组，再比较汇总率和相同权重下的结果。

> $clawhub-guide data-analysis A 组自然渠道留存 80/100、活动渠道 20/100。B 组分别为 18/20 和 54/180。应该停掉 B 吗？同时算合并率、分层率、渠道等权率，解释差异。

验收时检查　直接汇总 A 50%、B 36%，两渠道等权 A 50%、B 60%。需确认目标人群和分配方式，不能直接归因。

## 流程图与白板

### 画出带重试与去重的流程图 · mermaid-diagrams

[ClawHub · @wpank · 0.1.0](https://clawhub.ai/wpank/skills/mermaid-diagrams) · 下载 7,949 · 收藏 5 · [版本清单](https://clawhub.ai/api/v1/skills/mermaid-diagrams/versions/0.1.0?ownerHandle=wpank) · clean（有警告） · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/wpank/mermaid-diagrams)

适合用 Mermaid 表达流程、时序和实体关系。先确认查看器支持目标语法。

> 作业入队后写入数据库，超时允许再试两次。画一张含去重键、已完成分支和人工复核出口的流程图，避免重复入账。

验收时检查　最多三次尝试，重试前查询持久状态。明确写入成功但回执丢失时的路径。

[方法建议](https://www.reddit.com/r/ClaudeCode/comments/1whord5/how_i_use_mermaid_diagrams_to_review_claude_codes/)　讨论建议保留可修改的 Mermaid 源码，并另外交付便于查看的图。

[方法建议](https://www.reddit.com/r/ClaudeAI/comments/1t8aecu)　有读者建议在流程图任务里明确指定 Mermaid。

## 演示与 PPT

### 核对 PPT 模板与可编辑图表 · powerpoint-pptx

[ClawHub · @ivangdavila · 1.0.1](https://clawhub.ai/ivangdavila/skills/powerpoint-pptx) · 下载 59,442 · 收藏 146 · [版本清单](https://clawhub.ai/api/v1/skills/powerpoint-pptx/versions/1.0.1?ownerHandle=ivangdavila) · clean（有警告） · [本地原文](packs/openclaw/hub/powerpoint-pptx/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/ivangdavila/powerpoint-pptx)

先列出母版、占位符、图表数据、备注，再分别检查内容和版面。

> $clawhub-guide powerpoint-pptx 检查样例 sample.pptx 的四页。定位越出画布的对象，核对第 3 页两组柱状图与第 2 页人数表是否一致，能否改数据？先出问题单。

验收时检查　四个页码越界。图表为原生对象，嵌入数据为 A 80、20 和 B 90、30。结构检查无法证明视觉质量。

### 从 JSON 生成可编辑 PPT · pptx-generator

[ClawHub · @tobewin · 2.0.3](https://clawhub.ai/tobewin/skills/pptx-generator) · 下载 12,639 · 收藏 3 · [版本清单](https://clawhub.ai/api/v1/skills/pptx-generator/versions/2.0.3?ownerHandle=tobewin) · clean（有警告） · [本地原文](packs/openclaw/hub/pptx-generator/SKILL.md)

上游脚本需要 Python 和 python-pptx。包版本 2.0.3，说明头部仍写 2.0.0。默认页码有越界问题。

> $clawhub-guide pptx-generator 把双渠道留存案例做成四页演示，依次放封面、人数表、两组可编辑柱状图和决策建议。使用 no-numbers.json，检查每页对象边界和图表工作簿。

验收时检查　四页内容齐全，关闭页码并留空页脚。数据系列和表格一致，交付前还需检查中文字体及遮挡。

## 图像生成与设计

### 检查图片导出是否丢信息 · image

[ClawHub · @ivangdavila · 1.0.4](https://clawhub.ai/ivangdavila/skills/image) · 下载 24,185 · 收藏 30 · [版本清单](https://clawhub.ai/api/v1/skills/image/versions/1.0.4?ownerHandle=ivangdavila) · clean（有警告） · [本地原文](packs/openclaw/hub/image/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/ivangdavila/image)

根据交付场景确认格式、像素尺寸、透明通道和需保留的署名。

> $clawhub-guide image 有一张 2400×1600 的透明流程图，要同时放在深色网页、浅色讲义和投稿附件里。列出导出方案及最容易漏掉的三项检查。

验收时检查　保留母版，确认不同背景下的文字对比、透明度和缩放清晰度。先看投稿指南再定格式。

## 视频与音频

### 本地录音转写 · openai-whisper

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/openai-whisper) · 下载 92,570 · 收藏 345 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/openai-whisper/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/openai-whisper/SKILL.md)

Whisper CLI、FFmpeg 和本地模型文件。仅处理有权使用的录音。

> $clawhub-guide openai-whisper 将我提供的中英混合组会录音转成带时间的 SRT，保留 Habitat、Crafter 两个术语。听不清的模型名标待核，不猜。

验收时检查　抽查开头、中间、结尾的时间对齐。无音频时不能声称已转写。

[工具推荐](https://www.reddit.com/r/openclaw/comments/1t6it0y)　评论提到内置的 openai-whisper，建议短语音先试本地转写。

[工具体验](https://www.reddit.com/r/openclaw/comments/1rdtkc6)　一位用户把本地 Whisper 和 Telegram 语音消息结合。

[部署记录](https://www.reddit.com/r/openclaw/comments/1rovlhj/3_weeks_with_openclaw_on_a_8_year_old_raspberry/)　树莓派用户记录了本地 Whisper 的配置负担。

### 核对 Remotion 动画时间线 · remotion-best-practices

[ClawHub · @am-will · 1.0.0](https://clawhub.ai/am-will/skills/remotion-best-practices) · 下载 34,347 · 收藏 13 · [版本清单](https://clawhub.ai/api/v1/skills/remotion-best-practices/versions/1.0.0?ownerHandle=am-will) · clean（有警告）

依赖 React 与 Remotion 项目。先确定帧率和片段边界，检查关键帧后再渲染。

> 24 FPS 的无声流程演示共 12 秒。开场 2 秒、步骤展示 7 秒、结尾 3 秒。列出每段的起始帧、持续帧数和交界处抽查帧。

验收时检查　总计 288 帧，起点为 0、48、216。最后有效帧是 287，不能多渲染一帧。

[同类体验](https://www.reddit.com/r/ClaudeCode/comments/1qm976d)　作者试用 Remotion 官方技能后展示了作品，对成片满意。

[使用局限](https://www.reddit.com/r/ClaudeCode/comments/1qkmh4z)　另一位用户认为仅安装官方技能仍达不到预期，需要更明确的提示。

## 办公与 App 自动化

### Google 邮件、日程与云盘 · gog

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/gog) · 下载 202,919 · 收藏 964 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/gog/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/gog/SKILL.md)

gog CLI 和 Google 授权。只开放当前任务所需的数据。

> $clawhub-guide gog 只读核对明天下午的组会。邀请写 15:00，最新邮件提议 16:00 但没人确认。列出当前有效时间、冲突与待确认项，不发信、不改日历。

验收时检查　15:00 是有效安排，16:00 仍为提议。保留两处记录的来源。

[工具体验](https://www.reddit.com/r/openclaw/comments/1saaykr)　有用户描述用只读 Gmail 授权限制 gog 的访问范围。

[部署记录](https://www.reddit.com/r/openclaw/comments/1rovlhj/3_weeks_with_openclaw_on_a_8_year_old_raspberry/)　树莓派用户列出了实际安装的 gog 等工具，并提到配置负担。

[使用局限](https://www.reddit.com/r/openclaw/comments/1udruwk)　升级后有用户遇到邮件、日历无法访问的问题。

### 按页修改 PDF · nano-pdf

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/nano-pdf) · 下载 125,199 · 收藏 273 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/nano-pdf/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/nano-pdf/SKILL.md)

nano-pdf CLI。先在副本核对阅读器页码和纸面页码。

> $clawhub-guide nano-pdf 封面不编号，阅读器第 4 页印着第 3 页。仅将该页页脚的“初稿”换为“讨论稿”。先给定位与回查步骤，不覆盖原文件。

验收时检查　确认工具页码基准，核对相邻页未改、正文没有重排。

### Notion 项目数据库复核 · notion

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/notion) · 下载 107,653 · 收藏 276 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/notion/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/notion/SKILL.md)

需要 Notion 集成及明确共享的页面。先取字段定义。

> $clawhub-guide notion 检查项目表里的矛盾记录。甲状态为完成但验收人空白，乙仍在进行且截止日已过。给两条核对建议，不自行改状态。

验收时检查　缺少验收人与超期分开处理，不把空字段填成具体人名。

[部署记录](https://www.reddit.com/r/openclaw/comments/1rovlhj/3_weeks_with_openclaw_on_a_8_year_old_raspberry/)　用户在树莓派上配置了 Notion 等技能，没有单独衡量 Notion 的收益。

### 保留 Word 修订和编号 · word-docx

[ClawHub · @ivangdavila · 1.0.2](https://clawhub.ai/ivangdavila/skills/word-docx) · 下载 99,371 · 收藏 355 · [版本清单](https://clawhub.ai/api/v1/skills/word-docx/versions/1.0.2?ownerHandle=ivangdavila) · clean · [本地原文](packs/openclaw/hub/word-docx/SKILL.md)

修改前检查样式、分节和修订。示例文件见下方验证记录。

> $clawhub-guide word-docx 把 before.docx 中“回访20人”改成“回访12人”。数字保持加粗，第二项继续编号，表格和页眉必须保留。另存副本。

验收时检查　对比解包后的 XML，除数字外不应出现无关改写。另在 Word 中检查页眉与编号。

### 防止 Excel 吞掉编号和公式 · excel-xlsx

[ClawHub · @ivangdavila · 1.0.2](https://clawhub.ai/ivangdavila/skills/excel-xlsx) · 下载 86,730 · 收藏 299 · [版本清单](https://clawhub.ai/api/v1/skills/excel-xlsx/versions/1.0.2?ownerHandle=ivangdavila) · clean · [本地原文](packs/openclaw/hub/excel-xlsx/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/ivangdavila/excel-xlsx)

导入前把标识列设为文本，统一折扣使用绝对引用。

> $clawhub-guide excel-xlsx 订单号 000127 和 123456789012345678 分别买 2 件 19.9 元商品和 3 件 35 元商品。H1 放 10% 折扣率，给出可下拉的折后金额公式，保留两位小数。

验收时检查　编号完整，折后 35.82 和 94.50。调折扣率后两行都要更新，区分公式和缓存值。

### 选出值得自动化的重复任务 · automation-workflows

[ClawHub · @jk-0001 · 0.1.0](https://clawhub.ai/jk-0001/skills/automation-workflows) · 下载 85,257 · 收藏 317 · [版本清单](https://clawhub.ai/api/v1/skills/automation-workflows/versions/0.1.0?ownerHandle=jk-0001) · clean（有警告） · [ClawTrust 模型评价 v0.1.0](https://www.clawtrust.net/skills/jk-0001/automation-workflows)

先算频次、维护工时和人工复核成本，画出异常路径。

> 每周手工合并 5 张表要 90 分钟。自动化要做 6 小时，每周复核 15 分钟、维护 15 分钟。剩余项目期 5 周，值得做吗？

验收时检查　每周净省 60 分钟，6 周才抵消开发投入。5 周内仍多花 1 小时，另列质量因素。

### 检查 CalDAV 跨设备日历 · caldav-calendar

[ClawHub · @asleep123 · 1.0.1](https://clawhub.ai/asleep123/skills/caldav-calendar) · 下载 35,277 · 收藏 249 · [版本清单](https://clawhub.ai/api/v1/skills/caldav-calendar/versions/1.0.1?ownerHandle=asleep123) · clean（有警告） · [ClawTrust 模型评价 v1.0.1](https://www.clawtrust.net/skills/asleep123/caldav-calendar)

原版面向 Linux 的 vdirsyncer 与 khal。先核对本地只读导出，避免双向同步写入。

> 柏林同事安排每周一当地 9 点开会，跨夏令时变化。北京参会人的提醒仍固定为 16 点。请检查 2026 年 3 月 23 日和 30 日。

验收时检查　柏林 9 点分别对应北京 16 点和 15 点。保留 IANA 时区和系列规则。

[相关讨论](https://www.reddit.com/r/openclaw/comments/1t6jrh2)　在不用 Google 的日历方案讨论中，读者建议配合自托管 CalDAV 服务。

[相关讨论](https://www.reddit.com/r/openclawsetup/comments/1rw73j3)　评论讨论了通过 CalDAV 接入 iCloud 的选择。

### 本地 OCR 后复核数字 · ocr-local

[ClawHub · @shaw555 · 1.0.0](https://clawhub.ai/shaw555/skills/ocr-local) · 下载 21,298 · 收藏 20 · [版本清单](https://clawhub.ai/api/v1/skills/ocr-local/versions/1.0.0?ownerHandle=shaw555) · clean（有警告） · [本地原文](packs/openclaw/hub/ocr-local/SKILL.md)

原包使用 Node 和 Tesseract.js。首次可能下载语言模型，确认离线要求后再处理材料。

> $clawhub-guide ocr-local 有一张英文收据，票号 A0O1，单价 18.90，数量 2，合计 37.80。给出 OCR 后如何复查 O 和 0、金额及小数点的步骤。

验收时检查　票号疑似混淆的字符回原图确认。金额校验不能证明票号正确。

## 学习与生活

### Obsidian 昨日笔记回顾 · obsidian

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/obsidian) · 下载 115,362 · 收藏 471 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/obsidian/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/obsidian/SKILL.md)

本地 Markdown 仓库与 obsidian-cli。先限定要读取的目录。

> $clawhub-guide obsidian 只查研究笔记里的昨日记录。实验页写“等复跑”，日报写“已完成配置”。列出已完成、待确认和今天第一步，保留文件名，不回写。

验收时检查　不能把配置完成写成复跑已完成，结论能定位到原笔记。

[方法案例](https://www.reddit.com/r/openclaw/comments/1rnyvx3/what_are_you_guys_actually_using_openclaw_for/)　通过 Git 记录而非文件名回顾昨日修改的笔记。

[方法建议](https://www.reddit.com/r/openclaw/comments/1vdj4rg/interested_in_using_openclaw_and_trying_it_out/)　建议先把零散笔记集中起来，随后归档、合并和补链接。

### 在本地笔记里找旧结论 · qmd

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/qmd) · 下载 37,943 · 收藏 111 · [版本清单](https://clawhub.ai/api/v1/skills/qmd/versions/1.0.0?ownerHandle=steipete) · clean（有警告）

QMD 需要本地集合和索引。可比较关键词查询、向量检索和重排结果。

> 我记得“实验遇到超时要计失败”，笔记里可能只写了 timeout。给出精确和语义查询，并检查后续会议是否推翻旧决定。

验收时检查　列原文路径、最后更新时间和修改依据，未建索引时说明无法判断是否完整。

[工具体验](https://www.reddit.com/r/openclaw/comments/1rz7evf)　用户切换到 QMD，让过去的笔记可按含义检索。

[工具推荐](https://www.reddit.com/r/openclaw/comments/1srd1xo)　推荐用 QMD 跨工具复用本地语义检索。

[使用局限](https://www.reddit.com/r/openclaw/comments/1ubar8p)　用户分享了索引延迟和多个搜索工具难以选用的问题。

### 核对家庭自动化的触发条件 · homeassistant-skill

[ClawHub · @anotb · 2.2.0](https://clawhub.ai/anotb/skills/homeassistant-skill) · 下载 33,867 · 收藏 16 · [版本清单](https://clawhub.ai/api/v1/skills/homeassistant-skill/versions/2.2.0?ownerHandle=anotb) · clean（有警告） · [本地原文](packs/openclaw/hub/homeassistant-skill/SKILL.md)

接入实体需要 Home Assistant 与授权。案例只使用模拟数据，无需连接设备。

> $clawhub-guide homeassistant-skill 客厅占用传感器暂时显示 unavailable，自动化约定连续空置十分钟才关灯。设计三种状态下的处理流程和只读检查方案。

验收时检查　不可用与无人分开，核对计时重置条件。不能下发设备控制指令。

## Codex 与 Agent

### 自我改进与纠错记录 · self-improving-agent

[ClawHub · @pskoett · 4.0.5](https://clawhub.ai/pskoett/skills/self-improving-agent) · 下载 501,592 · 收藏 4,030 · [版本清单](https://clawhub.ai/api/v1/skills/self-improving-agent/versions/4.0.5?ownerHandle=pskoett) · clean（有警告） · [本地原文](packs/openclaw/hub/self-improving-agent/SKILL.md)

只为当前任务起草经验条目。原文件针对 OpenClaw，持久化学习取决于后续读取和维护。

> $clawhub-guide self-improving-agent 我纠正过两次：这里的“成功率”分母要包含超时。把这次纠正写成一条项目规则草稿，附一个反例和复核办法。不要写入全局记忆。

验收时检查　10 次中 6 成功、2 失败、2 超时，应得 60%。注明适用项目，不能宣称模型已经永久学会。

[使用局限](https://www.reddit.com/r/openclaw/comments/1sr46bu)　有用户因新旧项目规则混杂及清理成本弃用。

[使用局限](https://www.reddit.com/r/openclaw/comments/1srbaa5)　另有用户发现助手在后续任务里忘了使用技能。

### 安装前审阅技能 · skill-vetter

[ClawHub · @spclaudehome · 1.0.0](https://clawhub.ai/spclaudehome/skills/skill-vetter) · 下载 288,831 · 收藏 1,321 · [版本清单](https://clawhub.ai/api/v1/skills/skill-vetter/versions/1.0.0?ownerHandle=spclaudehome) · clean（有警告）

对照技能说明、依赖和声明的权限做人工复核，不运行待审脚本。

> 一个“本地摘要”插件要求读整块云盘和发送邮件。列出与任务不相称的权限、需要向作者确认的理由以及离线替代方案。

验收时检查　权限范围和数据去向分别说明，不能把清单打勾当作安全认证。

[同名推荐](https://www.reddit.com/r/openclaw/comments/1rsgj9l)　评论建议用 skill-vetter 辅助初筛，同时讨论了人工阅读的重要性。

[使用记录](https://www.reddit.com/r/openclaw/comments/1ruwd4g)　帖子中记录了读取入口文件的次数，这个指标不能证明检查有效。

### GitHub 合并前检查 · github

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/github) · 下载 209,344 · 收藏 679 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/github/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/github/SKILL.md)

gh CLI 和相应仓库的读取权限。

> $clawhub-guide github 检查我指定的 PR。单元测试通过，文档检查失败，另一个检查仍在排队。按状态列出要处理的项目和链接，不合并、不评论。

验收时检查　区分失败、排队和未运行，不能把单元测试通过等同于全部就绪。

[依赖说明](https://github.com/xiaodongxier/iTools/issues/65)　中文教程提到 GitHub 技能要求本地能找到 gh。

[使用局限](https://www.reddit.com/r/openclaw/comments/1rii40p)　命令行认证成功后，代理仍可能没有执行环境。

### 主动助手与任务恢复 · proactive-agent

[ClawHub · @halthelobster · 3.1.0](https://clawhub.ai/halthelobster/skills/proactive-agent) · 下载 183,068 · 收藏 837 · [版本清单](https://clawhub.ai/api/v1/skills/proactive-agent/versions/3.1.0?ownerHandle=halthelobster) · suspicious（有警告）

先设计检查清单，明确哪些动作要等人确认。不要直接启用常驻任务。

> 我每周五交项目小结。周四晚若未收到两组实验结果，给一个主动提醒草案和恢复工作所需的最少上下文。只做一次演练。

验收时检查　能区分没收到与实验失败，不能代发消息或创建定时任务。

[同名推荐](https://www.reddit.com/r/OpenClawCentral/comments/1qxn7v6)　清单将 Proactive Agent 列为主动提出改进建议的候选。

[同名推荐](https://www.chinapmcc.com/2026/03/08/AI%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD/%E4%B8%8D%E7%94%A8%E6%87%82%E4%BB%A3%E7%A0%81%21OpenClaw%E6%96%B0%E6%89%8B%E5%BF%85%E8%A3%85%E7%9A%8410%E4%B8%AASkills%F0%9F%A6%9E/index.html)　中文社区清单介绍了主动规划用法。

### 跨会话继续复杂任务 · planning-with-files

[ClawHub · @othmanadi · 3.37.0](https://clawhub.ai/othmanadi/skills/planning-with-files) · 下载 49,378 · 收藏 66 · [版本清单](https://clawhub.ai/api/v1/skills/planning-with-files/versions/3.37.0?ownerHandle=othmanadi) · clean（有警告） · [本地原文](packs/openclaw/hub/planning-with-files/SKILL.md)

把任务范围、事实与进度分开保存。只借鉴文件结构，按需使用项目内文件，不启用钩子。

> $clawhub-guide planning-with-files 60 篇论文已去重 8 篇，剩余 52 篇里已筛 30 篇，其中 9 篇待全文。刚收到新限制“只收 2024 年以后”。给出计划、发现、进度三份交接草稿，让新会话能从正确位置继续。

验收时检查　22 篇未初筛，9 篇属于已筛集合。旧结果先按时间条件复核，未确认年份的单列。

[项目推荐](https://www.reddit.com/r/ClaudeCode/comments/1yagwwj/10_claude_code_skills_and_repos_i_keep_coming/)　在日常工具清单中点名 OthmanAdi 项目，长对话用 Markdown 留下计划与进度。

[项目案例](https://developer.aliyun.com/article/1720665)　文章演示公众号模板生成器如何先厘清已有资源、范围与开发顺序。

[项目推荐](https://cloud.tencent.com/developer/article/2702237?policyId=1004)　中文实战文章把文件计划与记忆管理放在一起讨论。

### 检查网页在小屏幕上的交互 · frontend-design-pro

[ClawHub · @antonia-sz · 1.0.0](https://clawhub.ai/antonia-sz/skills/frontend-design-pro) · 下载 10,894 · 收藏 13 · [版本清单](https://clawhub.ai/api/v1/skills/frontend-design-pro/versions/1.0.0?ownerHandle=antonia-sz) · clean（有警告） · [本地原文](packs/openclaw/hub/frontend-design-pro/SKILL.md)

从信息层级、键盘操作和小屏布局入手，附上可复现的问题。

> $clawhub-guide frontend-design-pro 审核工具库的搜索页。手机宽 390 像素，用户只想找能复制原文的 PPT 工具。走一次搜索、筛选、打开详情、关闭和清空，列出最妨碍操作的地方。

验收时检查　记录视口、操作和可见结果。未打开页面时只给检查方案，禁止虚构测试通过。

## 产品与用户研究

### 从试用意向估计真实需求 · market-research

[ClawHub · @ivangdavila · 1.0.1](https://clawhub.ai/ivangdavila/skills/market-research) · 下载 28,317 · 收藏 99 · [版本清单](https://clawhub.ai/api/v1/skills/market-research/versions/1.0.1?ownerHandle=ivangdavila) · clean · [本地原文](packs/openclaw/hub/market-research/SKILL.md) · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/ivangdavila/market-research)

先明确是否值得扩大试点，区分可触达人数、实际行为和未验证假设。

> $clawhub-guide market-research 校园工具面对 2 万学生，合作院系可触达 3000 人。120 人参加演示，48 人表示愿买，6 人真的付费。估算已观察转化率和试点上限，提出下一次验证方法。

验收时检查　明确 6/120 和 6/48 的不同含义，后者需要确认付费者来自意向组。不可直接套用到全校。

## 求职与团队协作

### 把开发记录写成周报 · smart-weekly-report

[ClawHub · @wscats · 1.1.3](https://clawhub.ai/wscats/skills/smart-weekly-report) · 下载 23,614 · 收藏 19 · [版本清单](https://clawhub.ai/api/v1/skills/smart-weekly-report/versions/1.1.3?ownerHandle=wscats) · clean（有警告） · [本地原文](packs/openclaw/hub/smart-weekly-report/SKILL.md)

用脱敏日志，按职责提取已完成、阻塞与下周动作。

> $clawhub-guide smart-weekly-report 我是后端工程师。周一合并检索接口，周三发现误召回，周四回滚。修复分支过了 12 个单测，灰度要等周二。把这段写成给产品负责人的简短周报。

验收时检查　明确线上仍是旧版、单测通过和灰度待办，不虚构影响人数。

### 逐题模拟岗位面试 · interview-simulator

[ClawHub · @wscats · 1.0.0](https://clawhub.ai/wscats/skills/interview-simulator) · 下载 22,688 · 收藏 23 · [版本清单](https://clawhub.ai/api/v1/skills/interview-simulator/versions/1.0.0?ownerHandle=wscats) · clean（有警告） · [本地原文](packs/openclaw/hub/interview-simulator/SKILL.md)

只给目标岗位、经验层级和匿名项目背景。每轮答完再追问。

> $clawhub-guide interview-simulator 面试数据产品经理。我在简历上写“优化后次日留存提高 12%”。先问我一个核实指标的问题，等我回答后再按证据深挖。

验收时检查　首轮只问一个问题，追问应区分相对提升和百分点，并检查样本分配。

### 用岗位要求核对简历 · resume-assistant

[ClawHub · @wscats · 1.0.6](https://clawhub.ai/wscats/skills/resume-assistant) · 下载 22,429 · 收藏 17 · [版本清单](https://clawhub.ai/api/v1/skills/resume-assistant/versions/1.0.6?ownerHandle=wscats) · clean（有警告） · [本地原文](packs/openclaw/hub/resume-assistant/SKILL.md)

把招聘要求和实际证据分开，优先使用脱敏文字。

> $clawhub-guide resume-assistant 岗位要求独立维护数据管道。我只参与过清洗脚本维护，修过 3 次失败任务，未负责上线。改写一条经历，再列两条需要我补证据的地方。

验收时检查　保留参与范围、数字和上线责任边界，不能改成独立搭建或虚构收益。

## 技术写作与本地化

### 中文通知与会议材料校对 · chinese-official-writing

[ClawHub · @gongyu0918-debug · 2.5.9](https://clawhub.ai/gongyu0918-debug/skills/chinese-official-writing) · 下载 15,156 · 收藏 1 · [版本清单](https://clawhub.ai/api/v1/skills/chinese-official-writing/versions/2.5.9?ownerHandle=gongyu0918-debug) · clean（有警告） · [本地原文](packs/openclaw/hub/chinese-official-writing/SKILL.md)

正式发文前核对主体、事项权限和未确认字段。文种或单位模板由使用者确定。

> $clawhub-guide chinese-official-writing 学院拟下周组织科研数据培训。讲师已定，时间和教室待定。起草一份给课题组负责人的预通知，请各组先统计人数，别发出去。

验收时检查　未定的时间地点分开标明，不能编发文字号、截止时间或落款日期。

## 旅行与日常规划

### 按时间段看天气 · weather

[ClawHub · @steipete · 1.0.0](https://clawhub.ai/steipete/skills/weather) · 下载 177,031 · 收藏 432 · [实际收录的早期内置版](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/weather/SKILL.md)，与同名社区文件内容不同 · [本地原文](packs/openclaw/bundled/weather/SKILL.md)

历史入口使用 curl 和公开天气源。明确地点、日期和当地时区。

> $clawhub-guide weather 只按示例数据安排 90 分钟的户外采访。10—12 点降水概率 20%，13—15 点为 75%。各留 15 分钟布置与收拾，给出首选时段和备用方案。

验收时检查　首选时段需完整容纳 120 分钟。示例概率不能当实时天气。

### 给跨城行程留出换乘余量 · travel-manager

[ClawHub · @alvarobcmed · 1.0.0](https://clawhub.ai/alvarobcmed/skills/travel-manager) · 下载 7,092 · 收藏 5 · [版本清单](https://clawhub.ai/api/v1/skills/travel-manager/versions/1.0.0?ownerHandle=alvarobcmed) · clean（有警告） · [ClawTrust 模型评价 v1.0.0](https://www.clawtrust.net/skills/alvarobcmed/travel-manager)

先统一当地时间，再判断同站换乘、跨站交通和行李约束。实时班次需单独核实。

> 列车 14:10 到站，另一车站 15:25 发车。出站和进站各需 15 分钟，路上通常 35 分钟、拥堵 55 分钟。算余量并给一个保守方案。

验收时检查　顺利时余 10 分钟，拥堵时迟 10 分钟。先查更晚班次，不能自动改签。
