"""Render the last year of activity and track public project releases."""
from collections import Counter
from html import escape
from pathlib import Path
import json
import os
import urllib.request

query = """
query {
  user(login:"afnanjhadwale"){
    contributionsCollection {
      contributionCalendar {weeks {contributionDays {weekday date contributionCount}}}
    }
    repositories(first:60,ownerAffiliations:[OWNER],privacy:PUBLIC,orderBy:{field:PUSHED_AT,direction:DESC}){
      nodes {
        name isFork isArchived url pushedAt
        languages(first:15,orderBy:{field:SIZE,direction:DESC}) {edges {size node {name}}}
        latestRelease {tagName publishedAt url}
      }
    }
  }
}"""

def fetch():
    request = urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query':query}).encode(),
        headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=35) as response:
        result=json.load(response)
    if result.get('errors'):
        raise ValueError([e['message'] for e in result['errors']])
    return result['data']['user']

def chart(user,projects):
    weeks=user['contributionsCollection']['contributionCalendar']['weeks'][-52:]
    counts=[d['contributionCount'] for week in weeks for d in week['contributionDays']]
    lang=Counter()
    for repo in projects:
        for l in repo['languages']['edges']:
            lang[l['node']['name']]+=l['size']
    svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="386" viewBox="0 0 1080 386" role="img">
<title>GitHub contributions and repository language mix</title>
<rect width="1080" height="386" rx="20" fill="#0c1c2b"/>
<style>text{font-family:monospace;fill:#dff5f1;font-size:21px}
@media(prefers-reduced-motion:no-preference){.snake{animation:crawl 27s linear infinite}
@keyframes crawl{from{stroke-dashoffset:180}to{stroke-dashoffset:-7400}}}</style>''']
    def text(x,y,v):
        svg.append(f'<text x="{x}" y="{y}">{escape(v)}</text>')
    text(42,48,f'{sum(counts)} contributions   /   {sum(c>0 for c in counts)} active days')
    text(766,48,'52 weeks · '+weeks[-1]['contributionDays'][-1]['date'])
    palette=['#23394b','#215e5a','#248979','#43bda1','#82edd3']
    for i,week in enumerate(weeks):
        for d in week['contributionDays']:
            n=d['contributionCount']
            x,y=46+i*19,78+d['weekday']*19
            color=palette[min(4,n.bit_length())]
            svg.append(f'<rect x="{x}" y="{y}" width="15" height="15" rx="3" fill="{color}"><title>{d["date"]} · {n}</title></rect>')
    path='M53 85'+' v19'.join(' H1022' if i%2==0 else ' H53' for i in range(7))
    svg.append(f'<path class="snake" d="{path}" stroke="#ffbd6b" fill="none" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="112 7500" stroke-dashoffset="-350"/>')
    text(45,252,'Languages by bytes  /  public projects')
    x=46
    colors=['#70e2c6','#efb56c','#8bbdff','#e999ac','#a69ce6']
    rows=lang.most_common(4)
    other=sum(lang.values())-sum(v for k,v in rows)
    if other:rows.append(('Other',other))
    for i,(name,v) in enumerate(rows):
        w=984*v/sum(lang.values())
        svg.append(f'<rect x="{x:.2f}" y="272" width="{w:.2f}" height="20" fill="{colors[i]}"/>')
        svg.append(f'<circle cx="{55+i*198}" cy="331" r="7" fill="{colors[i]}"/>')
        text(72+i*198,338,name[:11])
        text(72+i*198,365,f'{100*v/sum(lang.values()):.1f}%')
        x+=w
    return '\n'.join(svg+['</svg>',''])

if __name__=='__main__':
    data=fetch()
    repos=[r for r in data['repositories']['nodes'] if not r['isFork'] and not r['isArchived'] and r['name']!='afnanjhadwale']
    Path('assets/activity.svg').write_text(chart(data,repos),encoding='utf8')
    releases=sorted([r['latestRelease'] for r in repos if r['latestRelease']],key=lambda v:v['publishedAt'],reverse=True)
    lines=['# Public project activity','','[Portfolio](https://afnanjhadwale.github.io/) · [Profile](https://github.com/afnanjhadwale)','','## Recent pushes','']
    for r in repos[:5]:
        if r['pushedAt']:lines.append(f"- {r['pushedAt'][:10]} · [{r['name']}]({r['url']})")
    lines.extend(['','## Latest releases',''])
    for v in releases[:5]:
        lines.append(f"- {v['publishedAt'][:10]} · [{v['url'].split('/')[4]} {v['tagName'].replace(']','')}]({v['url']})")
    lines+=['','![Contribution calendar and language mix](assets/activity.svg)','','The calendar shows the most recent 52 calendar weeks. The moving line is decorative. Language shares use GitHub’s byte counts for public, non-fork, non-archived projects, excluding this profile.','']
    Path('ACTIVITY.md').write_text('\n'.join(lines),encoding='utf8')
