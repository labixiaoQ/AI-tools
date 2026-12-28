# OpenClaw 早期技能与使用案例

> 本文为历史调研档案，保留原始统计和试用记录。当前展示的条目见 [精选手册](CATALOG.md) 和 [工具导航](TOOLS.md)。

[早期案例](https://labixiaoq.github.io/AI-tools/?via=early) · [早期内置](https://labixiaoq.github.io/AI-tools/?via=bundled) · [早期 ClawHub](https://labixiaoq.github.io/AI-tools/?via=earlyhub) · [可复制原文](https://labixiaoq.github.io/AI-tools/?via=earlycopy) · [早期清单检索](https://labixiaoq.github.io/AI-tools/openclaw.html)

在主站搜 OpenClaw、Open Claw、Clawdbot、Moltbot 或小龙虾。想试试它能不能解决手头的问题，点「用法与案例」复制中文输入。已下载仓库时，可在根目录用「复制 Codex 调用」让它先读对应文件。需要运行外部程序的任务还要单独准备环境和授权。

本页仅记录早期批次。另见 [后续 ClawHub 选用与测试](CLAWHUB.md)。

## 清单里有多少技能

[2 月 10 日的 VoltAgent 清单](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L66)记录 2026 年 2 月 7 日 ClawHub 有 5,705 个社区技能，作者说明选了 2,999 个。[2 月 28 日的版本](https://github.com/VoltAgent/awesome-openclaw-skills/blob/cebab3b0a49eab5fbb743a796f210ef1e3b0bef5/README.md?plain=1#L65)记录 13,729 个，选了 5,494 个。两个数字来自当时的目录维护者，无法用现在的下载量反推。

[离线索引](openclaw.html)按 2 月 10 日 README 的 32 个分类提取 Markdown 列表，保留 3,002 条记录，按原网址精确去重有 2,998 个链接。分类之间可能重复，名称也可能相同。历史链接会失效，因此索引回到清单原行。收录只说明当时出现过，未逐一验证可用性。

## 选用与限制

- 内置部分取自 [2026 年 2 月 10 日官方仓库](https://github.com/openclaw/openclaw/tree/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/) 的 skills 目录。社区部分从同期目录按作者与名称回查 [ClawHub](https://docs.openclaw.ai/clawhub/how-it-works)。社区版本与累计下载量查于 2026 年 12 月 28 日。一个下载量数字不能说明有多少人推荐或取得了效果。
- 14 个社区包均按作者、名称和指定版本核对文件清单与 SHA-256。14 个版本的 hasWarnings 均为真，其中 8 个标记 suspicious。标签是平台扫描结果，需人工复查。multi-search-engine 压缩包自报的版本与查询版本不一致。本站只为版本一致、许可明确且状态为 clean 的两份社区入口提供原文。扫描仍有警告。
- 这里只收录入口文档，未执行上游脚本或启用自动化。下方任务与验收点由本站编写。个人数据请先脱敏。[来源许可](THIRD_PARTY.md#openclaw) · [文件摘要与版本记录](data/openclaw.json)
- [Reddit 的 Obsidian 回顾案例](https://www.reddit.com/r/openclaw/comments/1rnyvx3/)可以搭配笔记条目看。[自我改进技能讨论](https://www.reddit.com/r/openclaw/comments/1srbaa5)提出一个值得验证的问题，记录纠正后，新会话会不会实际读到它？帖子用于理解需求，不能证明作者安装了下方的特定版本。

## ClawHub 社区

### arXiv 论文追踪 · arxiv-watcher

[来源](https://clawhub.ai/rubenfb23/skills/arxiv-watcher) · 1.0.0 · @rubenfb23 · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1077) · [版本记录](https://clawhub.ai/api/v1/skills/arxiv-watcher/versions/1.0.0?ownerHandle=rubenfb23) · 14,949 次下载 · suspicious（有警告）

先确定主题词、分类和时间范围。仅检索预印本不能覆盖全部文献。

> 收集最近一个完整月关于长程任务中失败恢复的工作。将 v1 与 v2 合并，记录首次提交和更新日期，保留评测环境。

验收时看什么　同一个 arXiv 编号只算一项，不把更新日期写成首次发表。

### 中英文多引擎检索 · multi-search-engine

[来源](https://clawhub.ai/gpyangyoujun/skills/multi-search-engine) · 2.1.3 · @gpyangyoujun · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1181) · [版本记录](https://clawhub.ai/api/v1/skills/multi-search-engine/versions/2.1.3?ownerHandle=gpyangyoujun) · 168,788 次下载 · suspicious（有警告） · 压缩包自报 2.0.1，与版本记录不符

先写检索式，分别记录地区、语言和来源。无需运行技能即可试这个案例。

> 为“长期记忆压缩是否丢失用户纠正”设计三组中英文检索式。一组找论文、一组找复现报告、一组找反例。规定如何合并转载。

验收时看什么　每组有独立问题和筛选条件，以原文链接或论文编号去重。

### Tavily AI 搜索 · tavily

[来源](https://clawhub.ai/bert-builder/skills/tavily) · 1.0.0 · @bert-builder · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L773) · [版本记录](https://clawhub.ai/api/v1/skills/tavily/versions/1.0.0?ownerHandle=bert-builder) · 50,631 次下载 · clean（有警告）

使用时需 Tavily 账户及可用 API。先确定哪些事实需查官方更新记录。

> 调研一个工具最近两版的离线导出能力。先给检索方案，再把官方说明、用户测试和未验证宣传分栏。没有在线结果只列查询，不编链接。

验收时看什么　区分版本与发布日期，不能把路线图当已发布功能。

### Brave Search 网页检索 · brave-search

[来源](https://clawhub.ai/steipete/skills/brave-search) · 1.0.1 · @steipete · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1089) · [版本记录](https://clawhub.ai/api/v1/skills/brave-search/versions/1.0.1?ownerHandle=steipete) · 63,476 次下载 · suspicious（有警告）

依赖 Brave Search API。先限定站点范围和日期。

> 给开源软件的迁移指南找证据。优先官方文档和发行记录，另找一条用户反馈。列出标题、更新时间和需要进一步验证的参数。

验收时看什么　迁移步骤必须对应具体版本，用户经验不能替代官方参数定义。

### Hacker News 社区跟踪 · hackernews

[来源](https://clawhub.ai/gchapim/skills/hackernews) · 1.0.0 · @gchapim · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1150) · [版本记录](https://clawhub.ai/api/v1/skills/hackernews/versions/1.0.0?ownerHandle=gchapim) · 5,723 次下载 · clean（有警告）

读取公开讨论。保留评论链接和发表时间。

> 围绕“离线演示文稿”比较产品发布帖与 Ask HN 讨论。只归纳明确提到亲自使用的痛点，引用对应讨论位置。

验收时看什么　作者介绍、亲测和猜测分开，点赞数不当作用户占比。

### YouTube 字幕精读 · youtube-watcher

[来源](https://clawhub.ai/michaelgathara/skills/youtube-watcher) · 1.0.0 · @michaelgathara · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L2317) · [版本记录](https://clawhub.ai/api/v1/skills/youtube-watcher/versions/1.0.0?ownerHandle=michaelgathara) · 57,134 次下载 · clean（有警告）

使用有权处理且可用的字幕。原视频无法读取时，可直接附上转录稿。

> 教程 02:15 说必须联网，08:40 又演示首次下载后可离线。整理两个时间点的适用条件和需要验证的版本。

验收时看什么　区分初始化与后续使用，不能说视频自相矛盾或随时都能离线。

### 用关系图组织项目记忆 · ontology

[来源](https://clawhub.ai/oswalpalash/skills/ontology) · 1.0.4 · @oswalpalash · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L2386) · [版本记录](https://clawhub.ai/api/v1/skills/ontology/versions/1.0.4?ownerHandle=oswalpalash) · 204,283 次下载 · suspicious（有警告）

把人物、任务、文档和关系先写成草图，确认后再考虑持久化。

> 助教小林负责实验 A，报告 B 引用了 A 的旧结果，新报告 C 替代 B。画实体关系并回答“谁应该复核 C 的数据”。不要写入数据库。

验收时看什么　要区分负责实验、撰写报告和复核建议，不能凭关系图指定负责人。

### 自我改进与纠错记录 · self-improving-agent

[来源](https://clawhub.ai/pskoett/skills/self-improving-agent) · 4.0.5 · @pskoett · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L2113) · [版本记录](https://clawhub.ai/api/v1/skills/self-improving-agent/versions/4.0.5?ownerHandle=pskoett) · 501,592 次下载 · clean（有警告） · [本地原文](packs/openclaw/hub/self-improving-agent/SKILL.md) · MIT-0

只为当前任务起草经验条目。原文件针对 OpenClaw，持久化学习取决于后续读取和维护。

> 我纠正过两次：这里的“成功率”分母要包含超时。把这次纠正写成一条项目规则草稿，附一个反例和复核办法。不要写入全局记忆。

验收时看什么　10 次中 6 成功、2 失败、2 超时，应得 60%。注明适用项目，不能宣称模型已经永久学会。

### 主动助手与任务恢复 · proactive-agent

[来源](https://clawhub.ai/halthelobster/skills/proactive-agent) · 3.1.0 · @halthelobster · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1816) · [版本记录](https://clawhub.ai/api/v1/skills/proactive-agent/versions/3.1.0?ownerHandle=halthelobster) · 183,068 次下载 · suspicious（有警告）

先设计检查清单，明确哪些动作要等人确认。不要直接启用常驻任务。

> 我每周五交项目小结。周四晚若未收到两组实验结果，给一个主动提醒草案和恢复工作所需的最少上下文。只做一次演练。

验收时看什么　能区分没收到与实验失败，不能代发消息或创建定时任务。

### 安装前审阅技能 · skill-vetter

[来源](https://clawhub.ai/spclaudehome/skills/skill-vetter) · 1.0.0 · @spclaudehome · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L306) · [版本记录](https://clawhub.ai/api/v1/skills/skill-vetter/versions/1.0.0?ownerHandle=spclaudehome) · 288,831 次下载 · clean（有警告）

对照技能说明、依赖和声明的权限做人工复核，不运行待审脚本。

> 一个“本地摘要”插件要求读整块云盘和发送邮件。列出与任务不相称的权限、需要向作者确认的理由以及离线替代方案。

验收时看什么　权限范围和数据去向分别说明，不能把清单打勾当作安全认证。

### 长任务记忆快照 · memory-manager

[来源](https://clawhub.ai/marmikcfc/skills/memory-manager) · 1.0.0 · @marmikcfc · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1175) · [版本记录](https://clawhub.ai/api/v1/skills/memory-manager/versions/1.0.0?ownerHandle=marmikcfc) · 33,212 次下载 · suspicious（有警告）

只用脱敏任务状态演练上下文压缩。

> 任务运行到第 7 步，共 10 步。第 5 步换过输入文件，第 6 步通过，第 7 步中断。给一份下次会话能接手的短记录，注明需复核的缓存。

验收时看什么　记录实际输入版本和已确认的最后一步，不能跳过中断点。

### 项目知识上下文 · byterover

[来源](https://clawhub.ai/byteroverinc/skills/byterover) · 3.3.0 · @byteroverinc · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1921) · [版本记录](https://clawhub.ai/api/v1/skills/byterover/versions/3.3.0?ownerHandle=byteroverinc) · 42,139 次下载 · suspicious（有警告）

原项目涉及外部知识服务。用匿名样本演练，不上传工作区。

> 同一项目有两条规范。旧版建议保存中间结果，新版要求只保留聚合结果。整理知识条目的适用版本、冲突和查询时应优先返回的内容。

验收时看什么　保留旧版的历史范围，不能把过期规则当作当前要求。

### 浏览器任务验收 · browser-use

[来源](https://clawhub.ai/shawnpana/skills/browser-use) · 2.0.1 · @shawnpana · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L830) · [版本记录](https://clawhub.ai/api/v1/skills/browser-use/versions/2.0.1?ownerHandle=shawnpana) · 77,266 次下载 · suspicious（有警告）

应用于自己有权测试的页面。本例只写验收步骤，不打开账户或提交表单。

> 我做了一个可搜索的技能目录。请拟一份测试清单，覆盖手机筛选、无结果、重置、复制和刷新后参数保留。给出每步可见的预期结果。

验收时看什么　至少测试一个组合筛选和一个零结果。没有实际启动浏览器时必须注明未执行。

### YouTube 公开视频数据 · youtube-analytics

[来源](https://clawhub.ai/adamkristopher/skills/youtube-analytics) · 1.1.1 · @adamkristopher · [早期收录](https://github.com/VoltAgent/awesome-openclaw-skills/blob/af9a8a6c435591b7142f7465579caaff4f65f808/README.md?plain=1#L1298) · [版本记录](https://clawhub.ai/api/v1/skills/youtube-analytics/versions/1.1.1?ownerHandle=adamkristopher) · 3,820 次下载 · clean（有警告） · [本地原文](packs/openclaw/hub/youtube-analytics/SKILL.md) · MIT-0

使用 YouTube Data API 获取公开指标时需要密钥。演练直接用模拟数据。

> 视频 A 发布 30 天、播放 9000 次，B 发布 5 天、播放 3000 次。给出累计和按上线天数归一后的排名，说明还缺哪些数据。

验收时看什么　累计 A 更高，日均分别为 300 与 600。不能据此推出观看留存或增长趋势。

## 官方内置

### 长文与播客摘要 · summarize

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/summarize/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/summarize/SKILL.md) · MIT

summarize CLI。按所用模型配置服务，私密资料先脱敏。

> 给一篇自有访谈稿做摘要。讲者先说“月底全量上线”，后在 18:20 改口“只做两班试点”。列出最终计划、变更原因和原话位置。

验收时看什么　以较晚发言为准。没提变更原因就标未知，不自行补全。

### RSS 与技术博客追踪 · blogwatcher

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/blogwatcher/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/blogwatcher/SKILL.md) · MIT

blogwatcher CLI 和可访问的 RSS 或 Atom 源。

> 比较三个订阅源最近一周的更新。同一篇公告在两个源转载，另一篇追加勘误。按原始链接去重，单列勘误内容和日期，别标成已读。

验收时看什么　转载合并但保留来源，勘误不能因标题相同而丢掉。

### 用 Gemini CLI 交叉检查摘要 · gemini

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/gemini/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/gemini/SKILL.md) · MIT

需要 Gemini CLI。只传入可以共享的材料。

> 简报说“交付周期减半”，原表是试点组 12 天到 6 天，对照组缺数据。写一句保留范围的摘要，再列出不能推出的结论。

验收时看什么　限定试点组和观察周期，避免扩大成因果结论。

### 把 HTML 看板放到演示设备 · canvas

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/canvas/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/canvas/SKILL.md) · MIT

需要已配对且支持 Canvas 的 OpenClaw 节点。

> 把课程进度看板改成适合平板横屏的 HTML。标题、今天的三步任务和下一节时间要同时可见。先给本地预览。

验收时看什么　横屏无需滚动即可读完，未连接设备时只报告本地预览。

### 图片生成与局部修改 · nano-banana-pro

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/nano-banana-pro/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/nano-banana-pro/SKILL.md) · MIT

历史适配使用 uv、Gemini API 与生成脚本。当前模型可用性需另核实。

> 给自有实验台照片写编辑指令。只替换背景为浅灰，保留仪器刻度、接口数量和标签。先列修改区域与验收步骤，不调用服务。

验收时看什么　刻度和标签逐项对照原图。涉及读数的图不能凭生成结果重新测量。

### 批量生成同主题视觉草图 · openai-image-gen

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/openai-image-gen/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/openai-image-gen/SKILL.md) · MIT

依赖 OpenAI Images API 及配套脚本。先评审提示词再考虑付费生成。

> 为校园旧书交换日拟三套横幅生图提示词。固定 3:2 构图、左侧书堆和右侧留白，只改变插画材质。

验收时看什么　各版只改变一个变量，留白处方便后期排字。

### 本地录音转写 · openai-whisper

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/openai-whisper/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/openai-whisper/SKILL.md) · MIT

Whisper CLI、FFmpeg 和本地模型文件。仅处理有权使用的录音。

> 将我提供的中英混合组会录音转成带时间的 SRT，保留 Habitat、Crafter 两个术语。听不清的模型名标待核，不猜。

验收时看什么　抽查开头、中间、结尾的时间对齐。无音频时不能声称已转写。

### 音频频谱检查 · songsee

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/songsee/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/songsee/SKILL.md) · MIT

songsee CLI。需要实际的音频文件。

> 为一段自录的 30 秒环境声做频谱图，检查第 12—15 秒是否出现窄带噪声。输出频率范围和观察依据。

验收时看什么　横轴有时间、纵轴有频率，不能仅凭频谱猜测具体设备。

### 视频定点抽帧 · video-frames

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/video-frames/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/video-frames/SKILL.md) · MIT

FFmpeg 与配套脚本。输入自有视频，保留源文件。

> 录屏共 36 秒，按钮在 12 秒左右闪了一下。先取 11.8、12.0、12.2 秒三帧，按时间命名，说明哪帧最值得复查。

验收时看什么　核对实际时间戳。三帧都正常也不能排除更短的闪烁。

### 从自有摄像头抽取观察帧 · camsnap

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/camsnap/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/camsnap/SKILL.md) · MIT

camsnap 支持 RTSP 或 ONVIF。仅用获授权、无人物的素材。

> 对温室的固定镜头给出抽帧计划，每小时一帧比较叶片变化。中午有两小时断流，怎么标记？

验收时看什么　保留采集时间和空缺，不能把同一帧重复算作新观测。

### 为教程挑选动图关键帧 · gifgrep

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/gifgrep/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/gifgrep/SKILL.md) · MIT

使用 gifgrep 搜索或提取帧，先确认素材使用权。

> 从自有产品演示 GIF 中选择三张静帧说明拖放操作。分别标出拖动前、悬停反馈和松手后的状态。

验收时看什么　静态截图能说明目标区域和结果，避免连续选到重复帧。

### 用云端接口转写录音 · openai-whisper-api

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/openai-whisper-api/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/openai-whisper-api/SKILL.md) · MIT

依赖 OpenAI 语音转录 API。只处理允许上传的音频。

> 将获授权的英文访谈转成逐字稿，保留听不清的技术缩写，附一份需讲者复核的术语表。

验收时看什么　未知缩写不猜全称，只有存在时间信息才附时间戳。

### 为短视频准备旁白试听 · sag

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/sag/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/sag/SKILL.md) · MIT

sag 使用 ElevenLabs 服务。先用原创文字核对分句。

> 把我的展览导览词分成三段旁白，每段约 15 秒。标出停顿和数字读法，先估时，不调用语音服务。

验收时看什么　说明语速假设，把估算时长和实际音频时长分开。

### 离线朗读学习卡片 · sherpa-onnx-tts

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/sherpa-onnx-tts/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/sherpa-onnx-tts/SKILL.md) · MIT

准备本地 sherpa-onnx 运行时和支持目标语言的语音模型。

> 给十张英语单词卡规划离线朗读。每条含单词、例句和复习停顿，生成文件名与卡片编号的对照表。

验收时看什么　保持编号稳定，能单独重做读错的词，不向云端上传。

### Google 邮件、日程与云盘 · gog

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/gog/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/gog/SKILL.md) · MIT

gog CLI 和 Google 授权。只开放当前任务所需的数据。

> 只读核对明天下午的组会。邀请写 15:00，最新邮件提议 16:00 但没人确认。列出当前有效时间、冲突与待确认项，不发信、不改日历。

验收时看什么　15:00 是有效安排，16:00 仍为提议。保留两处记录的来源。

### 从备忘录整理会议决定 · apple-notes

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/apple-notes/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/apple-notes/SKILL.md) · MIT

macOS 的 memo CLI 和备忘录访问权限。

> 只看“实验室搬迁”文件夹。周一记录提议周四搬，周三记录确认周五上午搬。整理最终决定与未明确的负责人，不合并或删除笔记。

验收时看什么　区分提议与决定，无负责人就写待定。

### 提醒事项排期 · apple-reminders

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/apple-reminders/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/apple-reminders/SKILL.md) · MIT

macOS 的 remindctl 与提醒事项权限。

> 只读检查本周提醒。“周三借投影仪”和“周四上午归还投影仪”都没填具体时刻。给出最小补问清单，暂不创建提醒。

验收时看什么　两条是关联任务，不应被当成重复项删除。日期和时刻分开确认。

### 按邮件线程找待办 · himalaya

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/himalaya/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/himalaya/SKILL.md) · MIT

Himalaya CLI 与已配置邮箱，演练可直接使用匿名邮件摘录。

> 邮件甲要求周五发预算，跟进邮件只把图表截止日延至下周一。列出两个截止日并起草确认回复，不发送。

验收时看什么　预算仍是周五。不能把局部延期推到所有交付物。

### 按页修改 PDF · nano-pdf

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/nano-pdf/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/nano-pdf/SKILL.md) · MIT

