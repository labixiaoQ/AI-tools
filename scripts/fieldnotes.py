"""Community evidence and read-only skill archives. Never run downloaded programs."""
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def source_data():
    return json.loads((ROOT / 'data/fieldnotes.json').read_text(encoding='utf-8'))


def archive_files():
    for record in source_data().values():
        asset = record.get('archive')
        if not asset:
            continue
        entry = Path(asset['path'])
        require(re.fullmatch(r'packs/reading/[a-z0-9-]+/SKILL[.]md', str(entry)), str(entry))
        require('LICENSE' in asset['files'] and entry.name not in asset['files'], str(entry))
        for name, digest in [(entry.name, asset['sha256']), *asset['files'].items()]:
            path = entry.parent / name
            file = ROOT / path
            require((name in ('LICENSE','viewport-base.css') or name.endswith('.md'))
                    and not Path(name).is_absolute() and '..' not in Path(name).parts
                    and file.resolve() == file and file.is_file()
                    and hashlib.sha256(file.read_bytes()).hexdigest() == digest, '请检查原文件 '+name)
            yield str(path)


def attach(items):
    archives = set(archive_files())
    notes = source_data()
    for item in items:
        title = item['title']
        record = notes.pop(title, None)
        if record is None:
            continue
        posts = record['posts']
        require(len({p['url'] for p in posts}) == len(posts) >= 2, '讨论链接重复或不足 '+title)
        for p in posts:
            for link in [p['url']] + ([p['reader']] if p.get('reader') else []):
                u = urlsplit(link)
                require(u.scheme == 'https' and u.hostname and not re.search(r'[\s<>()]', link), title)
            require(p['label'] and p['note'] and p['tag'], title)
        item.update(posts=posts, repeat=sum(p['tag'] in ('推荐','实测') for p in posts)>=2, fieldSample=record['sample'], fieldCheck=record['expected'],
                    fieldMethod=record['method'], observed=any(p['tag']=='实测' for p in posts))
        archive = record.get('archive')
        if archive:
            path = archive['path']
            require(path in archives and re.match(r'https://github[.]com/[^/]+/[^/]+/blob/[0-9a-f]{40}/', archive['url']), title)
            require(archive['url'].split('/blob/')[0] == item['url'].split('/blob/')[0], title)
            item.update(entryFile=path, entryText=(ROOT/path).read_bytes().decode('utf-8'),
                        sourceUrl=archive['url'], trial=True)
        else:
            require(item.get('upstream') and item.get('copy'), title)
            if 'locator' in record:
                item['locator'] = record['locator']
            if not item.get('source'):
                item['method'] = record['method']
    require(not notes, '未匹配的多帖条目 '+str(list(notes)))


def links(item):
    return ' · '.join(f"[{p['label']} · {p['tag']}]({p['url']})" for p in item['posts'])


def report(items, categories):
    selected = [i for i in items if i.get('posts')]
    urls = {p['url'] for i in selected for p in i['posts']}
    x = sum(urlsplit(u).hostname == 'x.com' for u in urls)
    reddit = sum(urlsplit(u).hostname == 'www.reddit.com' for u in urls)
    lines = ['# 多帖讨论与可复制原文', '',
             '[全部原文](https://labixiaoq.github.io/AI-tools/?via=field) · [多处推荐或试用](https://labixiaoq.github.io/AI-tools/?via=repeat) · [含用户试用记录](https://labixiaoq.github.io/AI-tools/?via=results) · [许可说明](THIRD_PARTY.md)', '',
             f'共 {len(selected)} 项，其中 {sum(i["observed"] for i in selected)} 项有用户描述的实际结果。去重后有 {reddit} 个 Reddit 讨论串、{x} 条 X 帖子和 {len(urls)-reddit-x} 条其他链接。', '',
             '从帖子中的工具名、任务描述、提示词原句反查项目和文件。单项至少有两处公开材料，可能来自同一人、同一模板的转载或整套项目的推荐。「多处推荐或试用」要求至少两处材料标为推荐或实测，包括负反馈，清单和转载不计。链接数无法代表独立用户数。实测指发帖人报告的结果，未由本库复现。旧版本、组合使用和短样本的效果都不一定能推广。', '',
             '点「本地原文」可打开文件。prompts.chat 采用原版 CSV 的 prompt 字段，标注行号与贡献者。示例问题和占位符按自己的任务替换。技能阅读包保留入口及部分配套文档，未安装插件或附带运行脚本。文档内的相对链接针对完整上游目录，部分仅在完整包中有效。需要这些依赖时请查固定版本的上游项目。中文试用任务和验收项由本库编写。', '']
    groups = [(n, c) for n, c in enumerate(categories, 1) if any(i['cat']==c for i in selected)]
    lines.extend(f'- [{cat}](#group-{n})' for n, cat in groups)
    for n, cat in groups:
        lines.extend(['', f'<a id="group-{n}"></a>', '', '## '+cat, ''])
        for i in selected:
            if i['cat'] != cat:
                continue
            file = i.get('entryFile', i['url'])
            lines.extend(['### '+i['title'], '', f"[本地原文]({file}) · [固定版本]({i['sourceUrl']})"
                          +(' · '+i['locator'] if i.get('locator') else ''), '', i['fieldMethod'], ''])
            for p in i['posts']:
                reader = f" · [展开页]({p['reader']})" if p.get('reader') else ''
                lines.append(f"- [{p['label']} · {p['tag']}]({p['url']}){reader}　{p['note']}")
            lines.extend(['', '**试用任务**', '', '```text', i['fieldSample'], '```', '',
                          '**验收要点**　'+i['fieldCheck'], ''])
    return '\n'.join(lines)
