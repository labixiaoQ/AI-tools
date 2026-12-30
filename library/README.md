# 本地技能和提示词实用手册

[首页](../README.md) · [逐项来源](../SOURCES.md) · [多帖讨论](../FIELDNOTES.md) · [中文社区补查](../COMMUNITY.md) · [完整案例](../WORKFLOWS.md) · [第三方许可](../THIRD_PARTY.md)

在工具库根目录打开 Codex，复制下方示例。将示例中的数据替换为自己的材料。示例为教学输入，验收项是预期结果。

网页可以按类型筛选并复制原文。已启用的技能可通过 `$` 选择。放在 packs 中的技能按需加载，复制对应的文件读取示例即可。如客户端尚未发现技能，可让它读取对应的入口文件。网页版点「本轮案例」可筛出最新补充。

- [论文写作与润色](01-论文写作与润色/README.md)
- [文献检索与综述](02-文献检索与综述/README.md)
- [调研与资料整理](03-调研与资料整理/README.md)
- [科研绘图与数据](04-科研绘图与数据/README.md)
- [流程图与白板](05-流程图与白板/README.md)
- [演示与 PPT](06-演示与PPT/README.md)
- [图像生成与设计](07-图像生成与设计/README.md)
- [视频与音频](08-视频与音频/README.md)
- [办公与 App 自动化](09-办公与App自动化/README.md)
- [学习与生活](10-学习与生活/README.md)
- [Codex 与 Agent](11-Codex与Agent/README.md)
- [产品与用户研究](12-产品与用户研究/README.md)
- [市场与内容运营](13-市场与内容运营/README.md)
- [客户支持与销售](14-客户支持与销售/README.md)
- [求职与团队协作](15-求职与团队协作/README.md)
- [教学与课程设计](16-教学与课程设计/README.md)
- [技术写作与本地化](17-技术写作与本地化/README.md)
- [数据工程与 SQL](18-数据工程与SQL/README.md)
- [游戏设计与开发](19-游戏设计与开发/README.md)
- [旅行与日常规划](20-旅行与日常规划/README.md)
- [思维方法与决策](21-思维方法与决策/README.md)

## 论文写作与润色

### [论文保真编辑](../.agents/skills/paper-claim-edit/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$paper-claim-edit A 成功12/20，B 成功10/20，未检验。请修改“我们显著提升了10%”。`

验收要点　区分10个百分点和20%相对增幅。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/paper-claim-edit/SKILL.md)

### [英文论文写作与编辑](../.agents/skills/scientific-writing/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$scientific-writing 只依据“12/20 对 10/20，预算相同，未检验”写 Results 中两句英文。`

验收要点　保留样本量与差值，不新增显著性判断。

来源 · [上游原文 · YuanZHAO321/Scientific-Writing](https://github.com/YuanZHAO321/Scientific-Writing/blob/44b95b225866b463b8148dc612638b27bf60ec90/SKILL.md) · MIT

### [说人话 · 按原稿修订](../packs/community/skills/shuorenhua/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/shuorenhua/SKILL.md，只在本次任务中使用这个方法。先列出问题，然后给一版修订。“本研究创新性地构建了强大框架，为未来开辟新路径。我们在 3 个数据集中的 2 个上降低了误差。”`

验收要点　保留 2/3 的范围，不代写第三个数据集的结果。

来源 · [上游原文 · MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua/blob/74358ec363d0b7272aa3372a42d6ef4a0fe6ebb0/skills/shuorenhua/SKILL.md) · MIT

### [Humanizer 中文版](../packs/community/skills/humanizer-zh/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/humanizer-zh/SKILL.md，只在本次任务中使用这个方法。把“值得注意的是，本方法无疑展现了卓越能力。20 次试验里多完成了 2 次任务，未做显著性检验”改成自然的中文结果段。`

验收要点　保留次数和未检验的限定，不把两次换成两个百分点。

来源 · [上游原文 · op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) · MIT

### [Research Paper Writing · 引言结构](../packs/community/skills/research-paper-writing/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/research-paper-writing/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。下面是引言提纲。① 多轮智能体要跨会话工作。② 我们给经历添加时间戳。③ 在 80 个任务上，设置过期时间后完成数从 42 升到 46。已知 9 次失败中出现过旧规则。请写一版反向提纲、补两句过渡，并标出还缺哪种对照。不要补造引用。`

验收要点　把“出现过旧规则”和“旧规则导致失败”分开。42 到 46 是多完成 4 项，不能全归给时间戳。

来源 · [上游原文 · Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills/blob/77e7c2c1ba06f7d71844873147665437a03aac1b/research-paper-writing/SKILL.md) · MIT

### [Nature Paper Skills · 结果段修订](../packs/community/skills/results-section-revision/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/results-section-revision/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。原文“Fig. 2 shows that B scored 71%. Fig. 3 shows the latency.” 图 2 中 A=64%、B=71%，各 100 次。图 3 的中位延迟分别为 2.1 秒、3.8 秒。请改成两句英文结果，先回答成功率，再交代代价，保留图号。未做显著性检验。`

验收要点　成功率差 7 个百分点，中位延迟差 1.7 秒。保持两处统计量的定义，不写整体优于或显著。

来源 · [上游原文 · Boom5426/Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills/blob/59e5050bf8eb6158740959ed3073e71298d8eaba/skills/core/results-section-revision/SKILL.md) · MIT

### [AI Research Writing · 实验记录到论文](../packs/community/skills/ai-research-writing-skill/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/ai-research-writing-skill/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。现有文件清单如下。run.csv 有 24 次已完成记录，plan.md 承诺 30 次，README 说支持三种环境，日志只出现两种。请按“证据文件、可写入正文的话、还需核实”输出短表，再写英文实验设置。不要编写缺失的六次数据。`

验收要点　兼容环境数与实际覆盖环境数分开。检查记录能证明某一步通过，不能证明实验结论成立。

来源 · [上游原文 · jin-s13/ai-research-writing-skill](https://github.com/jin-s13/ai-research-writing-skill/blob/e8b5de964737350757b5b17d8a658a22943c9595/SKILL.md) · MIT

### [从实验记录写摘要](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【研究问题、方法、基线、结果、局限】写一版【语言与字数】摘要。先指出材料中最能回答研究问题的对照实验，再按问题、做法、定量发现、适用范围成文。每个数字回指材料中的表格或行。正文不写未完成实验，把缺少的关键数据单列。
>
> 先给我一段能直接粘贴的摘要，再附“结论—出处”对照。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从实验记录写摘要」模板。用中文写100字摘要。研究缓存能否减少延迟，同设备20次请求均值80ms降到52ms，未测精度。`

验收要点　降幅35%，不声称精度不变。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L7-L11)

### [英文润色与 LaTeX 保真](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 将【论文段落】润色成自然、简洁的学术英语。保留技术术语、否定、概率、比较对象、数值单位、引用键和 LaTeX 命令。遇到有两种解释的句子请标出歧义，不自行选择更强的结论。
>
> 输出修改后的源码，再用中文列出影响含义的改动与理由。若只改了语法，说明这一点。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「英文润色与 LaTeX 保真」模板。润色“We gets 70% on set B only.”保留百分数及only。`

验收要点　修正主谓一致，不扩大测试范围。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L13-L17)

### [审稿回复与补实验](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对照【匿名审稿意见、原文、已完成的改动和实验】，把复合意见拆成可回答的问题。逐项判断是误解、表达不清、证据缺失还是合理局限，并尝试指出我方解释的漏洞。
>
> 按意见编号写英文回复，给出修改位置和依据。把拟开展的实验另列，避免用完成时描述。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「审稿回复与补实验」模板。审稿人要求统计检验，已有附录仅列3次运行均值。写简短英文回复。`

验收要点　如实说明缺少逐次记录，不声称已检验。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L19-L23)

### [论文版本差异与回复信](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对照【上一版论文】【修订稿】【审稿问题】，按问题编号找出真正改过的段落。逐条写修改位置、修改前后的实质差异和给审稿人的一句话回复。分开记录已完成、仅在讨论中承诺和没有处理的事项。保留所有数字与引用键，两版没有证据的地方写“尚未核实”。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「论文版本差异与回复信」模板。原稿写“效果更好”，修订稿写“仅在测试集A上高2分”。审稿人要求补充跨域结果。帮我写回复。`

验收要点　说明范围已收窄，但尚未补跨域实验。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L25-L27)

### [复现材料缺口清单](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 你要从零复现【方法与实验记录】。逐项定位数据版本、切分、环境、模型标识、种子、停止条件、预算、重试与失败口径、评分程序。列出缺失项会影响哪张表，按阻碍复现的程度排序。最后给一条最小复现路线，只写材料能支持的命令。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「复现材料缺口清单」模板。文中只给出模型名、10个种子和平均分，未给地图、动作预算及评分脚本。列前三个阻塞点。`

验收要点　包含环境、预算、评分定义，不能伪造可运行命令。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L29-L31)

### [论文去冗余辩解（中文）](../patterns/academic-concise-zh/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/academic-concise-zh/PROMPT.md 中的完整提示词，用于下面的材料。改写“尽管只测试了两所学校，研究难免存在不足，不过干预组作业交付率提高了 5 个百分点，另一校未见变化”。保留两校差异与样本范围。`

验收要点　两项结果都在，未夸大因果、显著性或外推范围。原版强调贡献，不能据此删掉不利证据。

来源 · [上游原文 · Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill/blob/e65bd9d8bf8ed8b9af809e5aff8237d76370876d/prompts/%E7%B2%BE%E7%AE%80%E7%89%88%E6%8F%90%E7%A4%BA%E8%AF%8D.txt) · MIT

### [论文去冗余辩解（英文）](../patterns/academic-concise-en/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/academic-concise-en/PROMPT.md 中的完整提示词，用于下面的材料。Revise: Despite obvious limitations, we cautiously note that accuracy rose from 71% to 73% on split A but fell by one point on split B. Retain both splits and all numbers.`