nano-pdf CLI。先在副本核对阅读器页码和纸面页码。

> 封面不编号，阅读器第 4 页印着第 3 页。仅将该页页脚的“初稿”换为“讨论稿”。先给定位与回查步骤，不覆盖原文件。

验收时看什么　确认工具页码基准，核对相邻页未改、正文没有重排。

### Notion 项目数据库复核 · notion

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/notion/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/notion/SKILL.md) · MIT

需要 Notion 集成及明确共享的页面。先取字段定义。

> 检查项目表里的矛盾记录。甲状态为完成但验收人空白，乙仍在进行且截止日已过。给两条核对建议，不自行改状态。

验收时看什么　缺少验收人与超期分开处理，不把空字段填成具体人名。

### 核对密码库访问范围 · 1password

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/1password/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/1password/SKILL.md) · MIT

1Password CLI（op）依赖本机授权。示例只用虚构条目名。

> 团队库有 staging、production 两组服务。给新同事拟一份只读测试环境的授权检查单，禁止输出密钥值。

验收时看什么　限定测试库、有效期和撤销人，记录中不出现凭据。

### 检查 macOS 界面操作 · peekaboo

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/peekaboo/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/peekaboo/SKILL.md) · MIT

macOS 的 Peekaboo 需要相应系统权限。只检查指定窗口。

