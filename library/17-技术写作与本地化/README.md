[返回总目录](../README.md)

## 技术写作与本地化

### [按读者目标写文档](../../.agents/skills/documentation-writer/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$documentation-writer 为会用终端但第一次使用本项目的人写一个操作指南。已知 python3 scripts/build.py --check 只检查生成结果是否同步。`

验收要点　步骤可执行，解释何时需要重新构建。

来源 · [上游原文 · github/awesome-copilot](https://github.com/github/awesome-copilot/blob/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/documentation-writer/SKILL.md) · MIT

### [README 多语言版](../../.agents/skills/readme-i18n/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$readme-i18n 把项目 README.md 本地化为英文 README.en.md。先列出计划改动和要保留的命令，不写文件。`

验收要点　列明语言跳转、相对链接、命令和文件名的保留规则。

来源 · [上游原文 · xixu-me/skills](https://github.com/xixu-me/skills/blob/40050150edd781165a6cb9ac575a8af9ee19c1f6/skills/readme-i18n/SKILL.md) · MIT

### [英文去套话](../../.agents/skills/humanizer/SKILL.md)

在仓库根目录输入下面的示例，按需替换材料。

`$humanizer 把发布说明改成给老用户看的英文。This groundbreaking release marks a pivotal moment. Version 2.1 fixes a sync bug that affected 14 accounts. Offline editing is still unavailable.`

验收要点　保留 2.1、14 个账户和离线限制，不虚构使用体验。

来源 · [上游原文 · blader/humanizer](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md) · MIT

### [翻译前先锁定占位符](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【界面字符串表】从【源语言】翻成【目标语言】。键名、占位符、转义、复数分支和标签逐条配对。另列需要结合界面才能定的短词。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「翻译前先锁定占位符」模板。将 Save {count} files 和 Open 翻成中文，Open 尚不确定是动作还是状态。`

验收要点　保留 count 占位符，说明 Open 的语义分歧。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L313-L315)

### [操作文档精读](../../patterns/explain_docs/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/explain_docs/PROMPT.md 中的完整提示词，用于下面的材料。说明书写明“添加 --check 后只检查，不写文件”。`

验收要点　说清选项作用，不凭空添加命令。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/2c788689dd282be2cea2c287e32fadc6e6f3a9a1/data/patterns/explain_docs/system.md) · MIT

### [英文翻译与表达改进](../../patterns/chat-english-translator-and-improver/PROMPT.md)

将原文末尾的示例句换成自己的内容。正式材料要复查数字、专名和结论强度。

`读取 patterns/chat-english-translator-and-improver/PROMPT.md 中的完整提示词，用于下面的材料。译成自然英文，仅返回译文。“在提交的 40 份问卷中，只有 28 份填写了选修课信息。我们无法判断其余学生是否选修。”`

验收要点　保留 40 与 28，缺失不能写成没有选课。

来源 · [上游原文 · f/prompts.chat](https://github.com/f/prompts.chat/blob/64bdd6e5c32ed6ebf7b0b21eb71b42a7308f49b9/prompts.csv#L4) · CC0 1.0 · prompts.csv 第 4 行 · English Translator and Improver · f