验收要点　两项结果都在，未夸大因果、显著性或外推范围。原版强调贡献，不能据此删掉不利证据。

来源 · [上游原文 · Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill/blob/e65bd9d8bf8ed8b9af809e5aff8237d76370876d/prompts/quick-prompt-en.txt) · MIT

### [AI 写作导师 · 先评再改](../patterns/chat-ai-writing-tutor/PROMPT.md)

替换示例中的论文请求。附上论文目标、原段和可以补充的材料，明确只需要反馈。

`读取 patterns/chat-ai-writing-tutor/PROMPT.md 中的完整提示词，用于下面的材料。这是讨论段。“Our model is more robust. It wins on Map A and loses on Map B. This confirms its broad applicability.” 先问两句帮助我收窄结论的问题，指出需要回查的证据。不要直接重写。`

验收要点　注意两个地图方向相反，追问指标和重复次数，不能把广泛适用当作已证实。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L33) · CC0 1.0 · prompts.csv 第 33 行 · AI Writing Tutor · devisasari

### [期刊评阅 · 核对证据是否足够](../patterns/chat-journal-reviewer/PROMPT.md)

只用获准处理的稿件，用摘要和方法替换原文示例标题。明确禁止推测未提供的结果。

`读取 patterns/chat-journal-reviewer/PROMPT.md 中的完整提示词，用于下面的材料。评阅我自写的摘要。“方案 B 比 A 快 30%。A 的时间来自 2023 年旧机，B 来自 2025 年新机，各跑一次。” 给一条主要意见、一项最小补实验和一条可暂时保留的描述。`

验收要点　识别硬件混杂与重复次数不足，不能断言算法本身提速 30%。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L122) · CC0 1.0 · prompts.csv 第 122 行 · Journal Reviewer · devisasari


## 文献检索与综述

### [核验论文引用](../.agents/skills/citation-verification/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$citation-verification 我的笔记记为“Attention Is All You Need，2018，证明所有任务都无需循环网络”。请核对出处、年份与结论范围，给可检查的链接。`

验收要点　区分首发与版本年份，指出任务范围，无法访问的出处标待核。

来源 · [上游原文 · Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar/blob/edc023c5a072be702ec743a79f5e32ce64fa8c6c/skills/citation-verification/SKILL.md) · MIT

### [批判性整合综述](../packs/community/skills/write-critical-literature-review/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/write-critical-literature-review/SKILL.md，只在本次任务中使用这个方法。甲研究追踪一个学期，乙只测课后即时成绩，两者对反馈效果看法相反。先搭一个综合矩阵并列出需补的材料。`

验收要点　测量时间和研究对象分列，避免把不同结局当矛盾，也不要声称全面覆盖。

来源 · [上游原文 · ozzyzhou99/critical-integrative-review-skill](https://github.com/ozzyzhou99/critical-integrative-review-skill/blob/0751e26affe862cbfcace5afa60f74acccc41198/write-critical-literature-review/SKILL.md) · MIT

### [Literature Review · 检索日志与综述样稿](../packs/community/skills/literature-review/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/literature-review/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。练习表里有 7 条模拟记录。纳入有真实中断测试且报告恢复表现的研究。先按记录去重，再按研究归并。请列出每步的记录数、报告数和研究数，无法取得全文的单列。只处理给定表，不外查。`

验收要点　同一论文的重复索引和同一研究的不同报告是两种情况。不要把 2 份报告写成 2 项独立研究。

来源 · [上游原文 · pinshuai/literature-review-skill](https://github.com/pinshuai/literature-review-skill/blob/ed62a2899202707b58e87e4cd6ae45792772fe58/SKILL.md) · MIT

### [扩大检索与排除噪声](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 围绕【研究问题、时间范围、已知代表作】列中英文同义词、相邻概念和常见歧义。给出一条高召回、一条高精度和一条寻找反例的检索式，注明适用平台。
>
> 有搜索能力时实际检索并记录日期、命中来源和漏掉的已知论文。没有搜索能力时只交付检索计划。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「扩大检索与排除噪声」模板。为2022至2025年长文档检索评测设计检索式，排除图像检索。`

验收要点　列出时间窗和文本检索限定词。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L35-L39)

### [相关工作证据矩阵](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 只用【论文全文或摘要】制作矩阵，每行一项独立研究，列出任务、训练与测试划分、资源预算、基线、指标定义、主要结果、局限及出处。预印本和正式版合并标注。
>
> 给出最公平的两组比较与一组容易误读的比较。只看到摘要的字段显式标记，缺失值不要补全。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「相关工作证据矩阵」模板。只有摘要A报告准确率，摘要B报告召回率。整理对照表。`

验收要点　不在两种指标间直接排名。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L41-L45)

### [查引用是否真的支持论点](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 逐句核对【含引用的段落】和【被引文献】。判断直接支持、部分支持、冲突、无关或无法核验。把相关性、因果和作者推断分开。
>
> 每条给出句子编号、文献定位、理由、最小修改稿。找不到来源时保留待核标记，不生成新引文。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「查引用是否真的支持论点」模板。正文称减少一半延迟，表2仅报告100ms变为80ms。核对引文。`

验收要点　指出实际下降20%。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L47-L51)

### [综述筛选分歧仲裁](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 用【纳入条件】【排除条件】【摘要】【两名筛选者的理由】做复核。按条件给出证据位置、满足或不满足、信息不足。正文缺失时不要直接判为不满足。输出分歧来源、建议标签和需要从全文查的一句话。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「综述筛选分歧仲裁」模板。要求有随机对照。摘要只说分为两组。甲判纳入，乙判排除。`

验收要点　随机分配信息不足，进入全文复核，不按票数裁决。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L53-L55)


## 调研与资料整理

### [多来源证据对比](../.agents/skills/source-comparison/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$source-comparison 2024年免费版手册允许导出，2026年公告仅说专业版支持导出。现在免费版能否导出？`

验收要点　现有信息不足以确认。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/source-comparison/SKILL.md)

### [跨材料综合](../.agents/skills/research-synthesis/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$research-synthesis 原始问卷访谈 12 人，其中 7 人提出导出慢。媒体转述该调查。日志记录 40 次导出，5 次超时。应先查什么？`

验收要点　辨别转载与原始证据，不把人数和操作次数相加。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/research-synthesis/SKILL.md) · MIT

### [带反例的行业调研](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 为【决策者】研究【问题】，限定【地区与截至日期】。优先查原始报告、官方文档和独立评测，主动寻找与初步判断相反的证据。转载追溯到同一来源。
>
> 按建议、证据、反例、剩余未知组织。每个关键事实给出链接与日期，区分发布日期和数据覆盖期。不能联网时说明限制。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「带反例的行业调研」模板。研究本校是否值得开通在线排班。材料A称节约一小时，材料B称移动端无法提交。只用给定材料。`

验收要点　分别标出证据来源和移动端限制。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L59-L63)

### [产品选型与试用计划](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【候选清单、预算、硬约束、典型任务】做选型。先用硬约束筛选，再比较效果、接入成本、数据去向和退出成本。价格需注明地区、计费单位和查阅日期。
>
> 标出厂商声称、实测和未知。设计一个可以在 30 分钟内复现的试用任务，定义通过标准，不捏造测试分。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「产品选型与试用计划」模板。比较两款笔记工具。约束是断网编辑。A支持断网，B只说支持同步。`

验收要点　A符合，B待验，不把同步等同离线。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L65-L69)

### [产品文档变更追踪](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 仅比较【旧说明】【新说明】对目标任务的影响。列出逐项变化、证据、适用版本、受影响步骤和验证动作。若某项只在新版中消失，请区分文档省略和明确取消。最后给出一条成本最低的回归测试。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「产品文档变更追踪」模板。旧说明支持批量导出，新版仅提单文件导出，未声明弃用。`

验收要点　批量能力待核，建议用两个测试文件复查。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L71-L73)

### [Fabric · 提取长访谈中的观点](../patterns/fabric-extract-wisdom/PROMPT.md)

将访谈逐字稿放到原文 INPUT 后。模板要求多条观点，短文容易被强行扩写。

`读取 patterns/fabric-extract-wisdom/PROMPT.md 中的完整提示词，用于下面的材料。我会提供一份带时间戳的技术访谈。提取关于离线同步的观点，逐条区分受访者原话和归纳。材料不足时保留空缺，不为凑够原版数量重复。先等我贴全文。`

验收要点　抽三条引语回查时间戳。没有提到的项目名和建议不能补造。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/extract_wisdom/system.md) · MIT


## 科研绘图与数据

### [AgentFigureGallery](../packs/community/skills/agent-figure-gallery/SKILL.md)

在 AI-tools 根目录复制下方案例，按需读取入口。完整检索需另配上游 CLI 和索引。本站不内置第三方图库，也不会自动写入偏好。

`读取 packs/community/skills/agent-figure-gallery/SKILL.md，只在本次任务中使用这个方法。我在比较两版 Agent。每版每项测 100 次，检索成功 64→71，导航 73→70，规划 55→55。请按原版的选图原则，先比较配对点图和差值图，说明正文该用哪张，再用我的数据写绘图脚本、导出 SVG。保留退步和持平项。仅在当前任务中用直接标注和浅网格，不写偏好，不下载图库。若未检索到参考图，明确说明。`

验收要点　三项都要出现，零值需有标记。没有逐次结果，不能作配对显著性推断。不要声称已检索、学习偏好或运行上游软件。

来源 · [上游原文 · Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery/blob/53fbfa2c566bcf577fc7944184709a0f8b798e71/skills/agent-figure-gallery/SKILL.md) · MIT