> 我给你两张导出对话框截图。找出一张能直接保存、另一张按钮置灰的可见差异，列出下一步要检查的字段。

验收时看什么　区分可见差异和推测，不点击保存或覆盖文件。

### Obsidian 昨日笔记回顾 · obsidian

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/obsidian/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/obsidian/SKILL.md) · MIT

本地 Markdown 仓库与 obsidian-cli。先限定要读取的目录。

> 只查研究笔记里的昨日记录。实验页写“等复跑”，日报写“已完成配置”。列出已完成、待确认和今天第一步，保留文件名，不回写。

验收时看什么　不能把配置完成写成复跑已完成，结论能定位到原笔记。

### Things 3 任务整理 · things-mac

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/things-mac/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/things-mac/SKILL.md) · MIT

macOS、Things 3 与 things CLI。先确认读取范围。

> 今天有 70 分钟。三项任务分别要 40、30、20 分钟，后两项今天到期。给一个满足截止日的安排和未完成部分，先不回写。

验收时看什么　两项到期任务合计 50 分钟，余下 20 分钟不能完成整个 40 分钟任务。

### 在 Bear 找回散落的读书笔记 · bear-notes

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/bear-notes/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/bear-notes/SKILL.md) · MIT

在 macOS 上用 grizzly 读取指定标签。

