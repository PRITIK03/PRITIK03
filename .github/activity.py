"""Combine the 3D action's calendar and GitHub's public language byte counts."""

import json
import os
from collections import Counter, defaultdict
from datetime import date
from itertools import groupby, takewhile
from pathlib import Path
from string import Template
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    repositories(first: 100, after: $after, ownerAffiliations: [OWNER],
                 privacy: PUBLIC, isFork: false) {
      nodes {
        stargazerCount
        forkCount
        languages(first: 100, orderBy: {field: SIZE, direction: DESC}) {
          totalSize
          edges { size node { name } }
        }
      }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def repositories():
    variables = {"login": os.environ["USERNAME"]}
    while True:
        request = Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": QUERY, "variables": variables}).encode(),
            headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                     "Content-Type": "application/json"},
        )
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
        if result.get("errors"):
            raise RuntimeError(result["errors"])
        page = result["data"]["user"]["repositories"]
        yield from page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return
        variables["after"] = page["pageInfo"]["endCursor"]


def streaks(active):
    # The current day is still open. Yesterday's run counts until the day closes.
    completed = active if active[-1] else active[:-1]
    current = sum(takewhile(bool, reversed(completed)))
    longest = max((sum(days) for _, days in groupby(active)), default=0)
    return current, longest


HERE = Path(__file__).resolve().parent


def prism(height, level, color):
    """Project a day onto the same axes as the calendar deck."""
    roof = -height
    # Two shaded sides with lit floors on taller buildings.
    floors = ' '.join(f'M-16 {-y + 13}l14 1.4M2 {-y + 14}l14 -11.9'
                      for y in range(6, height-3, 7))
    windows = (f'<path d="{floors}" stroke="{color}" stroke-width="1.5" '
               'opacity=".7" fill="none"/>') if floors and level else ''
    return (f'<path fill="{color}" d="M-18 {roof+15.3:g}l18 1.8 18-15.3v{height}'
            'L0 17.1 -18 15.3Z"/>'
            f'<path fill="#070C32" opacity=".24" d="M-18 {roof+15.3:g}l18 1.8v{height}L-18 15.3Z"/>'
            f'<path fill="#160F42" opacity=".58" d="M0 {roof+17.1:g}l18-15.3v{height}L0 17.1Z"/>'
            f'{windows}<path fill="{color}" d="M0 {roof}l18 1.8-18 15.3-18-1.8Z"/>'
            f'<path d="M-18 {roof+15.3:g}l18 1.8 18-15.3" fill="none" stroke="white" opacity=".36"/>')


def skyline(calendar, start, colors):
    # The pinned 3D action outputs one group per date. Preserve its activity
    # levels and relative heights, but use a wider camera angle for the README.
    towers, weeks = {}, defaultdict(list)
    offset = (start.weekday() + 1) % 7
    heights = [float(cell[1].get('height')) for cell in calendar]
    scale = 104 / max(1, max(heights))
    for i, (cell, height) in enumerate(zip(calendar, heights)):
        level = int(cell[0].get('class').split('-')[-1])
        week, day = divmod(i + offset, 7)
        x, y = 180 + (week-day)*20, 356 + week*2 + day*17
        key = towers.setdefault((round(height*scale), level), f't{len(towers)}')
        weeks[week].append(f'<use xlink:href="#{key}" x="{x}" y="{y}"/>')
    definitions = '\n'.join(f'<g id="{key}">{prism(h, level, colors[level])}</g>'
                            for (h, level), key in towers.items())
    # A small lift travels across the weeks. The height of each bar stays fixed.
    columns = '\n'.join(
        f'<g class="week" style="animation-delay:{i*.115-12:.3f}s">{"".join(cells)}</g>'
        for i, cells in weeks.items())
    return f'<defs>\n{definitions}\n</defs>\n{columns}'


def render(source, repos):
    # In the pinned renderer the first group holds one tower per calendar day.
    # Skip its radar chart and language pie to avoid repeating the stats row.
    calendar, *_, footer = source.findall("{*}g")
    labels = [text.text for text in footer.findall("{*}text")]
    start, end = map(date.fromisoformat, labels[-1].split(" / "))
    total = int(labels[0].replace(",", ""))
    active = [cell[0].get("class") != "cont-top-0" for cell in calendar]
    if len(active) != (end - start).days + 1 or not active:
        raise ValueError("Incomplete contribution calendar")
    current, longest = streaks(active)
    languages = Counter()
    size = stars = forks = 0
    for repo in repos:
        stars += repo["stargazerCount"]
        forks += repo["forkCount"]
        size += repo["languages"]["totalSize"]
        for edge in repo["languages"]["edges"]:
            languages[edge["node"]["name"]] += edge["size"]
    if not size:
        raise ValueError("No public language data")

    shares = [(name, count / size) for name, count in languages.most_common(3)]
    return compose(calendar, start, end, total, current, longest, sum(active),
                   len(repos), stars, forks, shares)


def compose(calendar, start, end, total, current, longest, active, repos, stars, forks, shares):
    colors = json.loads((HERE / 'skyline.json').read_text())['contribColors']
    rows = []
    for i, (name, share) in enumerate(shares):
        y = 109 + i*43
        color = colors[(4, 2, 3)[i]]
        # A fixed label area keeps long language names clear of the bars.
        fit = ' textLength="176" lengthAdjust="spacingAndGlyphs"' if len(name) > 10 else ''
        rows.append(f'<text x="873" y="{y}"{fit}>{escape(name)}</text>'
                    f'<path d="M1067 {y-9}h83" stroke="#352D50" stroke-width="9"/>'
                    f'<path d="M1067 {y-9}h{83*share:.2f}" stroke="{color}" stroke-width="9"/>'
                    f'<text x="1239" y="{y}" text-anchor="end" class="amount">{share:.1%}</text>')
    legend = ''.join(f'<rect x="{986+30*i}" y="611" width="23" height="23" rx="5" fill="{c}"/>'
                     for i, c in enumerate(colors))
    template = Template((HERE / "activity.svg.in").read_text(encoding="utf-8"))
    return template.substitute(
        start=start.strftime('%d %b %Y'), end=end.strftime('%d %b %Y'), total=f'{total:,}',
        current=current, longest=longest, active=active, repos=repos,
        stars=stars, forks=forks, languages='\n'.join(rows), legend=legend,
        skyline=skyline(calendar, start, colors))


if __name__ == "__main__":
    source = ET.parse("profile-3d-contrib/skyline.svg").getroot()
    image = render(source, list(repositories()))
    ET.fromstring(image)
    Path("assets/skyline.svg").write_text(image, encoding="utf-8")
