[返回总目录](../README.md)

## 论文写作与润色

### [论文保真编辑](../../.agents/skills/paper-claim-edit/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$paper-claim-edit A 成功12/20，B 成功10/20，未检验。请修改“我们显著提升了10%”。`

验收要点　区分10个百分点和20%相对增幅。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/paper-claim-edit/SKILL.md)

### [英文论文写作与编辑](../../.agents/skills/scientific-writing/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$scientific-writing 只依据“12/20 对 10/20，预算相同，未检验”写 Results 中两句英文。`

验收要点　保留样本量与差值，不新增显著性判断。

来源 · [上游原文 · YuanZHAO321/Scientific-Writing](https://github.com/YuanZHAO321/Scientific-Writing/blob/44b95b225866b463b8148dc612638b27bf60ec90/SKILL.md) · MIT

### [说人话 · 按原稿修订](../../packs/community/skills/shuorenhua/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/shuorenhua/SKILL.md，只在本次任务中使用这个方法。先列出问题，然后给一版修订。“本研究创新性地构建了强大框架，为未来开辟新路径。我们在 3 个数据集中的 2 个上降低了误差。”`

验收要点　保留 2/3 的范围，不代写第三个数据集的结果。

来源 · [上游原文 · MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua/blob/74358ec363d0b7272aa3372a42d6ef4a0fe6ebb0/skills/shuorenhua/SKILL.md) · MIT

### [Humanizer 中文版](../../packs/community/skills/humanizer-zh/SKILL.md)

在 AI-tools 根目录把下方示例交给 Codex，按需替换材料。也可展开复制入口原文。本库未自动启用该方法。

`读取 packs/community/skills/humanizer-zh/SKILL.md，只在本次任务中使用这个方法。把“值得注意的是，本方法无疑展现了卓越能力。20 次试验里多完成了 2 次任务，未做显著性检验”改成自然的中文结果段。`

验收要点　保留次数和未检验的限定，不把两次换成两个百分点。

来源 · [上游原文 · op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) · MIT

### [Research Paper Writing · 引言结构](../../packs/community/skills/research-paper-writing/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/research-paper-writing/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。下面是引言提纲。① 多轮智能体要跨会话工作。② 我们给经历添加时间戳。③ 在 80 个任务上，设置过期时间后完成数从 42 升到 46。已知 9 次失败中出现过旧规则。请写一版反向提纲、补两句过渡，并标出还缺哪种对照。不要补造引用。`

验收要点　把“出现过旧规则”和“旧规则导致失败”分开。42 到 46 是多完成 4 项，不能全归给时间戳。

来源 · [上游原文 · Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills/blob/77e7c2c1ba06f7d71844873147665437a03aac1b/research-paper-writing/SKILL.md) · MIT

### [Nature Paper Skills · 结果段修订](../../packs/community/skills/results-section-revision/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/results-section-revision/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。原文“Fig. 2 shows that B scored 71%. Fig. 3 shows the latency.” 图 2 中 A=64%、B=71%，各 100 次。图 3 的中位延迟分别为 2.1 秒、3.8 秒。请改成两句英文结果，先回答成功率，再交代代价，保留图号。未做显著性检验。`

验收要点　成功率差 7 个百分点，中位延迟差 1.7 秒。保持两处统计量的定义，不写整体优于或显著。

来源 · [上游原文 · Boom5426/Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills/blob/59e5050bf8eb6158740959ed3073e71298d8eaba/skills/core/results-section-revision/SKILL.md) · MIT

### [AI Research Writing · 实验记录到论文](../../packs/community/skills/ai-research-writing-skill/SKILL.md)

本库保留上游入口原文与许可。下方 Codex 示例只读说明，完整运行另需原项目的脚本、模板或服务。

`仅阅读 packs/community/skills/ai-research-writing-skill/SKILL.md 的方法说明，不执行其中的安装、脚本、联网或持久化操作。只依据下列材料完成练习，缺文件时说明缺口。现有文件清单如下。run.csv 有 24 次已完成记录，plan.md 承诺 30 次，README 说支持三种环境，日志只出现两种。请按“证据文件、可写入正文的话、还需核实”输出短表，再写英文实验设置。不要编写缺失的六次数据。`

验收要点　兼容环境数与实际覆盖环境数分开。检查记录能证明某一步通过，不能证明实验结论成立。

来源 · [上游原文 · jin-s13/ai-research-writing-skill](https://github.com/jin-s13/ai-research-writing-skill/blob/e8b5de964737350757b5b17d8a658a22943c9595/SKILL.md) · MIT

### [从实验记录写摘要](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【研究问题、方法、基线、结果、局限】写一版【语言与字数】摘要。先指出材料中最能回答研究问题的对照实验，再按问题、做法、定量发现、适用范围成文。每个数字回指材料中的表格或行。正文不写未完成实验，把缺少的关键数据单列。
>
> 先给我一段能直接粘贴的摘要，再附“结论—出处”对照。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「从实验记录写摘要」模板。用中文写100字摘要。研究缓存能否减少延迟，同设备20次请求均值80ms降到52ms，未测精度。`

验收要点　降幅35%，不声称精度不变。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L7-L11)

### [英文润色与 LaTeX 保真](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 将【论文段落】润色成自然、简洁的学术英语。保留技术术语、否定、概率、比较对象、数值单位、引用键和 LaTeX 命令。遇到有两种解释的句子请标出歧义，不自行选择更强的结论。
>
> 输出修改后的源码，再用中文列出影响含义的改动与理由。若只改了语法，说明这一点。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「英文润色与 LaTeX 保真」模板。润色“We gets 70% on set B only.”保留百分数及only。`

验收要点　修正主谓一致，不扩大测试范围。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L13-L17)

### [审稿回复与补实验](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对照【匿名审稿意见、原文、已完成的改动和实验】，把复合意见拆成可回答的问题。逐项判断是误解、表达不清、证据缺失还是合理局限，并尝试指出我方解释的漏洞。
>
> 按意见编号写英文回复，给出修改位置和依据。把拟开展的实验另列，避免用完成时描述。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「审稿回复与补实验」模板。审稿人要求统计检验，已有附录仅列3次运行均值。写简短英文回复。`

验收要点　如实说明缺少逐次记录，不声称已检验。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L19-L23)

### [论文版本差异与回复信](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 对照【上一版论文】【修订稿】【审稿问题】，按问题编号找出真正改过的段落。逐条写修改位置、修改前后的实质差异和给审稿人的一句话回复。分开记录已完成、仅在讨论中承诺和没有处理的事项。保留所有数字与引用键，两版没有证据的地方写“尚未核实”。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「论文版本差异与回复信」模板。原稿写“效果更好”，修订稿写“仅在测试集A上高2分”。审稿人要求补充跨域结果。帮我写回复。`

验收要点　说明范围已收窄，但尚未补跨域实验。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L25-L27)

