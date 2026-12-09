"""Render public GitHub metrics and a contribution trail using only stdlib."""
from datetime import date, datetime, timedelta
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import urllib.request
from zoneinfo import ZoneInfo

USER = 'Bean-Young'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
STAMP = datetime.now(ZoneInfo('Asia/Shanghai')).strftime('%Y-%m-%d')

def fetch(url):
    headers = {'User-Agent': 'YoungBean-profile-visuals', 'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN')
    if token and url.startswith('https://api.github.com/'):
        headers['Authorization'] = 'Bearer ' + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=45) as response:
        return response.read().decode('utf-8')

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days, self.tooltips = {}, {}
        self.tooltip, self.text = None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'td' and a.get('data-date') and a.get('data-level') is not None:
            self.days[a['id']] = {'date': a['data-date'], 'level': int(a['data-level'])}
        if tag == 'tool-tip':
            self.tooltip, self.text = a.get('for'), []

    def handle_data(self, text):
        if self.tooltip:
            self.text.append(text)

    def handle_endtag(self, tag):
        if tag == 'tool-tip' and self.tooltip:
            self.tooltips[self.tooltip] = ''.join(self.text)
            self.tooltip, self.text = None, []

def text(x, y, value, size=16, fill='#4e4b69', weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{escape(str(value))}</text>'

def svg(width, height, content, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title, quote=True)}"><title>{escape(title)}</title><g font-family="Arial,Helvetica,sans-serif">{content}</g></svg>'

def background(w, h, color='#fafaff'):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{color}" stroke="#e5e3f1"/>'

