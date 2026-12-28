"""Search public GitHub metadata via gh. Print candidates only, never install them."""
import argparse
import json
import subprocess

QUERIES = [
    "qiushi-skill in:name",
    "求是 skill in:name,description,readme",
    "矛盾论 skill in:name,description,readme",
    "实践论 skill in:name,description,readme",
    "调查研究 skill in:name,description",
    "毛选 skill in:name,description",
    "辩证 skill in:name,description",
    "方法论 skill in:name,description",
    "思维模型 skill in:name,description",
    "第一性原理 skill in:name,description",
    "topic:methodology topic:skills",
    "mental models skill in:name,description",
    "decision making skill in:name,description",
    "思维 skill in:name,description",
    "user:HughYau",
    "复盘 skill in:name,description",
    "实事求是 in:name,description",
    "批判性思维 skill in:name,description"
]


def main():
    parser = argparse.ArgumentParser(description='按中文方法、英文任务和 GitHub 主题查找候选项目')
    parser.add_argument('queries', nargs='*', help='可选的自定义 GitHub 检索式')
    parser.add_argument('--pages', type=int, default=1, choices=range(1,11))
    args = parser.parse_args()
    found = {}
    for query in args.queries or QUERIES:
        for page in range(1, args.pages+1):
            output = subprocess.check_output([
                'gh','api','-X','GET','search/repositories','-f','q='+query+' archived:false',
                '-f','sort=stars','-f','per_page=100','-f','page='+str(page),
                '--jq','.items|map({repo:.full_name,stars:.stargazers_count,url:.html_url})'])
            items = json.loads(output)
            for item in items:
                row = found.setdefault(item['repo'].casefold(),dict(item,queries=[]))
                if query not in row['queries']:
                    row['queries'].append(query)
            if len(items)<100:
                break
    print(json.dumps(list(found.values()),ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