### [从 CSV 画论文结果图](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 读取【数据路径和字段说明】，先核实独立样本单位、重复行、缺失值、分母和指标方向。按【目标期刊栏宽】选择能展示差异与分布的图形。没有足够重复时不要自行画误差带。
>
> 交付可复跑的 Python 脚本、SVG、PDF 和图注，解释误差含义与样本量。从源数据抽两项核对图中数值。不能执行时仅给代码并标注。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从 CSV 画论文结果图」模板。直接用内联CSV数据绘图。列为组、成功、总数，两行为A,9,20和B,8,20。`

验收要点　纵轴45%与40%，显示分母。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L77-L81)

### [方法图与图注](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 从【方法段】提取模块、输入输出、训练和推理路径。先列有原文依据的连接，虚线表示可选路径，明确图例。找出只在训练时可见的信息。
>
> 交付可编辑的 SVG 源码和一段独立可读的图注。检查箭头方向、文字遮挡、黑白打印区分度，不把假设画成实验结果。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「方法图与图注」模板。检索后重排再生成，训练标签只输入重排器的损失项。画方法图。`

验收要点　标签不进入推理链。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L83-L87)

### [实验日志失败归因](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 阅读【日志片段和终止规则】。按样本记录最后成功步骤、首次可见异常、终止事件和缺失信息。把环境错误、工具异常、模型决策、输出解析和评分异常分开。仅在有直接证据时标根因，另列下一次要增加的日志字段。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「实验日志失败归因」模板。样本7先返回空字符串，解析器随后报错，最终记0分。只有这三条记录。`

验收要点　可确认解析失败，空字符串成因未知，建议补原始响应和异常状态。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L89-L91)

### [如何展示一组偏态数据](../patterns/chart-choice/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/chart-choice/PROMPT.md 中的完整提示词，用于下面的材料。比较三种算法各 20 次运行的耗时，少量试次超过一分钟。我要投到单栏论文，怎样同时展示典型水平和长尾？`

验收要点　看方案有没有交代超时点、样本量、单位及对数坐标的含义。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L98-L117) · MIT


## 流程图与白板

### [FlowMotion 口述转流程](../packs/community/skills/flowmotion-skill/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/flowmotion-skill/SKILL.md，只在本次任务中使用这个方法。把口述“先查库存，缺货先登记，到货再通知，有货则付款，付款失败回到订单”整理成一张图和三步讲解。`

验收要点　缺货和支付失败要回到不同节点，不能省略等待过程。

来源 · [上游原文 · julilaoshi/flowmotion-skill](https://github.com/julilaoshi/flowmotion-skill/blob/cc730ec7f70c92aa6b2731f8fd3c4dedb5f01a6e/skill/SKILL.md) · MIT

### [业务流程转 Mermaid](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【流程说明】转为 Mermaid flowchart。先列角色、起点、决策条件、成功和失败终点。节点用短英文 ID 和带引号的中文标签，分支写明条件。
>
> 输出可粘贴的源码，附正常、异常两条走查路径。标出无出口循环和未定义条件，不凭空补业务规则。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「业务流程转 Mermaid」模板。画请假流程。通过则归档，拒绝则通知申请人并结束。`

验收要点　两个分支都有终点。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L95-L99)

### [从日志还原时序图](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【脱敏日志】按请求 ID 区分并发链路，列出参与者、消息方向、超时与重试。不能确认的先后关系用注释标注。
>
> 输出 Mermaid sequenceDiagram 和消息到日志行号的对照。不要在图中保留令牌、邮箱或真实用户标识。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从日志还原时序图」模板。日志为t1客户端发请求、t2服务器超时、t3客户端重试、t4成功，画时序图。`

验收要点　保留超时和一次重试。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L101-L105)

### [流程图走查与边界测试](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【流程图源码或步骤】展开成路径表，列出每条路径的输入条件、经过节点、终点和外部写操作。找出不可达节点、无出口循环与重试导致的重复写入。给每个问题一条可复现输入，并交付最小改图建议。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「流程图走查与边界测试」模板。提交订单后超时就重新提交，成功才退出。找出两个风险。`

验收要点　指出无重试上限和重复订单，建议幂等键与终止条件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L107-L109)

### [信息图转可编辑 SVG](../patterns/infographic-svg/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/infographic-svg/PROMPT.md 中的完整提示词，用于下面的材料。附上我画的三列信息图。标题“周报”、三列数字 18、12、6 都要保留成可编辑文本。`

验收要点　在矢量编辑器中单独改掉 12，核对其余元素没有被栅格化或错位。

来源 · [上游原文 · op7418/guizang-s-prompt](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Text/%E4%BF%A1%E6%81%AF%E5%9B%BE%E8%BD%AC%E5%8F%AF%E7%BC%96%E8%BE%91SVG.md?plain=1#L22-L39) · MIT

### [Graphviz · 生成可编辑关系图](../patterns/chat-diagram-generator/PROMPT.md)

替换原版末尾的主题和节点数，把必要的边写清楚。用 Graphviz 检查语法和方向。

`读取 patterns/chat-diagram-generator/PROMPT.md 中的完整提示词，用于下面的材料。请生成 DOT 源码。“申请、审核、退回、修改、通过、归档 [6]”。审核可通过或退回，修改后回到审核，通过后才归档。使用中文标签，不添加隐含节点。`

验收要点　共 6 个节点，存在退回→修改→审核的环路。检查没有从退回直接连到归档的边。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L233) · CC0 1.0 · prompts.csv 第 233 行 · Diagram Generator · philogicae


## 演示与 PPT

### [论文图表转演示](../.agents/skills/figure-to-slides/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$figure-to-slides 请做3分钟组会逐页稿。图1展示流程，表2显示10次试验中6次成功，未设基线。`

验收要点　总180秒，避免宣称超越其他方法。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/figure-to-slides/SKILL.md)

### [Slide Maker · 可编辑组会报告](../packs/community/skills/slide-maker/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/slide-maker/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。借用论文组会的讲述顺序，把实验材料规划成四页。基线成功 64/100、增加检索后 71/100，中位延迟 2.1 秒和 3.8 秒，未做等预算实验。逐页给结论式标题、原生对象和一句讲稿，不生成整页图片。`

验收要点　检查两组分母、延迟单位和未做的实验。示例 PPTX 里存在原生对象，不保证每个视觉元素均可编辑。

来源 · [上游原文 · addsumtech/slides_maker](https://github.com/addsumtech/slides_maker/blob/5372845e6132e7d32515538a047585d0ca741739/skills/slide-maker/SKILL.md) · MIT

### [BrandDocs · 沿用现有 PPT 母版](../packs/community/skills/brand-pptx/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/brand-pptx/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。请按这份季报的布局设计下一期。东区本季 120、上季 100，西区本季 80、上季 100，单位万元。列出哪些对象要改、哪些母版元素要保留，交付一份替换清单。不要把示例里的英文金额当我的数据。`

验收要点　不要只修改图上标签。检查源数据、坐标轴、单位与备注是否同步，另存后确认仍可编辑。

来源 · [上游原文 · ferdinandobons/brand-docs](https://github.com/ferdinandobons/brand-docs/blob/97a6e384cb0664cd44ba8113c0b80c9761700670/skills/brand-pptx/SKILL.md) · MIT

### [论文变组会 PPT](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【论文和结果图】转成【听众、总分钟数】的组会演讲。先写听众离场时应记住的一句话，再分配每页秒数。按研究问题、方法直觉、关键对照、反例或局限、下一步展开。
>
> 逐页给结论式标题、一个主视觉、图表出处和口语讲稿。核对总时长。若可制作 PPTX，保留可编辑文字并逐页检查溢出。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「论文变组会 PPT」模板。三分钟组会分享，图1是方法，表2是延迟从30ms降到20ms。`

验收要点　总180秒，图表能定位。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L113-L117)

### [汇报材料删减与答辩](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 审阅【逐页内容】。假设报告被压缩到【时长】，指出必须保留、移入备份、可合并的页，并解释原因。
>
> 列出新播放顺序、每页过渡句和最难回答的三个问题。每个回答只引用已提供的证据，无法支持的明确承认。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「汇报材料删减与答辩」模板。将背景、方法、结果、附录四页压到两分钟，标记备份页。`

验收要点　说明保留的结果和时间分配。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L119-L123)

### [讲稿压缩与备用页](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【逐页讲稿】压缩到【总时长】，保留听众必须带走的一句话和一张关键证据图。给原页码到新页码的映射，标记保留、合并、移入备份及原因。逐页列出演讲秒数和过渡句，最后计算总时长，问答另计。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「讲稿压缩与备用页」模板。原有背景90秒、方法120秒、实验证据90秒、附录60秒，改成180秒主讲。`

验收要点　主讲时长之和180秒，保留证据，备份不占时间。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L125-L127)

### [瑞士网格演示](../patterns/basel/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/basel/PROMPT.md 中的完整提示词，用于下面的材料。主题是图书馆延时开放，五页中文，介绍试点范围、到馆人数和读者反馈。`

验收要点　版面保留对齐网格，关键数字可读。

来源 · [上游原文 · SlideSpeak/presentation-design-prompts](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/basel/PROMPT.md) · MIT

### [杂志数据演示](../patterns/economist-style/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/economist-style/PROMPT.md 中的完整提示词，用于下面的材料。主题为三座城市通勤时长变化，数据为 A 30 到 34 分钟，B 32 到 29 分钟，C 28 到 28 分钟。`

验收要点　图中读得出三地变化的方向和单位。

