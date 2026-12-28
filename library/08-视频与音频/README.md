[返回总目录](../README.md)

## 视频与音频

### [连续分镜设计](../../.agents/skills/shot-continuity/SKILL.md)

从项目根目录输入技能名，附上相关材料和目标格式。

`$shot-continuity 蓝色小球由左向右过桥并滚入纸盒，拆成12秒竖屏三个镜头。`

验收要点　总12秒，球的颜色和方向保持一致。

来源 · [本库原创 · SKILL.md](https://github.com/labixiaoQ/AI-tools/blob/main/.agents/skills/shot-continuity/SKILL.md)

### [直接文生视频 · 从草图到纸飞机](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 横屏 16∶9，6 秒，固定机位，单镜头。午后工作室，镜头与木桌齐平。前景有一张画着淡蓝色航线的白纸，纸上一架折好的橙色纸飞机正朝向右侧，背景是一扇虚化的窗。暖色侧光，真实纸张纹理。
>
> 前 2 秒，窗帘被微风吹动，机翼轻轻颤了一下。中间 3 秒，一只手从画面左侧进入，捏住机身下方的折边，轻轻掷出纸飞机。最后 1 秒，纸飞机向右滑出画面，镜头停留在桌面上的蓝色航线上。全程保持同一架飞机的颜色和折痕。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「直接文生视频 · 从草图到纸飞机」模板。把纸飞机改为蓝色，保持六秒横屏单镜头，给出视频模型提示词。`

验收要点　运动顺序和时长不变。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L155-L159)

### [直接图生视频 · 产品近景](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 以【自有产品参考图】为首帧，生成 5 秒竖屏近景。产品始终静止在原位，轮廓、比例、颜色和标签与参考图一致。相机沿光轴缓慢向前移动，最后一秒平滑停下，焦点始终落在产品正面的材质细节。
>
> 背景保持安静，柔和反光随视角轻微变化。连续单镜头，画面上方保留原有空白，方便后期叠加标题。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「直接图生视频 · 产品近景」模板。参考物为蓝色保温杯，五秒近景，先只给提示词。`

验收要点　需要首帧，杯身文字不能漂移。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L161-L165)

### [短片逐镜提示词](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 把【创意】拆成【总秒数和画幅】的短片。先锁定角色外观、道具、光线和运动方向。每镜一个主要动作，写首帧、末帧、机位、运镜和转场。
>
> 输出带时间码的分镜表和逐镜可直接粘贴的中文提示词，核算时长并检查前后衔接。文字单独留给后期。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「短片逐镜提示词」模板。把邮递员投递明信片写成12秒横屏短片，拆为三镜。`

验收要点　动作连贯且总长12秒。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L167-L171)

### [图生视频单镜头](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【参考图】写一条【秒数】图生视频提示词。保持主体比例和环境稳定，只让【主体】完成【动作】。明确动作从哪里开始、如何结束、背景哪一处轻微变化。
>
> 给两个可直接使用的版本。第一版固定机位，第二版只增加缓慢推进。用可见的运动描述，避免平台专属参数。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「图生视频单镜头」模板。参考画面是静止的橙色帐篷。只让门帘摆动，写两版五秒提示词。`

验收要点　第二版只比第一版多运镜。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L173-L177)

### [录屏变教程](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 根据【录屏转写、时间码、目标用户】，把流程拆为目标、操作、可见反馈和常见错误。只描述画面能证实的控件和结果。
>
> 交付剪辑清单、口播稿和字幕草稿。保留原时间码，标明需打码的账号与路径。没有时间码时不要编造精准时点。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「录屏变教程」模板。转写为0到4秒打开设置，4到8秒勾选深色模式。写教程字幕。`

验收要点　两段时间与动作一一对应。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L179-L183)

### [双语字幕术语与断句](../../PROMPTS.md)

替换【】后交给对应助手。也可以在本项目中复制下面的调用示例。

> 处理【SRT 字幕】和【术语表】。保留原编号、时间与原文，每段补一行简洁译文。避免句中拆开人名与单位。把重叠、负时长和过密的段落列入单独报告，不自行改动原时间码。

**Codex 示例**

`请使用本项目 PROMPTS.md 中的「双语字幕术语与断句」模板。两段分别是0到2秒的“Open the dashboard”和1.9到3秒的“Filter by seed”。术语 seed 译为随机种子。`

验收要点　保留两段原时间，报告100毫秒重叠，术语一致。

来源 · [本库原创 · PROMPTS.md](https://github.com/labixiaoQ/AI-tools/blob/main/PROMPTS.md?plain=1#L185-L187)

### [产品标志一镜到底](../../patterns/logo-motion-brief/PROMPT.md)

复制原文并附上自己的材料，或在 Codex 项目里直接运行下方示例。

`读取 patterns/logo-motion-brief/PROMPT.md 中的完整提示词，用于下面的材料。给自制的茶叶形标志写 15 秒静音镜头提示，叶片从纸面轻轻抬起，最后回到原始轮廓，背景米白。`

验收要点　输出可交给视频生成器的提示词，保留轮廓、时长和镜头连续性。

来源 · [上游原文 · op7418/guizang-s-prompt](https://github.com/op7418/guizang-s-prompt/blob/f6ced226627e7175120f19f6e278b592209ab72f/Video/Seedance%202.0%20%E4%BA%A7%E5%93%81%20Logo%20%E5%AE%A3%E4%BC%A0%E5%8A%A8%E7%94%BB.md?plain=1#L21-L75) · MIT

### [Fabric · 视频转录稿摘要](../../patterns/fabric-summarize/PROMPT.md)

先取得自己有权使用的转录稿，粘贴到 INPUT 后。短记录可以明确下调条目数。

`读取 patterns/fabric-summarize/PROMPT.md 中的完整提示词，用于下面的材料。只用这段口述做缩短版摘要，每栏至多两条。“第一轮 20 人里有 8 人找不到导出。把入口移到首页后，第二轮 20 人里有 3 人没找到。两轮参与者不同。”`

验收要点　保留 8/20、3/20 和两批参与者不同。不能把变化直接归因为入口位置。

来源 · [上游原文 · danielmiessler/Fabric](https://github.com/danielmiessler/Fabric/blob/7acd62d369355fafa4f0aff90f23457c85a8b253/data/patterns/summarize/system.md) · MIT
