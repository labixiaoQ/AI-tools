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


def examples():
    return json.loads((ROOT / 'data/worked-examples.json').read_text(encoding='utf-8'))


def example_files():
    seen = set()
    for item in examples().values():
        if item.get('topic') not in (None,'figures','paper','research','slides','practice'):
            raise ValueError('案例专题未登记 '+str(item.get('topic')))
        if any(not url.startswith('https://') for url in item.get('links', {})):
            raise ValueError('案例外部链接需使用 HTTPS')
        for path in item['files']:
            if (Path(path).parent not in (Path('reports/examples'), Path('reports/clawhub'))
                    or not (ROOT/path).is_file() or (ROOT/path).is_symlink()):
                raise ValueError('案例文件缺失或路径异常 '+path)
            seen.add(path)
    return sorted(seen)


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
    worked = examples()
    for name, case in worked.items():
        if (name not in rules or rules[name]['处理'] not in ('精选', '归组', '导航')
                or not all(case[k].strip() for k in ('label', 'how', 'task', 'result', 'check'))):
            raise ValueError('核对案例及收录状态 '+name)
    roots = {}
    # Keep historical resource metadata intact for reports and offline exports.
    for name, original in by_title.items():
        i = dict(original)
        by_title[name] = i
        if name in worked:
            case = worked[name]
            i.update(worked=case, trial=True, what=case['label'], tip=case['task'])
            if i.get('claw'):
                i['claw'] = dict(i['claw'], expected=case['check'])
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
                if item.get('worked'):
                    case = item['worked']
                    lines.append(f"  - [查看案例]({HOME}?q={quote(item['title'])})　{case['check']}")
                    for path, text in {**case.get('links', {}), **case['files']}.items():
                        lines.append(f'  - [{text}]({path})')
                for case in item.get('moreCases',[]):
                    lines.append(f"  - {case['title']}　{case['tip']}")
            lines.append('')
    return '\n'.join(lines)


def publish(cards, cats, template):
    data = json.dumps(cards,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    # Inline only small text templates so that downloads also work on file:// pages.
    templates = {path: (ROOT / path).read_text(encoding='utf-8') for path in example_files()
                 if Path(path).suffix in {'.tsv', '.md', '.qmd'}}
    html = template.replace('__TEMPLATES__',json.dumps(templates,ensure_ascii=False).replace('<',r'\u003c'))
    return {'index.html': html.replace('__ITEMS__',data),
            'CATALOG.md': directory(cards,'main',cats),
            'TOOLS.md': directory(cards,'tools',cats)}