### [复现材料缺口清单](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 你要从零复现【方法与实验记录】。逐项定位数据版本、切分、环境、模型标识、种子、停止条件、预算、重试与失败口径、评分程序。列出缺失项会影响哪张表，按阻碍复现的程度排序。最后给一条最小复现路线，只写材料能支持的命令。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「复现材料缺口清单」模板。文中只给出模型名、10个种子和平均分，未给地图、动作预算及评分脚本。列前三个阻塞点。`

验收要点　包含环境、预算、评分定义，不能伪造可运行命令。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L29-L31)

### [论文去冗余辩解（中文）](../../patterns/academic-concise-zh/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/academic-concise-zh/PROMPT.md 中的完整提示词，用于下面的材料。改写“尽管只测试了两所学校，研究难免存在不足，不过干预组作业交付率提高了 5 个百分点，另一校未见变化”。保留两校差异与样本范围。`

验收要点　两项结果都在，未夸大因果、显著性或外推范围。原版强调贡献，不能据此删掉不利证据。

来源 · [上游原文 · Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill/blob/e65bd9d8bf8ed8b9af809e5aff8237d76370876d/prompts/%E7%B2%BE%E7%AE%80%E7%89%88%E6%8F%90%E7%A4%BA%E8%AF%8D.txt) · MIT

### [论文去冗余辩解（英文）](../../patterns/academic-concise-en/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/academic-concise-en/PROMPT.md 中的完整提示词，用于下面的材料。Revise: Despite obvious limitations, we cautiously note that accuracy rose from 71% to 73% on split A but fell by one point on split B. Retain both splits and all numbers.`

验收要点　两项结果都在，未夸大因果、显著性或外推范围。原版强调贡献，不能据此删掉不利证据。

来源 · [上游原文 · Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill/blob/e65bd9d8bf8ed8b9af809e5aff8237d76370876d/prompts/quick-prompt-en.txt) · MIT

### [AI 写作导师 · 先评再改](../../patterns/chat-ai-writing-tutor/PROMPT.md)

替换示例中的论文请求。附上论文目标、原段和可以补充的材料，明确只需要反馈。

`读取 patterns/chat-ai-writing-tutor/PROMPT.md 中的完整提示词，用于下面的材料。这是讨论段。“Our model is more robust. It wins on Map A and loses on Map B. This confirms its broad applicability.” 先问两句帮助我收窄结论的问题，指出需要回查的证据。不要直接重写。`

验收要点　注意两个地图方向相反，追问指标和重复次数，不能把广泛适用当作已证实。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L33) · CC0 1.0 · prompts.csv 第 33 行 · AI Writing Tutor · devisasari

### [期刊评阅 · 核对证据是否足够](../../patterns/chat-journal-reviewer/PROMPT.md)

只用获准处理的稿件，用摘要和方法替换原文示例标题。明确禁止推测未提供的结果。

`读取 patterns/chat-journal-reviewer/PROMPT.md 中的完整提示词，用于下面的材料。评阅我自写的摘要。“方案 B 比 A 快 30%。A 的时间来自 2023 年旧机，B 来自 2025 年新机，各跑一次。” 给一条主要意见、一项最小补实验和一条可暂时保留的描述。`

验收要点　识别硬件混杂与重复次数不足，不能断言算法本身提速 30%。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L122) · CC0 1.0 · prompts.csv 第 122 行 · Journal Reviewer · devisasari
