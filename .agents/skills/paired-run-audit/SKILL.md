---
name: paired-run-audit
description: 按任务、种子和预算核对两种 Agent 或 Prompt 的二元成功结果。用于配对试验、漏跑与超时审计，适合已有逐次记录的 A/B 比较。
---

# 配对实验复核

先确认成功定义、数据划分、工具权限、环境版本和预算单位一致。模型、Prompt 或 Agent 中哪一项是实验变量应明确说明。条件冲突时保留分组，避免推断单一组件的效果。只有汇总比例时说明缺少逐次配对信息。

读取 [示例格式](assets/demo.csv)。输入为 UTF-8 CSV，列为 variant、task、seed、budget、status。前四列联合唯一。task 要足以区分场景和版本，budget 统一写成非负整数步数，seed 按文本逐字匹配。status 为 success、failure、timeout、error 之一。对其他日志先在副本中明确映射，保留原记录。不要挑选表现最好的重试覆盖原结果。

有逐次文件且可以执行时，实际运行下方脚本，核对退出码和各组计数。在汇报里附所用文件及选项。若无法执行，注明手算或未验证，不能只读脚本就声称已运行。在项目根目录运行以下命令。实际任务替换文件名和两个方案名，其他目录使用本技能目录对应的绝对路径。

```sh
python3 .agents/skills/paired-run-audit/scripts/audit.py .agents/skills/paired-run-audit/assets/demo.csv A B
```

报告共同预算下的配对数、四种成败组合、双方分母、仅一侧完成的记录、异常和不同预算。脚本默认把超时和错误作为未定记录单列。只有已约定按失败计或明确做敏感性分析时才增加 `--count-errors-as-failures`，并同时报告两种口径。脚本无法识别双方均未运行的任务，需要对照预定清单另查。

分母为零时不报告胜率。差值按 B 减 A 的百分点表示。这个工具只做描述性统计，不能单凭差值判断显著性或跨任务泛化。