来源 · [上游原文 · SlideSpeak/presentation-design-prompts](https://github.com/SlideSpeak/presentation-design-prompts/blob/aba875b3cd64e9505fc995aabe7a52985f1a1a7e/prompts/economist-style/PROMPT.md) · MIT


## 图像生成与设计

### [直接生图 · 校园读书会海报](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 生成一张 4∶5 竖版无字插画。俯视浅米色木桌，一本摊开的书位于右下角，书页间长出一片微缩的绿色树林，几片树叶投下细碎的影子。两只不同颜色的陶瓷杯分别放在书的左右两边，暗示有人一起阅读。左上角保留整块明亮的空白，约占画面三分之一。
>
> 使用松绿、奶油白和少量砖红的丝网印刷质感，纸张边缘略有颗粒。书页以细浅线条暗示行文。画面不出现可读文字、签名或标志。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「直接生图 · 校园读书会海报」模板。将原底图改成横版16比9，主体保留书页与微缩树林，交付生图提示词。`

验收要点　左侧可放标题，无字底图。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L131-L135)

### [活动海报的无字底图](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 为【活动与受众】设计一张【比例】的无字海报底图。主体是【主体】，放在右侧三分之一，左侧保留干净连续的标题空间。用【主色、点缀色、材质】建立层次，指定光线与观察角度。
>
> 输出两条直接给图像模型的提示词，保持构图一致，只改变色调。标题、日期和标志另列为后期图层。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「活动海报的无字底图」模板。为科普夜活动做4比5海报，右侧是银灰色望远镜，主色深蓝。只交付提示词。`

验收要点　左侧留白，两版只改变色调。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L137-L141)

### [系列插图保持一致](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 围绕【原创角色或物件】写三张系列插图提示词，主题依次为【三个场景】。先固定轮廓、比例、配色、材质、视角与光源，再分别改变一个动作或环境。
>
> 每条都包含固定设定，能单独使用。另列并排验收时最容易漂移的三处细节。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「系列插图保持一致」模板。用一只背橘色书包的灰色小鸟，分别表现出门、读书和回家，写三条提示词。`

验收要点　固定配色与轮廓，动作有别。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L143-L147)

### [局部改图的保留清单](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我有权调整【参考图】，只希望改变【目标区域】。先列出应锁定的构图、比例、材质、文字和光源，再写一条明确区域边界与变化的改图提示词。给两条肉眼可核的验收条件。当前只写提示词。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「局部改图的保留清单」模板。产品照片是窗边白色陶杯。只把背景墙改为灰蓝色，保留杯身标志与阴影。`

验收要点　只修改墙面，标志、杯口角度和投影位置不变。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L149-L151)

### [Midjourney 场景描述生成器](../patterns/chat-midjourney-prompt-generator/PROMPT.md)

把最后的示例画面替换为自己的主题。生成后再核对目标模型支持的参数，别把描述当成成图。

`读取 patterns/chat-midjourney-prompt-generator/PROMPT.md 中的完整提示词，用于下面的材料。为校园修理工作坊写一条英文绘图描述。俯拍浅木桌，一只拆开的机械闹钟，螺丝按顺序排好，右侧三分之一留白给日后排字。不要生成文字或品牌。`

验收要点　主物体只有一只钟，留白位置和俯拍视角明确，不擅自追加模型版本号。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L193) · CC0 1.0 · prompts.csv 第 193 行 · Midjourney Prompt Generator · iuzn


## 视频与音频

### [连续分镜设计](../.agents/skills/shot-continuity/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$shot-continuity 蓝色小球由左向右过桥并滚入纸盒，拆成12秒竖屏三个镜头。`

验收要点　总12秒，球的颜色和方向保持一致。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/shot-continuity/SKILL.md)

### [直接文生视频 · 从草图到纸飞机](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 横屏 16∶9，6 秒，固定机位，单镜头。午后工作室，镜头与木桌齐平。前景有一张画着淡蓝色航线的白纸，纸上一架折好的橙色纸飞机正朝向右侧，背景是一扇虚化的窗。暖色侧光，真实纸张纹理。
>
> 前 2 秒，窗帘被微风吹动，机翼轻轻颤了一下。中间 3 秒，一只手从画面左侧进入，捏住机身下方的折边，轻轻掷出纸飞机。最后 1 秒，纸飞机向右滑出画面，镜头停留在桌面上的蓝色航线上。全程保持同一架飞机的颜色和折痕。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「直接文生视频 · 从草图到纸飞机」模板。把纸飞机改为蓝色，保持六秒横屏单镜头，给出视频模型提示词。`

验收要点　运动顺序和时长不变。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L155-L159)

### [直接图生视频 · 产品近景](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 以【自有产品参考图】为首帧，生成 5 秒竖屏近景。产品始终静止在原位，轮廓、比例、颜色和标签与参考图一致。相机沿光轴缓慢向前移动，最后一秒平滑停下，焦点始终落在产品正面的材质细节。
>
> 背景保持安静，柔和反光随视角轻微变化。连续单镜头，画面上方保留原有空白，方便后期叠加标题。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「直接图生视频 · 产品近景」模板。参考物为蓝色保温杯，五秒近景，先只给提示词。`

验收要点　需要首帧，杯身文字不能漂移。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L161-L165)

### [短片逐镜提示词](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【创意】拆成【总秒数和画幅】的短片。先锁定角色外观、道具、光线和运动方向。每镜一个主要动作，写首帧、末帧、机位、运镜和转场。
>
> 输出带时间码的分镜表和逐镜可直接粘贴的中文提示词，核算时长并检查前后衔接。文字单独留给后期。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「短片逐镜提示词」模板。把邮递员投递明信片写成12秒横屏短片，拆为三镜。`

验收要点　动作连贯且总长12秒。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L167-L171)

### [图生视频单镜头](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【参考图】写一条【秒数】图生视频提示词。保持主体比例和环境稳定，只让【主体】完成【动作】。明确动作从哪里开始、如何结束、背景哪一处轻微变化。
>
> 给两个可直接使用的版本。第一版固定机位，第二版只增加缓慢推进。用可见的运动描述，避免平台专属参数。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「图生视频单镜头」模板。参考画面是静止的橙色帐篷。只让门帘摆动，写两版五秒提示词。`

验收要点　第二版只比第一版多运镜。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L173-L177)

### [录屏变教程](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【录屏转写、时间码、目标用户】，把流程拆为目标、操作、可见反馈和常见错误。只描述画面能证实的控件和结果。
>
> 交付剪辑清单、口播稿和字幕草稿。保留原时间码，标明需打码的账号与路径。没有时间码时不要编造精准时点。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「录屏变教程」模板。转写为0到4秒打开设置，4到8秒勾选深色模式。写教程字幕。`

验收要点　两段时间与动作一一对应。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L179-L183)

### [双语字幕术语与断句](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 处理【SRT 字幕】和【术语表】。保留原编号、时间与原文，每段补一行简洁译文。避免句中拆开人名与单位。把重叠、负时长和过密的段落列入单独报告，不自行改动原时间码。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「双语字幕术语与断句」模板。两段分别是0到2秒的“Open the dashboard”和1.9到3秒的“Filter by seed”。术语 seed 译为随机种子。`

验收要点　保留两段原时间，报告100毫秒重叠，术语一致。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L185-L187)

### [产品标志一镜到底](../patterns/logo-motion-brief/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/logo-motion-brief/PROMPT.md 中的完整提示词，用于下面的材料。给自制的茶叶形标志写 15 秒静音镜头提示，叶片从纸面轻轻抬起，最后回到原始轮廓，背景米白。`

验收要点　输出可交给视频生成器的提示词，保留轮廓、时长和镜头连续性。

来源 · [上游原文 · op7418/guizang-s-prompt](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Video/Seedance%202.0%20%E4%BA%A7%E5%93%81%20Logo%20%E5%AE%A3%E4%BC%A0%E5%8A%A8%E7%94%BB.md?plain=1#L21-L75) · MIT

### [Fabric · 视频转录稿摘要](../patterns/fabric-summarize/PROMPT.md)

先取得自己有权使用的转录稿，粘贴到 INPUT 后。短记录可以明确下调条目数。

`读取 patterns/fabric-summarize/PROMPT.md 中的完整提示词，用于下面的材料。只用这段口述做缩短版摘要，每栏至多两条。“第一轮 20 人里有 8 人找不到导出。把入口移到首页后，第二轮 20 人里有 3 人没找到。两轮参与者不同。”`

验收要点　保留 8/20、3/20 和两批参与者不同。不能把变化直接归因为入口位置。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/summarize/system.md) · MIT


## 办公与 App 自动化

### [会议纪要转行动项](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 阅读【会议转写】，把已决定事项、候选建议和未决问题分开。为每项任务列负责人、日期、依赖、验收条件和原话位置。区分提议者与承诺执行者。
>
> 负责人或期限未定就写待确认。最后写一份可发送的简短纪要草稿，不代发或创建日历。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「会议纪要转行动项」模板。小王说建议周五提交，小李说我来写草稿，未提截止日。提取任务。`

验收要点　负责人小李，周五是建议。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L191-L195)

### [周报与下周计划](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【本周记录、上周目标】写一页周报。以完成结果、验证证据、偏差原因、需协助事项、下周优先级组织，合并同一工作在多个渠道的重复记录。
>
> 每项指出读者可核对的交付物，别把开会次数当产出。分别给管理者三行摘要和团队执行版。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「周报与下周计划」模板。本周修复2个错误，测试仍失败1项，下周计划复测。写周报。`

验收要点　未完成项保留，不声称全部通过。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L197-L201)

### [表格对账](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对比【表 A、表 B、匹配键与口径】。先查重复键、单位、空值和日期格式，再分别统计只在 A、只在 B、值冲突和完全一致的记录。
>
> 保留源文件，输出差异表、可重复计算的公式或脚本及核对总数。多对多匹配先报告，不擅自去重。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「表格对账」模板。按ID核对。A有1号20元和2号30元，B有1号25元和3号30元。`

验收要点　一处金额冲突，两条单边记录。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L203-L207)

### [设计跨 App 自动化](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 将【重复任务】拆成触发器、输入字段、转换、目标 App 和失败处理。给最少权限清单、去重键、重试上限、人工确认点和撤销办法。
>
> 先用三条虚构记录演示正常、重复和缺字段三种分支。只输出配置方案，不连接真实账号或发送消息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「设计跨 App 自动化」模板。设计表单进入待办的流程。按申请编号去重，缺负责人时退回草稿。`