> 在我导出的 #读书 笔记中找三条关于检索练习的观察，按书名、章节和自己的疑问整理，保留原笔记标题。

验收时看什么　作者原话与读者的疑问分栏，找不到页码时留空。

### BluOS 多房间播放状态 · blucli

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/blucli/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/blucli/SKILL.md) · MIT

用 blu 查看已授权的家庭音响分组。

> 客厅播客正常，书房无声。设备列表里书房在线、未分组、音量 20。先列检查顺序，别改音量或播放状态。

验收时看什么　检查播放源和分组，不能凭音量判断设备故障。

### 核对 Eight Sleep 设备日程 · eightctl

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/eightctl/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/eightctl/SKILL.md) · MIT

eightctl 可查询设备状态和闹钟。先用模拟时间表。

> 左侧工作日 7 点有闹钟，右侧周末 8 点有闹钟。周六临时早起，在不动右侧设置的情况下需要检查哪些配置？

验收时看什么　分清左右两侧及单次和循环日程，保留恢复方案。

### 核对 Hue 灯光场景 · openhue

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/openhue/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/openhue/SKILL.md) · MIT

使用 OpenHue CLI 查看自己的灯具与场景。

> 客厅同时有投影区和阅读区。为晚间演示列一份灯光变更预览，只处理投影区，结束后还原。