def main():
    profile = json.loads(fetch(f'https://api.github.com/users/{USER}'))
    repos = []
    page = 1
    while True:
        items = json.loads(fetch(f'https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}'))
        repos.extend(r for r in items if not r.get('private'))
        if len(items) < 100:
            break
        page += 1
    originals = [r for r in repos if not r['fork']]
    html = fetch(f'https://github.com/users/{USER}/contributions')
    parser = Calendar()
    parser.feed(html)
    if len(parser.days) < 350:
        raise ValueError('Incomplete contribution calendar; refusing to replace valid assets')
    days = []
    for key, day in parser.days.items():
        tip = parser.tooltips.get(key, '')
        if not tip:
            raise ValueError('Missing contribution count for ' + day['date'])
        match = re.search(r'([\d,]+) contributions?\b', tip)
        if not match and 'No contributions' not in tip:
            raise ValueError('Unrecognized contribution tooltip: ' + tip)
        count = int(match.group(1).replace(',', '')) if match else 0
        days.append({**day, 'count': count})
    days.sort(key=lambda d: d['date'])
    if len({d['date'] for d in days}) != len(days):
        raise ValueError('Duplicate dates')
    total = sum(d['count'] for d in days)
    heading = re.search(r'id="js-contribution-activity-description"[^>]*>(.*?)</h2>', html, re.S)
    if not heading:
        raise ValueError('Missing total contribution heading')
    advertised = re.search(r'([\d,]+)\s+contributions?', heading.group(1))
    if not advertised or int(advertised.group(1).replace(',', '')) != total:
        raise ValueError('Contribution counts do not match GitHub total')
    longest = current = 0
    for day in days:
        current = current + 1 if day['count'] else 0
        longest = max(longest, current)
    stats = {
        'updated_on': STAMP, 'timezone': 'Asia/Shanghai',
        'public_repositories': len(repos),
        'stars_received_on_original_repositories': sum(r['stargazers_count'] for r in originals),
        'forks_received_on_original_repositories': sum(r['forks_count'] for r in originals),
        'followers': profile['followers'], 'contributions_last_year': total,
        'active_days_last_year': sum(d['count'] > 0 for d in days),
        'longest_streak_last_year': longest,
        'first_day': days[0]['date'], 'last_day': days[-1]['date'],
        'days': days,
    }
    ASSETS.mkdir(exist_ok=True)
    content = background(560, 205) + text(24, 34, 'GitHub at a glance', 19, '#45405f', 700)
    metrics = [
        ('Public repositories', stats['public_repositories'], '#6d5aab'),
        ('Stars received', stats['stars_received_on_original_repositories'], '#a76635'),
        ('Forks received', stats['forks_received_on_original_repositories'], '#3d7f85'),
        ('Followers', stats['followers'], '#ad6082'),
    ]
    for index, (label, value, color) in enumerate(metrics):
        x, y = 26 + (index % 2) * 274, 84 + (index // 2) * 70
        content += text(x, y, f'{value:,}', 32, color, 700) + text(x+68, y-3, label, 14)
    content += text(24, 185, 'Stars & forks: original public repos · Updated ' + STAMP, 10, '#74718a')
    (ASSETS/'github-stats.svg').write_text(svg(560, 205, content, 'Public GitHub repository statistics'))
    content = background(560, 150, '#fffaf6') + text(24, 34, 'A year of showing up', 19, '#705245', 700)
    for x, value, label, color in [
        (26, total, 'Contributions', '#a76635'),
        (218, stats['active_days_last_year'], 'Active days', '#6d5aab'),
        (404, longest, 'Longest streak · days', '#3d7f85'),
    ]:
        content += text(x, 85, f'{value:,}', 34, color, 700) + text(x, 112, label, 12)
    content += text(24, 136, days[0]['date'] + ' — ' + days[-1]['date'], 10, '#847465')
    (ASSETS/'contribution-stats.svg').write_text(svg(560, 150, content, 'GitHub contribution statistics for the last year'))

    # Every cell and the animated trail refer to actual GitHub contribution days.
    colors = ['#f0edf7', '#ded4fa', '#bca5ee', '#9474ce', '#6d4da7']
    first = date.fromisoformat(days[0]['date'])
    first -= timedelta(days=(first.weekday()+1) % 7)
    content = background(900, 235, '#fdfcff') + text(25, 35, 'One year of building', 21, '#504367', 700)
    month = None
    trail = []
    for day in days:
        when = date.fromisoformat(day['date'])
        week = (when-first).days // 7
        row = (when.weekday()+1) % 7
        x, y = 52 + week*15, 78 + row*15
        if when.month != month:
            content += text(x, 64, when.strftime('%b'), 11, '#80758e')
            month = when.month
        content += f'<rect x="{x}" y="{y}" width="11" height="11" rx="3" fill="{colors[day["level"]]}"><title>{day["date"]}: {day["count"]} contributions</title></rect>'
        if day['count']:
            trail.append((x+5.5,y+5.5))
    for row, label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]:
        content += text(14, 87+row*15, label, 10, '#80758e')
    content += text(25, 213, 'A little comet follows real contribution days.', 12, '#80758e')
    content += text(681, 213, 'Less', 11, '#80758e')
    for i,c in enumerate(colors):
        content += f'<rect x="{716+i*18}" y="203" width="12" height="12" rx="3" fill="{c}"/>'
    content += text(813, 213, 'More', 11, '#80758e')
    (ASSETS/'contributions-still.svg').write_text(svg(900, 235, content, 'GitHub contribution calendar'))
    if len(trail)>1:
        keyframes = ''.join(f'{i/(len(trail)-1)*100:.3f}%{{transform:translate({x}px,{y}px)}}' for i,(x,y) in enumerate(trail))
        content += '<style>.comet{animation:journey 32s linear infinite}@keyframes journey{'+keyframes+'}@media(prefers-reduced-motion:reduce){.comet{display:none}}</style>'
        content += '<g class="comet"><circle r="9" fill="#ffc8a7" opacity=".4"/><circle r="4" fill="#d67952" stroke="white" stroke-width="1.5"/></g>'
    (ASSETS/'contributions.svg').write_text(svg(900, 235, content, 'Animated trail across real GitHub contributions'))
    (ASSETS/'github-data.json').write_text(json.dumps(stats, indent=2)+'\n')
    print(json.dumps({k:v for k,v in stats.items() if k!='days'}, indent=2))

if __name__ == '__main__':
    main()