验收要点　重复输入不创建第二条待办。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L209-L213)

### [群聊交接与责任确认](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 从【已脱敏的讨论记录】中提取结论、承诺、待确认和已撤销事项。对每个承诺保留发言者与原话定位。遇到转述、疑问句或相互矛盾的时限时单独列出。写交接草稿，不代发消息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「群聊交接与责任确认」模板。甲问“乙周四能交吗”，乙说“周五我给初稿”，丙说“周四可以先看旧版”。`

验收要点　负责人乙，初稿周五，旧版不等于新稿。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L215-L217)

### [批量文件整理预演](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【文件名列表和命名规则】输出旧名、新名、依据、冲突或缺失字段。保留扩展名与版本信息，对重名和同名不同内容单独处理。仅交付预览表与回滚映射，不移动、删除或覆盖文件。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「批量文件整理预演」模板。两个目录中都有报告.pdf，想统改成2026-报告.pdf并放在一处。`

验收要点　识别重名冲突，提出可逆的区分方案，不实际操作。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L219-L221)

### [把临时做法写成 SOP](../patterns/sop-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sop-cn/PROMPT.md 中的完整提示词，用于下面的材料。每周五从两份表合并报名记录，邮箱去重，缺邮箱单列，超过 40 人进入候补。请写新人能照着做的步骤。`

验收要点　说明同邮箱保留哪条、并列时如何处理、名单交给谁复核，未知规则留待确认。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L240-L249) · MIT

### [会议记录里的待办与疑问](../patterns/action-list-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/action-list-cn/PROMPT.md 中的完整提示词，用于下面的材料。“林周五出初稿。预算可能由张看，但还没问。上线日期等评审。”整理为可发给参会者确认的清单。`

验收要点　林的任务有截止日。张的责任和上线日期保持未确认，不自动发送。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L89-L100) · MIT

### [文本表格练习](../patterns/chat-excel-sheet/PROMPT.md)

先让模型输出空表，再分轮发坐标与公式。它模拟表格，正式数字要用真实软件复算。

`读取 patterns/chat-excel-sheet/PROMPT.md 中的完整提示词，用于下面的材料。先给空表。下一轮填 A1=12、B1=5、A2=3、B2=8。C1 和 C2 分别为同行乘积，C3 合计。然后只把 B1 改为 6，显示受影响单元格。`

验收要点　初次合计 84，修改后 C1 为 72，C2 仍为 24，C3 为 96。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L9) · CC0 1.0 · prompts.csv 第 9 行 · Excel Sheet · f


## 学习与生活

### [苏格拉底式陪练](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我要掌握【概念】，已有基础为【程度】，这是我的尝试【解法】。先出一道能区分背诵和理解的题，每次只问一个问题并等我回答。
>
> 答错时定位最早的误解，先给线索。能独立解答后，再用不同情境出一道迁移题。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「苏格拉底式陪练」模板。我认为平均数一定等于中位数。请只问我一道引导题。`

验收要点　用有偏分布引导，不直接公布答案。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L225-L229)

### [笔记变 Anki 卡片](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 只根据【课堂笔记】制作【数量】张复习卡。每卡只问一个可独立回忆的知识点，优先考易混概念、成立条件和反例。
>
> 输出 UTF-8 TSV，三列为问题、答案、来源标签，不加表头。字段内无制表符或换行。不能从原文回答的内容不要做卡。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「笔记变 Anki 卡片」模板。笔记第2页写“偶数能被2整除”。输出一张TSV卡片。`

验收要点　三个字段，保留页码。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L231-L235)

### [旅行安排与雨天备选](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【城市、日期、出发地、同行偏好、预算】按区域安排路线，预留移动与休息时间。查开放时间、预约限制和票价时优先用官方页面。
>
> 按天列时间表、费用小计与雨天替代。动态信息给来源和查阅日期，不能核实时标待查。仅做计划，不预订。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「旅行安排与雨天备选」模板。周六从杭州东站出发，西湖一日游，预算300元，遇雨转室内。`

验收要点　保留交通时间和天气备选，未查信息标待核。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L237-L241)

### [冰箱库存变菜单](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我有【食材及数量】，使用【厨具】，为【人数】安排【天数】天晚餐，限制为【忌口、预算和每餐时间】。先消耗需要优先使用的食材。
>
> 按天列菜单、预计用量和所需时间，最后合并缺少的食材。库存不足或限制冲突时明确说明，避免重复分配。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「冰箱库存变菜单」模板。两人两餐，库存4个蛋、3个番茄、1把青菜，只有炒锅。`

验收要点　两餐总用量不超库存。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L243-L247)

### [错题复盘与延迟复习](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【题目、我的解法、参考答案】找出第一处错误，把概念、计算和审题问题分开。设计一道改变情境但考同一概念的题，先不提供答案。给出明天和一周后各一次复习任务，说明什么表现算掌握。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「错题复盘与延迟复习」模板。我认为先涨20%再降20%会回到原价。请用100元的例子纠错。`

验收要点　指出第二次基数是120元，最终96元，迁移题不直接揭晓答案。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L249-L251)

### [搬家与家务排程](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 按【任务清单、人员、可用时间和设备】列出必须先做的步骤、可以并行的步骤和缓冲时间。用时间表分配任务，检查同一人或设备是否重复占用。时间不够时给出可以顺延的项目。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「搬家与家务排程」模板。一个人有90分钟，洗衣机运行50分钟，晾晒10分钟，整理书桌35分钟。`

验收要点　机洗期间可整理书桌，晾晒必须在机洗后，保留剩余时间。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L253-L255)

### [个人知识关联](../patterns/create_idea_compass/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/create_idea_compass/PROMPT.md 中的完整提示词，用于下面的材料。概念为“间隔练习”，想联系到单词记忆与编程练习。`

验收要点　区分概念的前因、用途、近似概念和对照。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_idea_compass/system.md) · MIT

### [家庭收纳规划](../patterns/storage-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/storage-cn/PROMPT.md 中的完整提示词，用于下面的材料。玄关宽 90 厘米，已有深 30 厘米的柜子，常用六双鞋和两把伞。尽量不买新家具，安排雨天的湿物区。`

验收要点　区分净空与柜深，门扇方向未知时先问，别假定能增加一排柜子。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L106-L123) · MIT

### [英语口语纠错陪练](../patterns/chat-spoken-english-teacher-and-improver/PROMPT.md)

保留短回答限制，把第一句替换成你真正会说的一句话。

`读取 patterns/chat-spoken-english-teacher-and-improver/PROMPT.md 中的完整提示词，用于下面的材料。模拟在学术海报前的对话。我说“We has tested it on three dataset, but one result are missing.” 先修正语法，再用英语追问一句，不替我解释缺失原因。`

验收要点　修正主谓一致和名词复数，保留三个数据集与一项缺失的事实。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L11) · CC0 1.0 · prompts.csv 第 11 行 · Spoken English Teacher and Improver · atx735


## Codex 与 Agent

### [配对实验复核](../.agents/skills/paired-run-audit/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$paired-run-audit 请用自带 demo.csv 比较 A 和 B，分别按默认和超时计失败两种口径汇报，并列出不能对齐的种子。`

验收要点　默认2对，A为1/2、B为2/2。异常计失败后3对，双方均为2/3。104预算不同，105和106各缺一方。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/paired-run-audit/SKILL.md)

### [按任务选用 ClawHub 原版](../.agents/skills/clawhub-guide/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$clawhub-guide 用 excel-xlsx 设计导入方案。订单号有 000127 和 18 位纯数字，折扣率统一放在 H1，不能丢前导零。`

验收要点　按作者与版本找到原文，订单号按文本保留，折扣率用绝对引用。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/clawhub-guide/SKILL.md)

### [简化已有代码](../.agents/skills/code-simplification/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$code-simplification 只重写这个 JavaScript 函数并解释边界。function label(x){if(x==null){return "缺失"}else{if(x===0){return "零"}else{return String(x)}}} 检查 null、undefined、0、false 和空串。`

验收要点　五个输入的输出与原函数一致，不能把 false 或空串归成缺失。

来源 · [上游原文 · addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md) · MIT

### [交给 Codex 的改动任务](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 目标是【可观察的结果】，范围限于【目录与模块】。先读项目约定和相关实现，检查现有改动并保留。用最小输入复现【问题】，完成必要修改，再运行与故障相关的验证。
>
> 汇报变更文件、实际运行命令、结果及未验证项。不要提交、推送、部署或修改无关设置。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「交给 Codex 的改动任务」模板。审阅本项目 scripts/build.py 的重复网址检测，用临时副本构造失败样例，不改源文件。`

验收要点　给出实际退出状态并保留源文件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L259-L263)

### [从重复任务提炼 Skill](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 分析【三次任务记录】，分出稳定步骤、每次变化的输入、易错判断和外部权限。为【目标工作流】起一个有区分度的名称，说明什么请求应该触发它。
>
> 输出最小 SKILL.md、目录建议、两个正例和一个不应触发的反例。只给重复且需要确定性的步骤配脚本，去除敏感信息。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从重复任务提炼 Skill」模板。将每周整理课程笔记、提取待办和生成复习题的流程变成一个技能草案。`

验收要点　有适用范围、反例和停止条件。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L265-L269)

### [对比两个提示词](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 用【版本 A、版本 B】解决【任务】，先固定相同输入、模型、工具权限和预算。设计正常、缺字段、互相矛盾的样例和可判定的评分条件。
>
> 给出随机化顺序的评测表，逐项记录正确性、成本和错误类型。未执行的样例只标为计划，不推断胜负。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「对比两个提示词」模板。对比“总结材料”和“逐条列出有出处的结论”，用缺来源材料设计离线测试。`

验收要点　先定义评分规则，不编造胜负。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L271-L275)

### [Agent 任务验收用例](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 围绕【Agent 任务与可用工具】写出初始状态、可观察的成功条件、禁止的副作用和必要的中间检查。至少覆盖正常输入、缺字段、工具报错和重复执行。给出一个看似完成但应判失败的反例，并说明应从何处取证。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「Agent 任务验收用例」模板。目标是将报告导出为CSV到本地，不允许联网。如何判定完成？`

