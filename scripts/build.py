"""Build the offline page and Markdown catalogue from local sources. Python 3.9+."""
import argparse
import hashlib
from library import build_library, provenance, social_guide
import github_stats
import fieldnotes
import csv
import datetime
import json
from pathlib import Path
import re
import sys
import zipfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "分类 类型 名称 来源 用途 上手建议 查阅日期".split()
TYPES = ("Skill", "Prompt库", "社区 Prompt", "应用", "接口", "代码", "配套", "指南")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def resources():
    rows = csv.reader(read("data/resources.tsv").splitlines(), delimiter="\t")
    check(next(rows) == FIELDS, "资源表头不匹配")
    seen = set()
    for n, row in enumerate(rows, 2):
        check(len(row) == len(FIELDS) and all(x.strip() == x and x for x in row),
              f"资源表第 {n} 行缺字段、首尾空白或多余制表符")
        cat, kind, title, url, what, tip, date = row
        check(kind in TYPES, f"未知类型 {kind}")
        check(all("|" not in x for x in row), f"第 {n} 行含 Markdown 表格分隔符")
        parts = urlsplit(url)
        check(parts.scheme == "https" and parts.hostname and not parts.username
              and not re.search(r'[\s<>()\\]', url), f"来源格式错误 {url}")
        check(datetime.date.fromisoformat(date).isoformat() == date, f"日期格式错误 {date}")
        for key in [title.casefold(), url.rstrip("/")]:
            check(key not in seen, f"名称或网址重复 {key}")
            seen.add(key)
        yield dict(cat=cat, kind=kind, title=title, url=url, what=what, tip=tip, date=date)


def catalogue(tools, cats):
    lines = ["# AI 工具与资源目录", "",
             f"共 {len(tools)} 条外部资源，按任务分类。点击名称查看原始来源。日期表示查阅页面的时间，不代表功能实测或最后发布日。",
             "", "[使用说明](README.md) · [逐项来源](SOURCES.md) · [中文提示词](PROMPTS.md) · [离线检索页](index.html)", ""]
    for i, cat in enumerate(cats, 1):
        lines.append(f"- [{cat}](#group-{i})")
    for i, cat in enumerate(cats, 1):
        lines.extend(["", f'<a id="group-{i}"></a>', "", f"## {cat}", "",
                      "| 名称与出处 | 类型 | 适用任务 | 上手建议 | 查阅日期 |", "|---|---|---|---|---|"])
        for t in tools:
            if t['cat'] == cat:
                lines.append("| [{title}]({url}) | {kind} | {what} | {tip} | {date} |".format(**t))
    return "\n".join(lines) + "\n"


COMMON_FILES = ["CLAWHUB.md", "data/clawhub-files.json", "openclaw.html", "OPENCLAW.md", "data/openclaw.json", "data/openclaw-list-LICENSE",
                "packs/openclaw/bundled/LICENSE", "packs/openclaw/bundled/skill-creator/license.txt", "packs/openclaw/hub/LICENSE",
                "scripts/fieldnotes.py", "data/fieldnotes.json", "data/social.json", "data/community.json", "reports/discovery.md", "data/trials.json", "reports/qiushi.md", "scripts/discover.py", "data/github.json", "scripts/github_stats.py", "data/curated.json", "UPSTREAM.md", "WORKFLOWS.md", "THIRD_PARTY.md", "data/latest.json", "reports/工具库第二轮.md",
                ".agents/skills/paired-run-audit/assets/demo.csv",
                ".agents/skills/paired-run-audit/scripts/audit.py"]


def community_guide(local,tools,cats):
    items=[i for i in local+tools if i.get('community')]
    repos={i['repo'] for i in items}
    covered={i['repo'] for i in items if i['refs']}
    lines=['# 中文社区补查与用例','',
           '[在线选择](https://labixiaoq.github.io/AI-tools/?via=roundcn) · [只看有中文推荐或清单收录的项目](https://labixiaoq.github.io/AI-tools/?via=cn) · [检索方法与局限](reports/discovery.md) · [第三方许可](THIRD_PARTY.md)','',
           f'共 {len(items)} 个案例，出自 {len(repos)} 个仓库。其中 {len(covered)} 个仓库有中文推荐文章或清单记录，其他来自原仓库及作者说明。推荐可能面向整个仓库。案例由本库编写，检查项供读者试用时核对，未做效果排名。','',
           '按需 Skill 可以从项目根目录直接读取。上游 Prompt 可以打开本库文本后复制。外部项目需要读原仓库的安装说明，尤其注意脚本、账号和数据权限。','']
    for n,cat in enumerate(cats,1):
        count=sum(i['cat']==cat for i in items)
        check(count>=3,'该领域需要补充案例 '+cat)
        lines.append(f'- [{cat} · {count} 项](#case-{n})')
    for n,cat in enumerate(cats,1):
        lines+=['',f'<a id="case-{n}"></a>','',f'## {cat}','']
        for i in items:
            if i['cat']!=cat:
                continue
            links=[f"[{i['repo']} · 原文件]({i['sourceUrl']})"]
            if i.get('authorUrl'):
                links.append(f"[作者原帖]({i['authorUrl']})")
            if i.get('copy'):
                links.append(f"[本库原文]({i['url']})")
            links.extend(f"[{kind} · {label}]({u})" for kind,label,u in i['refs'])
            lines+=[f"### {i['title']}",'',i['what'],'',' · '.join(links),'',i['method'],'',
                    '```text',i.get('call') or i['tip'],'```','','检查时看这几点　'+i['expected'],'']
    return '\n'.join(lines)


