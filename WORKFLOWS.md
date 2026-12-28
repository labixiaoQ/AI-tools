# 从一个问题开始

[快速开始](README.md) · [分领域手册](library/README.md) · [中文提示词](PROMPTS.md) · [外部工具](CATALOG.md)

以下案例均为本库编写的教学材料，每例列出所用工具或模板的原始出处。每一步都能单独复制到项目里的 Codex。需要联网或第三方服务的环节另有说明。把公司的案例换成匿名材料，避免上传账号、合同原件和客户身份信息。

## 产品经理收到三张工单

一个人提交了两次相似请求，未必代表两个客户都需要同一项功能。先保留工单与客户的对应关系。

```text
$analyze-feature-requests 工单 12 和 15 都来自客户甲。12 说“逐份下载太慢”，15 说“希望打包下载”。客户乙在工单 18 说“共享链接能不能到期自动失效”。请归纳需求，保留原话和编号。
```

```text
$prioritize-assumptions 团队认为“打包下载能提高续费率”，证据只有同一客户的两次反馈。我们下周只有两天时间，可以用什么低成本办法验证？什么结果会改变决定？
```

**检查**　需求量应区分工单数与客户数。若已有明确排期，再参考 [Write Spec](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/write-spec/SKILL.md) 补齐异常分支。

工具与模板来源　[analyze-feature-requests](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/analyze-feature-requests/SKILL.md) · [prioritize-assumptions](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) · [Write Spec](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/write-spec/SKILL.md)

## 论文从实验记录到组会

```text
$paper-claim-edit 在同一批 20 道题上，A 解出 12 道，B 解出 10 道。没有逐题记录。改写“我们显著提升了 10%”，说明还缺什么。
```

```text
$scientific-writing 把上一步已核实的结论写成英文 Results 段落。不要补充未记录的实验条件。
```

```text
$figure-to-slides 请把结果做成三分钟中文组会逐页稿。第一张图需要说明 20 道题的分母，最后一页讨论下一轮该保存的逐题记录。
```