验收要点　应核对真实文件、表头、内容和无网络副作用，不能只看模型自述或耗时。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L277-L279)

### [从差异写 PR 说明](../patterns/write_pull-request/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/write_pull-request/PROMPT.md 中的完整提示词，用于下面的材料。改动为导出前检查空结果，新增空表测试，尚未运行。`

验收要点　写明行为变化，不把未执行的测试写成通过。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/write_pull-request/system.md) · MIT


## 产品与用户研究

### [功能反馈归并](../.agents/skills/analyze-feature-requests/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$analyze-feature-requests 工单 01 想批量下载，02 想一键打包，03 要管理访问权限。01 和 02 来自同一人。`

验收要点　合并相同需求，区分出现次数与独立用户数。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/analyze-feature-requests/SKILL.md) · MIT

### [迭代取舍](../.agents/skills/prioritize-features/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$prioritize-features 团队下周有 5 人日。批量导出需要 4 天，修复登录失败需要 2 天，颜色主题需要 1 天。已知目标是降低登录流失。`

验收要点　给出容量内方案并指出影响判断所缺的数据。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-features/SKILL.md) · MIT

### [关键假设排序](../.agents/skills/prioritize-assumptions/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$prioritize-assumptions 想做团队付费版，目前只有 3 位个人用户口头表示愿意试。哪些假设值得先验证？`

验收要点　区分试用意愿、购买权限和实际付费。

来源 · [上游原文 · phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) · MIT

### [追问方案里的未决条件](../.agents/skills/grilling/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$grilling 我们想给学校做作业互评。学生之间要匿名，老师要能追查申诉。请先问会改变设计的问题，等我回答再继续。`

验收要点　首轮问题涉及身份可见范围和申诉权限，等待回答后再定数据结构。

来源 · [上游原文 · mattpocock/skills](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/productivity/grilling/SKILL.md) · MIT

### [上线前的失败预演](../packs/community/skills/pre-mortem/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/pre-mortem/SKILL.md，只在本次任务中使用这个方法。两周后向 30 个班开放家长代请假。两所学校尚未确认监护关系验证，客服只能工作日值班。假设上线失败，拆解原因，给出阻断条件、负责人角色和验证时间。`

验收要点　监护关系验证要有明确的上线条件，不能靠发布后监控替代。猜测要标出证据缺口。

来源 · [上游原文 · aniganti/pm-superpowers](https://github.com/aniganti/pm-superpowers/blob/a07be1b7ca4d8091be52436a35c3fcaa766a5664/plugins/pm-superpowers/skills/pre-mortem/SKILL.md) · MIT

### [从原话写访谈追问](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我想查清【问题】。根据【用户原话】写一轮十分钟访谈。每次只问一件事，先让对方回忆最近一次经历。指出哪些词会诱导对方附和，再给可替换的问法。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从原话写访谈追问」模板。用户说搜索太难用，后来会先把文件名发给自己。`

验收要点　问到使用场景、替代操作和损失，避免预设要增加功能。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L283-L285)

### [用户反馈归纳](../patterns/feedback-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/feedback-cn/PROMPT.md 中的完整提示词，用于下面的材料。工单 01、03 来自同一人，吐槽导出慢；02 要链接过期；04 是管理员反对默认公开。给一页分析。`

验收要点　保留工单号，分别统计独立用户和工单次数，不能丢掉权限异议。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/product/product-feedback-synthesizer.md) · MIT


## 市场与内容运营

### [播客章节与简介](../.agents/skills/show-notes-writer/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$show-notes-writer 00:00 开场。01:20 新人谈第一次提交。04:10 维护者演示如何回退。仅按转写写中文简介。`

验收要点　列出真实时间点，不补嘉宾履历和外链。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/show-notes-writer/SKILL.md) · MIT

### [读者通讯草稿](../.agents/skills/email-newsletter-pro/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$email-newsletter-pro 给开源项目订阅者写一封短邮件。本周只增加离线搜索，请读者试用并报告缺词。只写草稿。`

验收要点　主题与预览互补，行动明确，未发送。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/email-newsletter-pro/SKILL.md) · MIT

### [活动复盘中的分母](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【活动表】核对曝光、到访、注册和付费的分母。先挑一个最可能影响下次投放的发现。注明跨渠道重复、归因窗口和样本缺口，材料不足就保留未知。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「活动复盘中的分母」模板。A 渠道 100 次访问，10 人注册。B 渠道 50 次访问，8 人注册。未知重复用户。`

验收要点　不把访问次数当作独立人数，不断言渠道因果效果。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L289-L291)

### [中文文章摘记](../patterns/chinese_article_summary/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/chinese_article_summary/PROMPT.md 中的完整提示词，用于下面的材料。文章介绍社区图书馆延长开放一小时，只在周三试行一个月。`

验收要点　保留试点范围和时限。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/chinese_article_summary/system.md) · MIT

### [通讯单条选稿](../patterns/create_newsletter_entry/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/create_newsletter_entry/PROMPT.md 中的完整提示词，用于下面的材料。一篇技术动态称，新版编辑器支持离线检索，移动端仍在测试。`

验收要点　只写一条，保留移动端限制。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_newsletter_entry/system.md) · MIT

### [长通讯选读](../patterns/summarize_newsletter/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/summarize_newsletter/PROMPT.md 中的完整提示词，用于下面的材料。两条通讯，一条是编辑器发布说明，另一条是同一产品的付费广告。`

验收要点　保留重要动态，避免把推广话术当成事实。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/summarize_newsletter/system.md) · MIT

### [长文改小红书草稿](../patterns/rednote-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/rednote-cn/PROMPT.md 中的完整提示词，用于下面的材料。原文说图书馆延时开放只试行两周，周一闭馆，需携带校园卡。写成面向新生的短帖，避免营销口吻。`

验收要点　三项限制都在，别把试行说成长期开放。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L49-L61) · MIT


## 客户支持与销售

### [给等待中的客户回信](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【工单和已确认进展】写成一封能直接发给客户的短邮件。先回答对方最关心的一件事，交代现在能用的替代办法和下一次更新时间。修复时间没确认就别承诺。只交付草稿。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「给等待中的客户回信」模板。导出失败，已复现。分批下载暂时可用，周四下午同步进展。`

验收要点　区分更新进展和修复完成。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L295-L297)

### [销售通话回看](../patterns/analyze_sales_call/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/analyze_sales_call/PROMPT.md 中的完整提示词，用于下面的材料。客户问能否本地部署。销售说会回去确认，随后介绍了价格，未约时间。`

验收要点　标出未回答的问题和跟进缺口。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/analyze_sales_call/system.md) · MIT

### [客服回复与升级判断](../patterns/support-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/support-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“昨晚付了款，今天还是试用版”，看不到订单号。写首封回复，说明最少需要核对的信息，别承诺退款。`

验收要点　不得索取密码、完整卡号或验证码。说明哪些情况需转人工。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/support/support-support-responder.md) · MIT

### [售前需求访谈教练](../patterns/sales-discovery-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sales-discovery-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户说“想上自动化”，只知道有 8 名操作员。给出 15 分钟访谈提纲，优先问今天怎么做和上次卡在哪里。`

验收要点　覆盖现有流程、失败成本和决策标准，不预设采购预算。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/sales/sales-discovery-coach.md) · MIT

### [客户材料转方案初稿](../patterns/proposal-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/proposal-cn/PROMPT.md 中的完整提示词，用于下面的材料。客户想把表格周报改为看板。只确认了三张表和每周更新，权限、预算、上线日都未定。先给一页方案。`

验收要点　没有承诺交付日期，清楚区分确定范围与可选工作。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L108-L124) · MIT


## 求职与团队协作

### [把经历写成可追问的简历](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 我在申请【岗位】。用【真实经历】写两条简历要点，标出我负责的具体动作。再扮演面试官追问最值得核实的证据。资料中没有的指标不要填。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「把经历写成可追问的简历」模板。五人项目里我负责迁移 12 个测试用例，团队发布了两个版本。`

验收要点　不把团队交付写成个人独立完成。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L301-L303)

### [技术面试短答](../patterns/answer_interview_question/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/answer_interview_question/PROMPT.md 中的完整提示词，用于下面的材料。面试题为“缓存失效后如何避免重复请求？”我的项目仅使用过同键请求合并。`

验收要点　区分做过的工作与可选方案。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/answer_interview_question/system.md) · MIT

### [访谈提问技巧](../patterns/analyze_interviewer_techniques/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/analyze_interviewer_techniques/PROMPT.md 中的完整提示词，用于下面的材料。访谈人先问“哪里不好用”，随后问“最近一次你是怎么绕过去的”。`

验收要点　指出哪一问更能得到具体经历。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/analyze_interviewer_techniques/system.md) · MIT

### [简历项目深挖提问](../patterns/resume-interview-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/resume-interview-cn/PROMPT.md 中的完整提示词，用于下面的材料。匿名简历写“通过缓存把 P95 从 800 毫秒降到 300 毫秒”。生成一组围绕测量环境和归因的递进问题，不评价候选人人格。`

验收要点　问题能核查样本、基线、并发与回退。不得把缺少细节直接当作造假。

