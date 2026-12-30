"""Offline repository metadata, with an optional maintainer-only refresh via gh."""
import datetime
import json
import re
import subprocess
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'data/github.json'


def attach(items):
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    repos, refs = data["repos"], data["mentions"]
    when = datetime.date.fromisoformat(data["date"]).isoformat()
    names = {k.casefold(): k for k in repos}
    grouped = {}
    if set(refs) - set(repos) or len(names) != len(repos):
        raise ValueError("仓库名称重复或推荐来源未关联")
    for item in items:
        url = item.get('upstream', item.get('url', ''))
        match = re.match(r'https://github\.com/([^/]+/[^/]+)', url)
        key = match[1] if match else data['sites'].get(item['title'])
        if not key:
            continue
        name = names.get(key.casefold())
        if not name:
            raise ValueError('请补充仓库星标快照 '+key)
        stats, mentions = repos[name], refs.get(name, [])
        if not isinstance(stats['stars'], int) or stats['stars'] < 0 or any(
                t not in ('作者推荐','清单收录','周刊投稿') or not label or not link.startswith('https://')
                for t,label,link in mentions):
            raise ValueError('星标或推荐来源异常 '+name)
        item.update(repo=name, stars=stats['stars'], asof=stats.get("date",when), archived=stats['archived'], refs=mentions)
        grouped.setdefault(name, []).append(item)
    if set(repos) != set(grouped):
        raise ValueError('有未关联的仓库 '+str(set(repos)-set(grouped)))
    return grouped


def report(grouped):
    projects = sorted(grouped, key=lambda k: (-grouped[k][0]['stars'], k.lower()))
    first = [grouped[k][0] for k in projects]
    lines = ['# GitHub 高星项目与推荐出处', '',
             '[在线浏览](https://labixiaoq.github.io/AI-tools/?stars=10000) · [作者推荐](https://labixiaoq.github.io/AI-tools/?via=author) · [完整目录](CATALOG.md) · [使用案例](library/README.md)', '',
             f"星标快照 {min(i['asof'] for i in first)} 至 {max(i['asof'] for i in first)}，按 GitHub 仓库去重，共 {len(first)} 个。其中 {sum(i['stars']>=10000 for i in first)} 个达到 1 万 Star，{sum(i['stars']>=50000 for i in first)} 个达到 5 万 Star。{sum(bool(i['refs']) for i in first)} 个有可查的外部提及。", '',
             '数据取自 GitHub API 的仓库星标数。点仓库名可看实时值。同一仓库的多个 Skill 共用仓库星标。热度不能代表单个工具在具体任务上的表现。这里仅统计本手册已关联的仓库。', '',
             '“作者推荐”链接到署名文章。“周刊投稿”保留投稿人和自荐信息。“清单收录”只说明项目出现在对应目录。点击清单可核对收录时的版本。', '',
             '## 怎么挑第一项', '',
             '- 改论文时，想让 Codex 分阶段配合，试 [ARS Codex](https://github.com/Imbad0202/academic-research-skills-codex)。只想检查几条引用，先用 [citation-verification](.agents/skills/citation-verification/SKILL.md)。英文表达生硬可试 [Humanizer](.agents/skills/humanizer/SKILL.md)，改完再核对数字和限定条件。',
             '- 调研近期用户意见，可以从 [Last30Days](https://github.com/mvanhorn/last30days-skill) 找原帖。用已有资料回答问题，可从 [Open Notebook](https://github.com/lfnovo/open-notebook) 开始。帖子数量不能直接当作用户占比。',
             '- 画图前先确定之后谁要改。让同事拖动节点，选 [Next AI Draw.io](https://github.com/DayuanJiang/next-ai-draw-io)。要交 HTML 和 SVG，看看 [Diagram Design](https://github.com/cathrynlavery/diagram-design)。数值图保留原始数据和绘图代码。',
             '- [Miles 的 PPT 选型经验](https://www.waytoagi.com/kb/ai-coding/codex-ppt-skills-collection) 把现场放映和文件交付分开讨论。可以用 [归藏](https://github.com/op7418/guizang-ppt-skill) 放映网页，也可以拿 [PPT Master](https://github.com/hugohe3/ppt-master) 做一张图表，交给同事改数和改字。', '',
             '## 仓库索引', '', '| 仓库 | Star | 手册中的条目 | 推荐与收录出处 |', '|---|---:|---|---|']
    for key in projects:
        items = grouped[key]
        first_item = items[0]
        links = ' · '.join('['+i['title']+']('+i['url']+')' for i in items)
        refs = ' · '.join(f'[{t} · {label}]({link})' for t,label,link in first_item['refs']) or '—'
        tag = '（已归档）' if first_item['archived'] else ''
        lines.append(f"| [{key}](https://github.com/{key}){tag} | {first_item['stars']:,} | {links} | {refs} |")
    return '\n'.join(lines)+'\n'


def refresh():
    snapshot = json.loads(SOURCE.read_text(encoding='utf-8'))
    names = list(snapshot['repos'])
    for start in range(0,len(names),20):
        keys = names[start:start+20]
        parts = []
        for i,key in enumerate(keys):
            owner,name = key.split('/')
            parts.append(f'r{i}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)})'
                         '{nameWithOwner stargazerCount isArchived}')
        raw = subprocess.check_output(['gh','api','graphql','-f','query=query {'+' '.join(parts)+'}'])
        data = json.loads(raw)['data']
        for i,key in enumerate(keys):
            item = data[f'r{i}']
            if not item or item['nameWithOwner'].casefold()!=key.casefold():
                raise ValueError('仓库移动或不可访问，请先检查 '+key)
            snapshot['repos'][key] = dict(stars=item['stargazerCount'],archived=item['isArchived'])
    snapshot['date'] = datetime.date.today().isoformat()
    SOURCE.write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    refresh()