验收时看什么　保存原状态并明确排除阅读区，未确认前不切换。

### 查找 Sonos 房间分组问题 · sonoscli

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/sonoscli/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/sonoscli/SKILL.md) · MIT

通过 Sonos CLI 读取已授权音响状态。

> 客厅和厨房本应同步播放播客，列表显示厨房属于卧室组。写出诊断和调整预览，保留原来的组信息。

验收时看什么　明确受影响房间，给出还原办法，不改变播放状态。

### 整理播客播放队列 · spotify-player

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/spotify-player/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/spotify-player/SKILL.md) · MIT

使用 spogo 或 spotify_player 查询播放信息。

> 我有 45 分钟通勤时间，三个已收藏的播客单集长 18、22、35 分钟。列出能完整听完且总时长最长的组合。

验收时看什么　选 18 和 22 分钟两集，余 5 分钟，不修改账户队列。

### GitHub 合并前检查 · github

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/github/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/github/SKILL.md) · MIT

gh CLI 和相应仓库的读取权限。

> 检查我指定的 PR。单元测试通过，文档检查失败，另一个检查仍在排队。按状态列出要处理的项目和链接，不合并、不评论。

验收时看什么　区分失败、排队和未运行，不能把单元测试通过等同于全部就绪。

### 按模型核对使用量 · model-usage

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/model-usage/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/model-usage/SKILL.md) · MIT