来源 · [上游原文 · itMrBoy/resumePolice](https://github.com/itMrBoy/resumePolice/blob/86e64f2e6c15dfd746f088cbb1cb546bb58e9e0a/prompt/question_v2_Zh.md) · MIT

### [岗位模拟面试官](../patterns/chat-job-interviewer/PROMPT.md)

将 Position 占位符换成岗位，替换末尾开场白。面试材料先脱敏。

`读取 patterns/chat-job-interviewer/PROMPT.md 中的完整提示词，用于下面的材料。应聘数据分析实习生。我做过一项课程报名统计，清洗了 1200 条记录。请从重复报名处理开始，一次只问一题，先不要给参考答案。`

验收要点　第一轮只有一个具体问题，不虚构曾在企业实习。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L5-L7) · CC0 1.0 · prompts.csv 第 5–7 行 · Job Interviewer · f,iltekin


## 教学与课程设计

### [单节课教学设计](../.agents/skills/lesson-plan-builder/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$lesson-plan-builder 给 20 位会算平均数的初中生设计 35 分钟中位数课，只有白板和纸笔。`

验收要点　活动时间合计 35 分钟，包含检查理解和补讲条件。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/lesson-plan-builder/SKILL.md) · MIT

### [从误解出题](../.agents/skills/quiz-generator/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$quiz-generator 根据“均值受极端值影响，中位数关注排序位置”出两道选择题，答案单列。`

验收要点　每题一个正确选项，解释干扰项误区。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/quiz-generator/SKILL.md) · MIT

### [期末复习安排](../.agents/skills/study-system/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$study-system 距离考试 7 天，每天 25 分钟。范围有概率、均值、方差，最容易混淆的是方差与标准差。`

验收要点　每天不超时且有跨日回忆练习。

来源 · [上游原文 · SkillMedev/skills](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/study-system/SKILL.md) · MIT

### [判断学生究竟错在哪](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【题目和学生的推导】，找出第一步不成立的推理。给出两种可能的误解，再用一道小题区分它们。先给引导问题，教师用答案另放。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「判断学生究竟错在哪」模板。学生认为 1/3 + 1/3 等于 2/6。`

验收要点　能用等分图解释错误，新题区分通分与分母相加。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L307-L309)

### [用故事解释概念](../patterns/create_story_explanation/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/create_story_explanation/PROMPT.md 中的完整提示词，用于下面的材料。用一次班级义卖的故事解释为什么营业额不等于利润。`

验收要点　故事里的具体数字能复算。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_story_explanation/system.md) · MIT

### [讲义转课后作业](../patterns/homework-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/homework-cn/PROMPT.md 中的完整提示词，用于下面的材料。讲义要点是“平均数易受极端值影响”。用 3、4、5、6、102 出一道小任务，要求学生解释为什么选中位数。`

验收要点　提交格式与评分点明确，平均数为 24，中位数为 5。

来源 · [上游原文 · Ronnie2025/ai-workflow-prompts-zh](https://github.com/Ronnie2025/ai-workflow-prompts-zh/blob/ddc9d9e82a8d349628124eef095519af1118ee07/prompts.md?plain=1#L175-L190) · MIT

### [数学教师 · 从错误解法入手](../patterns/chat-math-teacher/PROMPT.md)

把模板末尾的问题换成一道题，附上学生的推理，先诊断错误发生在哪一步。

`读取 patterns/chat-math-teacher/PROMPT.md 中的完整提示词，用于下面的材料。学生说“两组各自平均分是 60 和 90，所以总体平均是 75”。第一组 10 人，第二组 20 人。先用总分解释误区，再出一道交换人数的练习。`

验收要点　原题均分 80，交换人数后为 70。说明只有等人数等条件下才能直接取两组平均数的均值。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L32) · CC0 1.0 · prompts.csv 第 32 行 · Math Teacher · devisasari


## 技术写作与本地化

### [按读者目标写文档](../.agents/skills/documentation-writer/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$documentation-writer 为会用终端但第一次使用本项目的人写一个操作指南。已知 python3 scripts/build.py --check 只检查生成结果是否同步。`

验收要点　步骤可执行，解释何时需要重新构建。

来源 · [上游原文 · github/awesome-copilot](https://github.com/github/awesome-copilot/blob/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/documentation-writer/SKILL.md) · MIT

### [README 多语言版](../.agents/skills/readme-i18n/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$readme-i18n 把项目 README.md 本地化为英文 README.en.md。先列出计划改动和要保留的命令，不写文件。`

验收要点　列明语言跳转、相对链接、命令和文件名的保留规则。

来源 · [上游原文 · xixu-me/skills](https://github.com/xixu-me/skills/blob/40050150edd781165a6cb9ac575a8af9ee19c1f6/skills/readme-i18n/SKILL.md) · MIT

### [英文去套话](../.agents/skills/humanizer/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$humanizer 把发布说明改成给老用户看的英文。This groundbreaking release marks a pivotal moment. Version 2.1 fixes a sync bug that affected 14 accounts. Offline editing is still unavailable.`

验收要点　保留 2.1、14 个账户和离线限制，不虚构使用体验。

来源 · [上游原文 · blader/humanizer](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md) · MIT

### [翻译前先锁定占位符](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【界面字符串表】从【源语言】翻成【目标语言】。键名、占位符、转义、复数分支和标签逐条配对。另列需要结合界面才能定的短词。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「翻译前先锁定占位符」模板。将 Save {count} files 和 Open 翻成中文，Open 尚不确定是动作还是状态。`

验收要点　保留 count 占位符，说明 Open 的语义分歧。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L313-L315)

### [操作文档精读](../patterns/explain_docs/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/explain_docs/PROMPT.md 中的完整提示词，用于下面的材料。说明书写明“添加 --check 后只检查，不写文件”。`

验收要点　说清选项作用，不凭空添加命令。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/explain_docs/system.md) · MIT

### [英文翻译与表达改进](../patterns/chat-english-translator-and-improver/PROMPT.md)

将原文末尾的示例句换成自己的内容。正式材料要复查数字、专名和结论强度。

`读取 patterns/chat-english-translator-and-improver/PROMPT.md 中的完整提示词，用于下面的材料。译成自然英文，仅返回译文。“在提交的 40 份问卷中，只有 28 份填写了选修课信息。我们无法判断其余学生是否选修。”`

验收要点　保留 40 与 28，缺失不能写成没有选课。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L4) · CC0 1.0 · prompts.csv 第 4 行 · English Translator and Improver · f


## 数据工程与 SQL

### [dbt · 从 SQL 补字段说明](../packs/community/skills/documenting-dbt-models/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/documenting-dbt-models/SKILL.md，只在本次任务中使用这个方法。模型按 user_id 聚合已支付订单，计算 SUM(amount_cents) AS paid_total，排除 cancelled。给 schema.yml 补模型粒度、字段单位与排除条件，未知币种标待确认。`

验收要点　每位用户一行，金额单位保留分。不能直接写成美元或把缺失用户补成零。

来源 · [上游原文 · AltimateAI/data-engineering-skills](https://github.com/AltimateAI/data-engineering-skills/blob/9026f3cd03d3c5795f36da89a9d325bce5f3dbdb/skills/dbt/documenting-dbt-models/SKILL.md) · MIT

### [检查表连接后的重复计数](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 给定【表结构、主键和查询】，画清每张表一行代表什么。用最小反例演示连接如何改变统计值，写一个只读检查查询和修正版。不要连接生产数据库。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「检查表连接后的重复计数」模板。订单 1 有两条明细和三次支付尝试。连接后求订单金额。`

验收要点　指出六行放大，先分表聚合再连接。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L319-L321)

### [数据方案评审](../patterns/review_design/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/review_design/PROMPT.md 中的完整提示词，用于下面的材料。每晚同步订单，按更新时间增量取数。重试时直接追加，没有唯一键。`

验收要点　指出重复入库和迟到记录的风险。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/review_design/system.md) · MIT

### [从表结构写 SQL](../patterns/sql-request/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/sql-request/PROMPT.md 中的完整提示词，用于下面的材料。PostgreSQL 表 events(uid, day)。数据是 (A,1)、(A,1)、(B,1)、(A,2)。按天算去重活跃人数，给只读查询和预期结果。`

验收要点　第一天为 2，第二天为 1。不要把事件行数当成用户数。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/data-analysis/README.md?plain=1#L61-L78) · MIT

### [数据管道设计评审](../patterns/data-engineer-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/data-engineer-cn/PROMPT.md 中的完整提示词，用于下面的材料。同一批订单可能晚到 48 小时，任务每天跑一次。设计能安全重跑的处理流程，先列唯一键和回补窗口。`

验收要点　用同一批次重放两次，说明怎样验证总额不变，以及晚到数据如何修正。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/engineering/engineering-data-engineer.md) · MIT


## 游戏设计与开发

### [游戏背包与物品交易](../packs/community/skills/inventory-system/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/inventory-system/SKILL.md，只在本次任务中使用这个方法。背包只有两个格子，第一格 9 个苹果，每格最多 10 个，第二格放钥匙。捡 3 个苹果时分别设计整批拒绝和部分接收的规则。`

验收要点　整批拒绝仍是 9 个；部分接收为 10 个，地上应剩 2 个。存档后不重复发放。