def portable_files():
    files=list(fieldnotes.archive_files())
    for name, digest in json.loads(read("data/clawhub-files.json")).items():
        check((name=="data/clawhub-screen.tsv" or name.startswith(("packs/openclaw/hub/","reports/clawhub/")))
              and ".." not in Path(name).parts and hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name)
        files.append(name)
    files.extend(c['path'] for c in json.loads(read("data/openclaw.json")).values() if c.get('path'))
    for item in json.loads(read("data/curated.json")):
        parent=(ROOT/item["path"]).parent
        files.append(item["path"])
        files.extend(str((parent/name).relative_to(ROOT)) for name in item["files"])
    return files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="只检查内容和产物是否同步")
    parser.add_argument("--pack", action="store_true", help="同时生成便于分享的压缩包")
    parser.add_argument("--backup", action="store_true", help="生成含上游资料的个人离线备份")
    args = parser.parse_args()
    for f in COMMON_FILES:
        check((ROOT / f).is_file(), f"缺少配套文件 {f}")
    tools = list(resources())
    cats = list(dict.fromkeys(t["cat"] for t in tools))
    base_only = not (ROOT/'data/sources.json').exists()
    if base_only:
        check(not (ROOT/"data/imports.tsv").exists(), "缺少 data/sources.json")
    local, outputs = build_library(tools, cats, base_only)
    public = [i for i in local if i.get("upstream")]
    outputs["POPULAR.md"] = github_stats.report(github_stats.attach(tools + public))
    outputs["SOURCES.md"] = provenance(local,tools)
    outputs["FIELDNOTES.md"] = fieldnotes.report(local+tools, cats)
    outputs["GLOBAL.md"] = social_guide(local+tools, cats)
    outputs["COMMUNITY.md"] = community_guide(local,tools,cats)
    audit = "experiments/skill-audit/"
    if not base_only and (ROOT/audit/"summary.json").exists():
        reviews = json.loads(read(audit+"summary.json"))
        for item in local:
            if not item.get("source"):
                continue
            name = Path(item["url"]).parent.name
            result = reviews.get(name)
            if not result or result["entry"] != hashlib.sha256(item["source"].encode()).hexdigest():
                continue
            path = audit + result["path"]
            check(re.fullmatch(audit+r"records/(base|retest|retry)/"+re.escape(name)+"/",path),path)
            meta = json.loads(read(path+"meta.json"))
            if item["call"] != "$"+name+" "+meta["question"] or item["expected"] != meta["expected"]:
                continue
            item["audit"] = dict(note=result["note"], first=result["first"], answer=read(path+"answer.md"),
                                 folder=path, files=meta["files"])
    paired = "experiments/paired/"
    if not base_only and (ROOT/paired/"summary.json").exists():
        results = json.loads(read(paired+"summary.json"))
        for item in local:
            if not item.get("source"):
                continue
            name=Path(item['url']).parent.name
            r=results.get(name)
            if r and r["entry"]==hashlib.sha256(item['source'].encode()).hexdigest():
                item["paired"]=dict(r,name=name)
    items = local + tools
    payload = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = read("scripts/template.html")
    check(template.count("__ITEMS__") == 1, "模板缺少数据占位符")
    delivery = ROOT/"experiments/deliverables"
    blind = ROOT/"reports/交付物盲评.html"
    portable_template = template
    if not base_only and blind.is_file():
        template = template.replace('<section><div id="types"', '<section><p style="margin:0 0 16px"><a style="color:#176147" href="reports/交付物盲评.html">成品盲评 · 论文、调研、配图和 PPT ↗</a></p><div id="types"')
    originals = ROOT/"experiments/originals"
    fresh = ROOT/"reports/原版技能盲评.html"
    if not base_only and fresh.is_file():
        template = template.replace('<section><p style="margin:0 0 16px">','<section><p style="margin:0 0 16px"><a style="color:#176147;font-weight:700" href="reports/原版技能盲评.html">原版 Skill 与 Prompt 盲评 ↗</a>　')
    outputs.update({"index.html": template.replace("__ITEMS__", payload),
               "CATALOG.md": catalogue(tools, cats)})
    for filename, content in outputs.items():
        dest = ROOT / filename
        if args.check:
            check(dest.is_file() and read(filename) == content, f"{filename} 需重新生成")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists() or read(filename) != content:
                dest.write_text(content, encoding="utf-8")
    if args.backup:
        check(not base_only,"基础版没有上游资料")
        files=set(portable_files()) | set(outputs) | set(COMMON_FILES) | {"README.md","PROMPTS.md","scripts/build.py","scripts/library.py",
                              "scripts/template.html","data/skills.tsv","data/resources.tsv",
                              "data/local-cases.tsv","data/imports.tsv","data/prompt-cases.tsv",
                              "data/sources.json"}
        if (ROOT/audit/"summary.json").exists():
            files.add("reports/技能实测.md")
            files.update(str(p.relative_to(ROOT)) for p in (ROOT/audit).rglob("*")
                         if p.is_file() and not p.is_symlink() and not any(x.startswith(".") or x=="__pycache__" for x in p.relative_to(ROOT).parts)
                         and (p.parent == ROOT/audit or p.relative_to(ROOT/audit).parts[0] in ("records","checks")))
        if (ROOT/paired/"summary.json").exists():
            files.update(["reports/技能对比实验.md","reports/技能对比实验.html"])
            files.update(str(p.relative_to(ROOT)) for p in (ROOT/paired).rglob("*")
                         if p.is_file() and not p.is_symlink() and not any(x.startswith(".") or x=="__pycache__" for x in p.relative_to(ROOT).parts)
                         and (p.parent == ROOT/paired or p.relative_to(ROOT/paired).parts[0] in ("cases","fixtures","validation")))
        if blind.is_file():
            files.update(["reports/交付物盲评.html","reports/修订复测盲评.html","reports/真实任务实测.md"])
            files.update(str(p.relative_to(ROOT)) for p in delivery.rglob("*")
                         if p.is_file() and not p.is_symlink() and not any(x.startswith(".") or x=="__pycache__" for x in p.relative_to(delivery).parts))
        if fresh.is_file():
            files.update(["reports/原版技能盲评.html","reports/原版对比实验.md"])
            files.update(str(p.relative_to(ROOT)) for p in originals.rglob("*")
                         if p.is_file() and not p.is_symlink() and not any(x in (".DS_Store","__pycache__",".git") for x in p.relative_to(originals).parts))
        files.update(t["url"] for t in local if t.get("source"))
        for record in json.loads(read("data/sources.json")).values():
            files.update(record["folder"]+"/source/"+k for k in record["files"])
        with zipfile.ZipFile(ROOT/"AI-toolkit-local.zip","w",zipfile.ZIP_DEFLATED) as z:
            for file in sorted(files):
                z.write(ROOT/file, "AI-toolkit-local/"+file)
    if args.pack:
        # Only include vetted upstream texts with the accompanying notices.
        starter, pages = build_library(tools, cats, True)
        pages["POPULAR.md"] = github_stats.report(github_stats.attach(tools + [i for i in starter if i.get("upstream")]))
        pages["SOURCES.md"] = provenance(starter,tools)
        pages["FIELDNOTES.md"] = fieldnotes.report(starter+tools, cats)
        pages["GLOBAL.md"] = social_guide(starter+tools, cats)
        pages["COMMUNITY.md"] = community_guide(starter,tools,cats)
        data = json.dumps(starter+tools, ensure_ascii=False, separators=(",",":")).replace("<",r"\u003c")
        pages["index.html"] = portable_template.replace("__ITEMS__", data)
        files = COMMON_FILES + ["PROMPTS.md", "data/resources.tsv", "data/skills.tsv", "data/local-cases.tsv",
                 "scripts/build.py", "scripts/library.py", "scripts/template.html", "CATALOG.md",
                 *(t["url"] for t in starter if t.get("source"))]
        pages["README.md"] = read("README.md").split("<!-- LOCAL -->")[0].rstrip()+"\n"
        with zipfile.ZipFile(ROOT/"AI-toolkit.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(set(files+portable_files())):
                z.write(ROOT/f, "AI-toolkit/"+f)
            for f,s in pages.items():
                z.writestr("AI-toolkit/"+f,s)
    print({"外部资源":len(tools), **{k:sum(i["kind"]==k for i in local)
              for k in ("本地 Skill","按需 Skill","上游 Prompt","提示词")}})


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, StopIteration) as e:
        sys.exit(f"检查失败：{e}")