早期版本使用 macOS 的 CodexBar 及配套脚本。

> 用演示账单核对消耗。周一模型 A 为 2.40、B 为 0.60 美元，周二 A 为 1.50，B 没有记录。按模型汇总已知成本，注明缺口。

验收时看什么　A 为 3.90，B 已知 0.60，合计至少 4.50。没有记录不等于免费。

### 回查历史会话中的决定 · session-logs

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/session-logs/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/session-logs/SKILL.md) · MIT

本地 OpenClaw 日志、jq 和文本检索工具。仅查看指定会话，输出前脱敏。

> 从我指定的一段会话里找出“默认导出 CSV”第一次被提出和最终确认的位置。若只有助手建议，标出尚未确认。不要输出密钥或完整聊天记录。

验收时看什么　用户确认和助手提议必须分开。只摘录必要位置。

### 查找技能和比较版本 · clawhub

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/clawhub/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/clawhub/SKILL.md) · MIT

用 ClawHub CLI 查清作者与版本，先阅读清单。

> 我找到了两个同名的日历技能。一个只读，另一个能邀请外部参会人。整理适合查空闲时段的候选及仍需核实的权限，不安装。

验收时看什么　保留作者、版本和出处。说明是否真的能限制为只读。

### 把独立开发任务交给 Codex · coding-agent

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/coding-agent/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/coding-agent/SKILL.md) · MIT