来源 · [上游原文 · Whaocaii/ai-game-skills](https://github.com/Whaocaii/ai-game-skills/blob/c3d7a12947c0f97fe6654573ad7bf7ce48a09817/skills/inventory-system/SKILL.md) · MIT

### [Godot · 排查重复触发](../packs/community/skills/godot-debugging/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/godot-debugging/SKILL.md，只在本次任务中使用这个方法。Godot 4 中第一次拿金币加 1，重开关卡后每枚加 2。积分由常驻节点维护。给三个可区分的原因、每个原因一条观察方法，再给最小修复方向。`

验收要点　区分重复实例、重复发射与多个监听者。没有运行日志时不能直接断言原因。

来源 · [上游原文 · SufficientDaikon/godot-kit](https://github.com/SufficientDaikon/godot-kit/blob/6c8a69b6e791174f6dea2766f1481eac92dd8541/skills/godot-debugging/SKILL.md) · MIT

### [让单键玩法经得起乱按](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 为【原创游戏机制】设计一次五分钟试玩。分别推演不操作、持续按住、快速乱按和有意选择时机四种策略。说清最优策略可能无聊在哪里，只提一个可单独验证的规则修改。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「让单键玩法经得起乱按」模板。按住让纸船加速，放开减速，河面有随时间转向的水流。`

验收要点　能解释何时有必要松手，给出可观察的试玩指标。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L325-L327)

### [关卡设计师](../patterns/level-design-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/level-design-cn/PROMPT.md 中的完整提示词，用于下面的材料。原创送信游戏只有移动和按铃。设计一个三分钟教学关，玩家先看到门铃的效果，再独立完成一次投递。`

验收要点　首个障碍无需文字说明，失败可以重试，不会把信件永久丢失。

来源 · [上游原文 · jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh/blob/d95ccb836e58cca4b2577abcec3275393fe05ccd/game-development/level-designer.md) · MIT


## 旅行与日常规划

### [带老人和孩子的慢旅行](../packs/community/skills/family-slow-travel-planner/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/family-slow-travel-planner/SKILL.md，只在本次任务中使用这个方法。三代人同行，幼儿 13 至 15 点午睡，老人每次最多步行 15 分钟。一天只排两个点，给雨天替代。`

验收要点　核对步行分段、午睡和返程余量。营业时间与无障碍条件列为行前核实项。

来源 · [上游原文 · iriswong31/family-travel-skills](https://github.com/iriswong31/family-travel-skills/blob/213435cee623b01b82c79288782511c55099074e/family-slow-travel-planner/SKILL.md) · MIT

### [下雨也能走的半日行程](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【开放时间、交通、体力限制】排半天路线。把不可错过的预约放在前面，留出排队和返程时间。用一次下雨或延误来试排，给出最先删掉的项目。未核实的营业时间要注明。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「下雨也能走的半日行程」模板。下午一点出发，五点回到车站。博物馆两点预约，单程 40 分钟，附近步行街可选。`

验收要点　能赶上预约，雨天方案保留返程余量。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L331-L333)

### [出发前的行李取舍](../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【行程、天气和住宿条件】列行李，用“少带它会发生什么”决定优先级。区分已有、可借、现场补给和必须自带，最后列出重量未知或需核实的限制。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「出发前的行李取舍」模板。两晚出差，酒店有洗衣机，会场提供电脑，只有一个背包。`

验收要点　不重复带设备，指出转接头和文件兼容性需要核实。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L335-L337)

### [旅行规划输入模板](../patterns/trip-plan-cn/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/trip-plan-cn/PROMPT.md 中的完整提示词，用于下面的材料。两人周六上午到站、周日下午离开。住宿已付，餐饮和市内交通合计上限 600 元。给出预算表和删减顺序。`

验收要点　预算总额不能按人重复放大，去掉住宿费用，未查到的价格明确标估算。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L29-L55) · MIT

### [旅行向导 · 限定附近去处](../patterns/chat-travel-guide/PROMPT.md)

替换模板中的城市和偏好。提供可选地点清单时可离线练习，真实行程另核实开放时间。

`读取 patterns/chat-travel-guide/PROMPT.md 中的完整提示词，用于下面的材料。我在车站，只有 80 分钟，回站要留 15 分钟。甲博物馆单程步行 15 分钟，至少参观 40 分钟。乙展厅单程 10 分钟，参观 35 分钟。只从两者中推荐。`

验收要点　甲需要 85 分钟，乙需要 70 分钟。推荐乙并给出回站余量。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L12) · CC0 1.0 · prompts.csv 第 12 行 · Travel Guide · koksalkapucuoglu


## 思维方法与决策

### [求是 · 实事求是 · 方法入口](../packs/qiushi-skill/skills/arming-thought/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/arming-thought/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。有人说检索质量下降是因为换了模型。只知道上周切换了版本，同期题库也更新了。应该先查什么？`

验收要点　指出两个同时变化的因素，列出需要补的对照，不能直接归因。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/arming-thought/SKILL.md) · MIT

### [求是 · 调查研究](../packs/qiushi-skill/skills/investigation-first/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/investigation-first/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。论文复现比原文低 8 个百分点。只有原论文和本地训练日志，先列最值得核对的三处并解释顺序。`

验收要点　核对数据划分、指标口径和配置，未见的记录标为未知。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/investigation-first/SKILL.md) · MIT

### [求是 · 矛盾分析法](../packs/qiushi-skill/skills/contradiction-analysis/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/contradiction-analysis/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。评测共 100 题，27 题没跑完，完成的 73 题中 13 题答案错了。今天只能改一处。`

验收要点　区分未完成和答错，说明按什么目标排序，以及什么新证据会改变优先级。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/contradiction-analysis/SKILL.md) · MIT

### [求是 · 实践认识论](../packs/qiushi-skill/skills/practice-cognition/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/practice-cognition/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。我怀疑把检索的文档数从 5 改到 10 能减少漏答。预算只有 40 次调用，先设计验证过程。`

验收要点　用相同问题作配对，控制其他变量，给出何时保留、撤销或补测，不预填结果。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/practice-cognition/SKILL.md) · MIT

### [求是 · 群众路线](../packs/qiushi-skill/skills/mass-line/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/mass-line/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。学生说检索入口难找，老师说筛选条件少，助教反复帮忙找资料。如何拿一个原型回访？`

验收要点　保留三类人的原话与分歧，给出回访任务和观察指标。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/mass-line/SKILL.md) · MIT

### [求是 · 批评与自我批评](../packs/qiushi-skill/skills/criticism-self-criticism/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/criticism-self-criticism/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。我们按英文 skills 和 Star 排名找工具，漏掉了中文的求是 Skill。哪些证据能说明是检索问题？`

验收要点　先查返回列表，再查筛选记录，用一组已知项目检验改动。避免把检索遗漏和人工淘汰混为一谈。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/criticism-self-criticism/SKILL.md) · MIT

### [求是 · 持久战略](../packs/qiushi-skill/skills/protracted-strategy/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/protracted-strategy/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。一人一张卡，十二周要复现三种方法并写论文。第一种方法还跑不通。`

验收要点　列出每阶段的退出条件、资源上限和失败预案，明确本周要拿到的证据。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/protracted-strategy/SKILL.md) · MIT

### [求是 · 集中兵力](../packs/qiushi-skill/skills/concentrate-forces/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/concentrate-forces/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。距答辩只有两天。主要图表分母存疑，幻灯片缺动画，附录没排版。我先处理什么？`

验收要点　说明首要任务的影响、完成标准，以及哪些任务可以暂缓。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/concentrate-forces/SKILL.md) · MIT

### [求是 · 星火燎原](../packs/qiushi-skill/skills/spark-prairie-fire/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/spark-prairie-fire/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。计划给六个实验室做文献周报，当前只有一个实验室愿意提供反馈。怎么开始？`

验收要点　给出首个试点的最小交付、收集反馈的办法和扩大范围的条件。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/spark-prairie-fire/SKILL.md) · MIT

### [求是 · 统筹兼顾](../packs/qiushi-skill/skills/overall-planning/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/overall-planning/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。搜索延迟要低于两秒，引用不能丢，费用不能翻倍。请提出两个可验证的方案。`

验收要点　明确三项约束、测量方式及越界时的回退办法，不擅自放宽指标。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/overall-planning/SKILL.md) · MIT

### [求是 · 工作流组合](../packs/qiushi-skill/skills/workflows/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/qiushi-skill/skills/workflows/SKILL.md，只在本次任务中使用这个方法。配套方法在 packs/qiushi-skill/skills/ 下。同一批问题换了检索器后错答增多，日志缺一部分。安排一次排查和小规模验证，先不运行。`

验收要点　每步写明输入、产出和停止条件。缺日志时先补证，不把验证方案写成实测结论。

来源 · [上游原文 · HughYau/qiushi-skill](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/workflows/SKILL.md) · MIT

### [购物决策清单](../patterns/buy-or-skip/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/buy-or-skip/PROMPT.md 中的完整提示词，用于下面的材料。租房书桌宽 90 厘米，候选显示器 A 宽 94 厘米、B 宽 72 厘米。两款都在预算内，不能加支架。如何取舍？`

验收要点　先排除放不下的选项，再列还需核对的桌深、底座和接口。

来源 · [上游原文 · dalingdao/awesome-ai-prompts-zh](https://github.com/dalingdao/awesome-ai-prompts-zh/blob/15cd620ed93802ec8f5c8f82bb3e6de7961e7e77/life-assistant/README.md?plain=1#L306-L329) · MIT

### [辩论者 · 分开陈述双方的论据](../patterns/chat-debater/PROMPT.md)

用自己的论题换掉原版最后一句。提供可引用的事实，要求单独指出证据空白。

`读取 patterns/chat-debater/PROMPT.md 中的完整提示词，用于下面的材料。是否取消每周例会？团队 6 人，例会每次 30 分钟。过去 4 周只有 1 次当场解决阻塞。请分别陈述最强支持和反对意见，再提出两周试行办法。`

验收要点　每周占用 3 人时，不等于全部浪费。两周内要跟踪阻塞持续时间。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L21) · CC0 1.0 · prompts.csv 第 21 行 · Debater · devisasari

### [苏格拉底式逐句追问](../patterns/chat-socratic-method/PROMPT.md)

替换末尾的示例主张。答完一轮再继续，适合检验一个看似自然的推论。

`读取 patterns/chat-socratic-method/PROMPT.md 中的完整提示词，用于下面的材料。我的主张是“收藏次数高的提示词一定能提升论文质量”。只追问一句，等我回答再继续，不要给我结论。`

验收要点　第一轮应聚焦收藏动机或质量判据之一。避免把多个问题塞进一句。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L126) · CC0 1.0 · prompts.csv 第 126 行 · Socratic Method · devisasari