**检查**　绝对差为 10 个百分点。仅凭两组总数无法还原哪些题只被其中一种方法解决。需做主图或导出 PowerPoint 时，查看[原版绘图与演示材料](UPSTREAM.md#recent)。

工具与模板来源　[paper-claim-edit](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/paper-claim-edit/SKILL.md) · [scientific-writing](https://github.com/YuanZHAO321/Scientific-Writing/blob/44b95b225866b463b8148dc612638b27bf60ec90/SKILL.md) · [figure-to-slides](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/figure-to-slides/SKILL.md) · [原版绘图与演示材料](UPSTREAM.md#recent)

## 把一次访谈做成播客和读者通讯

```text
$show-notes-writer 素材只有三段。00:00 开场，01:20 小林讲第一次贡献开源项目，04:10 维护者演示如何撤回误提交。请生成一份中文节目简介和章节表。
```

```text
$email-newsletter-pro 给刚开始学习 Git 的订阅者写一期短通讯。只用上面的三段内容，唯一行动目标是请读者听 04:10 那一段。只生成草稿。
```

**检查**　播放位置应对得上内容。录音缺少的说明和嘉宾资料留空。另见 [通讯单条选稿](patterns/create_newsletter_entry/PROMPT.md)。

工具与模板来源　[show-notes-writer](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/show-notes-writer/SKILL.md) · [email-newsletter-pro](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/email-newsletter-pro/SKILL.md) · [create_newsletter_entry](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/create_newsletter_entry/system.md) · [通讯单条选稿](patterns/create_newsletter_entry/PROMPT.md)

## 给客户写一封能解决问题的邮件

把工单“导出 800 行时超时，分两批可成功，周四同步诊断结果”代入 [给等待中的客户回信](PROMPTS.md#给等待中的客户回信)。故障排除后，按 [KB Article](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/kb-article/SKILL.md) 把临时办法和已验证的解决方案分开记录。对外发布前，另请同事用测试账号重走流程。

工具与模板来源　[给等待中的客户回信](PROMPTS.md#给等待中的客户回信) · [KB Article](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/kb-article/SKILL.md)

## 面试前核实自己的经历

```text
先读 patterns/answer_interview_question/PROMPT.md。我在课程项目里用过同键请求合并，没搭建过分布式缓存。请帮我准备“热点缓存失效时如何减少重复请求”的口头回答，再追问一个细节。
```

**检查**　能讲清自己实际做过的工作。换到 [简历要点](PROMPTS.md#把经历写成可追问的简历) 时保留分工和未测指标。

工具与模板来源　[answer_interview_question](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/answer_interview_question/system.md) · [简历要点](PROMPTS.md#把经历写成可追问的简历)

## 讲完一节课，如何知道学生懂没懂

```text
$lesson-plan-builder 七年级数学，35 分钟，只能用白板。学生已经会算平均数。这堂课想让学生解释为什么工资分布里的极端值会影响平均数。
```

```text
$quiz-generator 用 4、5、5、6、100 这五个数出两道题。第一道算均值和中位数，第二道把 100 改为 200。学生版不放答案，教师版解释常见错误。
```

**检查**　均值从 24 变为 44，中位数都为 5。错题可以交给 `$study-system` 安排回访。

工具与模板来源　[lesson-plan-builder](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/lesson-plan-builder/SKILL.md) · [quiz-generator](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/quiz-generator/SKILL.md) · [study-system](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/study-system/SKILL.md)

## 把操作指南翻成另一个语言版本

```text
$documentation-writer 给第一次维护本库的人写一个操作指南。python3 scripts/build.py 用于生成，python3 scripts/build.py --check 只检查结果。目标是让读者能确认自己刚添加的条目已显示。
```

```text
$readme-i18n 请先检查 README.md 中需要保留的命令、文件路径、锚点和表格，给出新增英文版的计划，暂不改文件。
```

**检查**　翻译后的命令仍可复制执行，链接指向正确文件。应用多语言资源另见 [i18next](https://github.com/i18next/i18next-cli/blob/main/skills/i18next-localization/SKILL.md)。

工具与模板来源　[documentation-writer](https://github.com/github/awesome-copilot/blob/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/documentation-writer/SKILL.md) · [readme-i18n](https://github.com/xixu-me/skills/blob/40050150edd781165a6cb9ac575a8af9ee19c1f6/skills/readme-i18n/SKILL.md) · [i18next](https://github.com/i18next/i18next-cli/blob/main/skills/i18next-localization/SKILL.md)

## 排查数据看板里的重复金额

订单表只有一笔 100 元订单。明细表有 2 行，支付尝试表有 3 行。代入 [连接检查](PROMPTS.md#检查表连接后的重复计数)，要求用内存数据和只读 SQL 说明异常。按订单号直接连表后，订单金额会被算成 600 元。检查修正版能否在两张子表都先聚合后回到 100 元，并保留尚未支付的订单。

工具与模板来源　[连接检查](PROMPTS.md#检查表连接后的重复计数)

## 设计一个只用单键的原创小游戏

用 [单键试玩](PROMPTS.md#让单键玩法经得起乱按) 先找出最无聊的获胜方法。再读 [Designing Mini Games](https://github.com/abagames/agentic-gamedev-skills/blob/main/plugins/godot-mini-game-builder/skills/designing-mini-games/SKILL.md)，让模型为“按住让纸船加速，放开减速”提供一个需要观察水流的取舍。记录不操作、长按、乱按和有意控制的结果后再调数值。

工具与模板来源　[单键试玩](PROMPTS.md#让单键玩法经得起乱按) · [Designing Mini Games](https://github.com/abagames/agentic-gamedev-skills/blob/main/plugins/godot-mini-game-builder/skills/designing-mini-games/SKILL.md)

## 下雨时怎样保住预约

把“13 点离开车站，14 点预约，单程 40 分钟，17 点前回站”代入 [半日行程](PROMPTS.md#下雨也能走的半日行程)。追加一条“出发晚了 25 分钟”。正确的反馈应先提醒预计 14:05 到达，说明需要改约或另找可行交通。真实行程请查看场馆和交通运营方的最新信息。

工具与模板来源　[半日行程](PROMPTS.md#下雨也能走的半日行程)