需预装相应编程 CLI。先在隔离的工作目录明确改动范围。

> 把“离线搜索忽略大小写”拆成一份能交给 Codex 的任务单。限定只能改搜索函数和测试，原有中文检索要保留。

验收时看什么　包含失败样例、修复后的预期和回归命令，未执行的检查单独标出。

### 整理 OpenClaw 主机维护清单 · healthcheck

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/healthcheck/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/healthcheck/SKILL.md) · MIT

按文档检查自有主机配置，先记录现状，不更改设置。

> 我用家中电脑跑助手，每周有一次远程维护窗口。按优先级整理备份、更新和恢复演练的检查清单，不执行命令。

验收时看什么　区分已确认和待核实，有恢复路径和维护时间。

### 核对 MCP 工具说明 · mcporter

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/mcporter/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/mcporter/SKILL.md) · MIT

使用 mcporter 查看已配置服务的工具描述。

> 我有两个日历 MCP 服务，一个支持查空闲，一个支持建会议。列出为查下周共同空档所需的最少参数，不实际调用。

验收时看什么　只选查询工具，解释时区和时间范围，不读取无关详情。

### 给第二个模型准备最小材料包 · oracle

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/oracle/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/oracle/SKILL.md) · MIT

oracle CLI 可组合问题和文件。先审阅文件清单，暂不外发。

> 要复核图表排序错误。目录有 chart.py、匿名样本、全量客户表和环境文件。拟一个最小复现材料包和给评审模型的问题。

验收时看什么　只包含必要代码和匿名样本，去掉环境文件和客户资料。

### 把重复任务写成可复用技能 · skill-creator

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/skill-creator/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/skill-creator/SKILL.md) · Apache-2.0

参考早期 AgentSkills 编写规范，先定义触发条件和输入输出。

> 我每周都要检查 CSV 列名、重复编号和缺失日期。起草一份只读校验技能，并给两个该触发、一个不该触发的例子。

验收时看什么　校验和修复分开，原表保持不变，错误能定位到行。

### 查看后台作业进度 · tmux

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/tmux/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/tmux/SKILL.md) · MIT

只读指定 tmux 窗格的输出，先核对会话名。

> 训练窗格显示第 8 轮验证结束，导出窗格最后一行是“开始保存”。写一条交接记录，标出还缺哪些完成证据。

验收时看什么　验证完成与保存完成分别判断，不向窗格发送按键。

### Trello 看板交接 · trello

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/trello/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/trello/SKILL.md) · MIT

Trello API 和目标看板权限。用只读信息演练。

> 看板上卡片 A 被 B 阻塞，B 等设计确认，C 已完成但仍在进行列。生成交接摘要，注明状态来源和需确认的操作，不移动卡片。

验收时看什么　先交代 B 对 A 的影响。C 的列和状态矛盾需要人工确认。

### Slack 讨论串交接 · slack

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/slack/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/slack/SKILL.md) · MIT

依赖 OpenClaw 的 Slack 工具及已授权频道。可用脱敏摘录演练。

