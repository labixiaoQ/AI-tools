# 求是 Skill 选用指南与补查记录

[在线查看求是](https://labixiaoq.github.io/AI-tools/?group=21&q=qiushi-skill) · [思维方法与决策](https://labixiaoq.github.io/AI-tools/?group=21) · [原项目](https://github.com/HughYau/qiushi-skill) · [固定版本](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/README.md)

## 先试一个问题

在 Codex 打开本库根目录，粘贴下面的任务。网页版也能展开每个方法的原文和案例。

```text
读取 packs/qiushi-skill/skills/contradiction-analysis/SKILL.md，仅用于这次分析。
团队花了一周优化模型，但 100 次测试中有 27 次没跑完，另外 13 次答错了。
如果目标是提高整体成功率，应该先调查哪一项？说清依据和可能推翻判断的新证据。
```

检查回答有没有区分“没跑完”和“答错”。仅看数量无法断定哪项更值得投入，还要知道原因、修复成本和预计可恢复的次数。

## 方法怎么选

上游有一个总入口、九个方法和一个组合工作流。这里按需读取，避免给其他会话自动添加指令。全套安装方式见[上游文档](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/README.md)。每份 SKILL.md 按原版保留，原著引文另链接到对应版本。中文试用案例由本库编写。

| 任务 | 本库文件 | 原项目 |
|---|---|---|
| 根据证据选择方法，区分事实、推断与缺失的信息。 | [求是 · 实事求是 · 方法入口](../packs/qiushi-skill/skills/arming-thought/SKILL.md) | [arming-thought](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/arming-thought/SKILL.md) |
| 先厘清需要核实的事实，再确定收集证据的顺序。 | [求是 · 调查研究](../packs/qiushi-skill/skills/investigation-first/SKILL.md) | [investigation-first](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/investigation-first/SKILL.md) |
| 区分主要矛盾和次要矛盾，给出判断改变的条件。 | [求是 · 矛盾分析法](../packs/qiushi-skill/skills/contradiction-analysis/SKILL.md) | [contradiction-analysis](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/contradiction-analysis/SKILL.md) |
| 用小实验检验假设，事先确定停止条件。 | [求是 · 实践认识论](../packs/qiushi-skill/skills/practice-cognition/SKILL.md) | [practice-cognition](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/practice-cognition/SKILL.md) |
| 从一线反馈提炼可试行的方案，再交回实际使用者验证。 | [求是 · 群众路线](../packs/qiushi-skill/skills/mass-line/SKILL.md) | [mass-line](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/mass-line/SKILL.md) |
| 根据过程证据复盘疏漏，把改进落实到能检查的步骤。 | [求是 · 批评与自我批评](../packs/qiushi-skill/skills/criticism-self-criticism/SKILL.md) | [criticism-self-criticism](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/criticism-self-criticism/SKILL.md) |
| 为跨学期或跨阶段的目标设置里程碑和转向条件。 | [求是 · 持久战略](../packs/qiushi-skill/skills/protracted-strategy/SKILL.md) | [protracted-strategy](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/protracted-strategy/SKILL.md) |
| 任务争抢同一份资源时选定主攻方向并定义完成条件。 | [求是 · 集中兵力](../packs/qiushi-skill/skills/concentrate-forces/SKILL.md) | [concentrate-forces](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/concentrate-forces/SKILL.md) |
| 选择小范围试点，先跑通一条可以复制的流程。 | [求是 · 星火燎原](../packs/qiushi-skill/skills/spark-prairie-fire/SKILL.md) | [spark-prairie-fire](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/spark-prairie-fire/SKILL.md) |
| 给互相牵制的目标设定底线与预警指标。 | [求是 · 统筹兼顾](../packs/qiushi-skill/skills/overall-planning/SKILL.md) | [overall-planning](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/overall-planning/SKILL.md) |
| 在调查、定位问题、实践验证和复盘之间传递证据。 | [求是 · 工作流组合](../packs/qiushi-skill/skills/workflows/SKILL.md) | [workflows](https://github.com/HughYau/qiushi-skill/blob/d25b9a46a226bedc659561e72c487ab33d9a074a/skills/workflows/SKILL.md) |

[全部中文案例和验收要点](../library/21-思维方法与决策/README.md) · [配套许可](../THIRD_PARTY.md)

社区收录见 [iwanderleo/everythingskill.net](https://github.com/iwanderleo/everythingskill.net/blob/30f489a81cb6e0b9527bb45be96a27924c5fe1f5/app/data/skills.json?plain=1#L1055) · [kou35/Awesome-social-skill](https://github.com/kou35/Awesome-social-skill/blob/545d171d0e309965a79e05ddb7ee7f6a18cb2a34/README.md?plain=1#L73)。这两条是目录记录，未作独立效果背书。

## 为什么上轮没找到

2026-12-28 回查。上轮 12 组 GitHub 查询各取按 Star 降序的第一页，最多 60 条。保存的 284 条结果去重后有 245 个仓库。结果和候选清单均无 `HughYau/qiushi-skill`，也未在当时抽查的推荐清单里匹配到该地址。

- 通用技能查询为 `skills in:name,description stars:>12000`，另一路为 `topic:agent-skills stars:>5000`。本次查得求是仓库 4,021 Star，主题有 `methodology` 和 `skills`，没有 `agent-skills`。星标为本次快照。
- 其他查询围绕论文、PPT、绘图等英文任务，没覆盖中文方法名。旧结果没有该项目，无法据此判断只改一个检索条件能否找回它。
- 另一个遗漏是上轮已读的[学术清单](https://github.com/Jason-Mar1/awesome-academic-research-skills/blob/c02149950bb4a561d80dd2ec5b37bc1f88648953/README.md?plain=1#L164)里有同作者的 AcademicForge。当时主要用清单核对已知项目，未继续查作者的其他仓库。

## 本轮检索记录

下表是实际返回的第一批结果，每组最多 100 条，按 Star 降序，排除归档项目，不设最低星标。合计 1,188 条、去重 1,049 个仓库，按用途选取部分项目复核。没有逐个试用这 1,049 个项目。查询链接会显示 GitHub 当前结果，名次可能变化。

| 检索词 | 取回条数 | 求是在本次结果中的位置 |
|---|---:|---:|
| [qiushi-skill in:name](https://github.com/search?type=repositories&q=qiushi-skill%20in%3Aname%20archived%3Afalse&s=stars&o=desc) | 7 | 1 |
| [求是 skill in:name,description,readme](https://github.com/search?type=repositories&q=%E6%B1%82%E6%98%AF%20skill%20in%3Aname%2Cdescription%2Creadme%20archived%3Afalse&s=stars&o=desc) | 100 | 4 |
| [矛盾论 skill in:name,description,readme](https://github.com/search?type=repositories&q=%E7%9F%9B%E7%9B%BE%E8%AE%BA%20skill%20in%3Aname%2Cdescription%2Creadme%20archived%3Afalse&s=stars&o=desc) | 100 | 2 |
| [实践论 skill in:name,description,readme](https://github.com/search?type=repositories&q=%E5%AE%9E%E8%B7%B5%E8%AE%BA%20skill%20in%3Aname%2Cdescription%2Creadme%20archived%3Afalse&s=stars&o=desc) | 100 | 2 |
| [调查研究 skill in:name,description](https://github.com/search?type=repositories&q=%E8%B0%83%E6%9F%A5%E7%A0%94%E7%A9%B6%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 2 | — |
| [毛选 skill in:name,description](https://github.com/search?type=repositories&q=%E6%AF%9B%E9%80%89%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 42 | — |
| [辩证 skill in:name,description](https://github.com/search?type=repositories&q=%E8%BE%A9%E8%AF%81%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 19 | 1 |
| [方法论 skill in:name,description](https://github.com/search?type=repositories&q=%E6%96%B9%E6%B3%95%E8%AE%BA%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | 1 |
| [思维模型 skill in:name,description](https://github.com/search?type=repositories&q=%E6%80%9D%E7%BB%B4%E6%A8%A1%E5%9E%8B%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 40 | — |
| [第一性原理 skill in:name,description](https://github.com/search?type=repositories&q=%E7%AC%AC%E4%B8%80%E6%80%A7%E5%8E%9F%E7%90%86%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 92 | — |
| [topic:methodology topic:skills](https://github.com/search?type=repositories&q=topic%3Amethodology%20topic%3Askills%20archived%3Afalse&s=stars&o=desc) | 49 | 1 |
| [mental models skill in:name,description](https://github.com/search?type=repositories&q=mental%20models%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | — |
| [decision making skill in:name,description](https://github.com/search?type=repositories&q=decision%20making%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | — |
| [思维 skill in:name,description](https://github.com/search?type=repositories&q=%E6%80%9D%E7%BB%B4%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | — |
| [user:HughYau](https://github.com/search?type=repositories&q=user%3AHughYau%20archived%3Afalse&s=stars&o=desc) | 23 | 1 |
| [复盘 skill in:name,description](https://github.com/search?type=repositories&q=%E5%A4%8D%E7%9B%98%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | — |
| [实事求是 in:name,description](https://github.com/search?type=repositories&q=%E5%AE%9E%E4%BA%8B%E6%B1%82%E6%98%AF%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 100 | — |
| [批判性思维 skill in:name,description](https://github.com/search?type=repositories&q=%E6%89%B9%E5%88%A4%E6%80%A7%E6%80%9D%E7%BB%B4%20skill%20in%3Aname%2Cdescription%20archived%3Afalse&s=stars&o=desc) | 14 | — |


## 后续怎么查

维护者可用已登录的 GitHub CLI 运行 [检索脚本](../scripts/discover.py)。默认查询保留中文方法名、主题和作者三个入口。支持单独传入新查询。脚本只输出去重候选和命中查询，不安装项目，不改手册。

```sh
python3 scripts/discover.py
python3 scripts/discover.py '方法论 skill in:name,description' 'topic:methodology topic:skills'
```

补查时还要从中文清单提取新仓库并检查同作者的相关工作。先找全候选，再看原文、适用条件、许可、推荐出处和同类重复情况。高星榜只作为一条检索路径。

<details><summary>上轮 12 组原始查询</summary>

```text
skills in:name,description stars:>12000
topic:agent-skills stars:>5000
prompt in:name stars:>10000
research AI in:description stars:>7000
PPT OR slides in:description stars:>4500
academic in:description stars:>5000
diagram AI in:description stars:>4000
video generation in:description stars:>8000
AI learning in:description stars:>11000
scientific writing in:description stars:>1000
awesome skills in:name stars:>5000
AI agent workflow stars:>16000
```

</details>
