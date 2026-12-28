"""Resolve the publication list. Historical metadata remains available for attribution."""
import csv
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
HOME = 'https://labixiaoq.github.io/AI-tools/'
SECTIONS = {'精选': 'main', '导航': 'tools'}
MERGED = {'同源', '归组'}
HIDDEN = {'撤下', '暂缓', '待补'}


def curate(items):
    with (ROOT / 'data/curation.tsv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    rules = {r['标题']: r for r in rows}
    by_title = {i['title']: i for i in items}
    if len(by_title) != len(items) or len(rules) != len(rows):
        raise ValueError('收录表或资源标题重复')
    missing = rules.keys() - by_title.keys()
    if missing:
        raise ValueError(f'收录表指向不存在的资源 {sorted(missing)}')
    roots = {}
    for i in items:
        name = i['title']
        r = rules.get(name)
        if r is None:
            # Only non-public imported guides can bypass the publication list.
            if i.get('guide'):
                roots[name] = dict(i, section='local')
                continue
            raise ValueError('请在 data/curation.tsv 指定收录位置 '+name)
        state = r['处理']
        if state not in SECTIONS.keys() | MERGED | HIDDEN:
            raise ValueError('未知收录状态 '+name)
        if (state in MERGED) != (r['归入'] != '-') or (state not in SECTIONS and r['组名'] != '-'):
            raise ValueError('请检查归入目标和组名 '+name)
        if state in SECTIONS:
            roots[name] = dict(i, section=SECTIONS[state])
            if r['组名'] != '-':
                roots[name]['display'] = r['组名']
    for name, r in rules.items():
        if r['处理'] not in MERGED:
            continue
        target = roots.get(r['归入'])
        if not target or target['section'] == 'local':
            raise ValueError('归入目标必须是已公开的独立条目 '+name)
        child = by_title[name]
        if r['处理'] == '同源':
            if (child['sourceUrl'] != target['sourceUrl'] or child['what'] != target['what']
                    or child.get('copy') or not child.get('tip') or not target.get('copy')):
                raise ValueError('同源卡片已分化，请重新审核 '+name)
            target.setdefault('moreCases', []).append(dict(title=name, tip=child['tip']))
        else:
            target.setdefault('variants', []).append(child)
    return list(roots.values())


def directory(cards, section, cats):
    tools = section == 'tools'
    title = '工具导航' if tools else '精选手册'
    entries = [c for c in cards if c['section'] == section]
    online = HOME+('?view=tools' if tools else '')
    lines = ['# '+title, '', f'[在线浏览]({online}) · [精选手册](CATALOG.md) · [工具导航](TOOLS.md) · [历史来源与许可](THIRD_PARTY.md)', '',
             f'共 {len(entries)} 个入口。同一任务的不同方法列在一起。点击标题打开网页，点击具体工具或方法查看原始出处。', '']
    for cat in cats:
        group = [c for c in entries if c['cat'] == cat]
        if not group:
            continue
        lines.extend([f'<a id="group-{cats.index(cat)+1}"></a>', '', f'## {cat}（{len(group)}）', ''])
        for root in group:
            label = root.get('display',root['title'])
            url = HOME+'?view='+section+'&q='+quote(label)
            lines.extend([f'### [{label}]({url})',''])
            for item in [root]+root.get('variants',[]):
                desc = item['what'].replace('\n',' ')
                lines.append(f"- [{item['title']}]({item['sourceUrl']})　{desc}")
                for case in item.get('moreCases',[]):
                    lines.append(f"  - {case['title']}　{case['tip']}")
            lines.append('')
    return '\n'.join(lines)


def publish(cards, cats, template):
    data = json.dumps(cards,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return {'index.html': template.replace('__ITEMS__',data),
            'CATALOG.md': directory(cards,'main',cats),
            'TOOLS.md': directory(cards,'tools',cats)}