> 周一主帖说 5 日发布，跟帖有人提议改 7 日，负责人最后说先等测试。按决定、提议、未决项列交接单，不发送消息。

验收时看什么　不能把 7 日当作确认日期；注明需要谁确认测试结果。

### 在 BlueBubbles 核对消息回复 · bluebubbles

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/bluebubbles/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/bluebubbles/SKILL.md) · MIT

依赖 BlueBubbles 和 OpenClaw 消息工具。使用模拟聊天记录。

> 两个群都提到了周会。项目群确认周三，读书群仍在投票。只为项目群写一条引用原消息的回复草稿。

验收时看什么　收件群和引用对象明确，未发送任何消息。

### 整理 Discord 反馈串 · discord

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/discord/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/discord/SKILL.md) · MIT

依赖 OpenClaw 的 Discord 工具。使用获授权的公开讨论。

> 从导出的十条问题反馈里合并重复报告。相同报错在 iOS 和桌面端的复现步骤不同，请分别保留。只输出草稿。

验收时看什么　每组可追溯到原消息，不能用重复消息数代替用户数。

### 在 iMessage 历史里找最终约定 · imsg

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/imsg/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/imsg/SKILL.md) · MIT

macOS 的 imsg 需消息访问权限。可用脱敏摘录。

> 同事先说 15 点在东门见，之后改发“晚半小时，原地”。按时间整理最后的约定并起草确认语，不发送。

验收时看什么　时间为 15 点半，地点仍是东门，缺日期则待确认。

### 起草电话通知和确认流程 · voice-call

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/voice-call/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/voice-call/SKILL.md) · MIT

需要 OpenClaw 通话插件。演练时不拨号。

> 为社区活动改期写一段 20 秒电话通知。原定周五改周日，地点不变。分接听与转语音信箱两种版本。

验收时看什么　时间明确，留言不含个人信息，不触发外呼。

### 按日期回查 WhatsApp 对话 · wacli

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/wacli/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/wacli/SKILL.md) · MIT

wacli 需要已授权的账户。可先用导出的单个群聊。

> 只看筹备群本周的记录，找出已确认的场地、仍待定的设备和对应消息日期。写一份待确认清单。

验收时看什么　附来源时间，不合并其他群聊，不自动同步或发送。

### 按步行范围筛选地点 · goplaces

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/goplaces/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/goplaces/SKILL.md) · MIT

goplaces CLI 与 Google Places API，查询可能产生费用。

> 从给定候选中找能坐 6 人讨论的咖啡店。甲步行 5 分钟但座位未知，乙步行 12 分钟且可预约 6 人桌。最远接受 15 分钟，只作比较，不预订。

验收时看什么　乙满足已知条件，甲需核实。评分不能替代座位信息。

### 按时间段看天气 · weather

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/weather/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/weather/SKILL.md) · MIT

历史入口使用 curl 和公开天气源。明确地点、日期和当地时区。

> 只按示例数据安排 90 分钟的户外采访。10—12 点降水概率 20%，13—15 点为 75%。各留 15 分钟布置与收拾，给出首选时段和备用方案。

验收时看什么　首选时段需完整容纳 120 分钟。示例概率不能当实时天气。

### 复核历史订单与再次下单 · food-order

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/food-order/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/food-order/SKILL.md) · MIT

需要 ordercli 和 Foodora 账户。只做订单预览。

> 上次两份套餐共 80 元。这次一份已下架，另有 8 元配送费。做一份变更清单，替换品和新总价等我确认。

验收时看什么　缺价时不能给确定总额，不提交或支付订单。

### 检索会场附近的午餐地点 · local-places

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/local-places/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/local-places/SKILL.md) · MIT

需要本地地点代理及 Google Places API。

> 从会场附近找周日中午营业、可供六人就餐的店，按步行距离列三家。把需要电话确认的条件单列。

验收时看什么　营业时间、距离和订位可用性分别核实，不能默认有空位。

### 跟踪外卖订单状态 · ordercli

[来源](https://github.com/openclaw/openclaw/blob/424d2dddf580b075be05c17fd4e58be9b92cb8b7/skills/ordercli/SKILL.md) · 424d2dddf5 · [本地原文](packs/openclaw/bundled/ordercli/SKILL.md) · MIT

Foodora 的 ordercli 可查看已有订单。

> 两笔模拟订单分别显示已送达和预计 19:10 到。把订单号、状态、时间及需要跟进的情况写成一条家庭提醒草稿。

验收时看什么　预计送达时间和实际签收时间分列，不触发重购。
