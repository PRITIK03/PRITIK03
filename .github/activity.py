"""Combine the 3D action's calendar and GitHub's public language byte counts."""

import json
import os
from collections import Counter
from datetime import date
from itertools import groupby, takewhile
from pathlib import Path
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


def skyline(calendar):
    # Reuse identical towers, retaining the action's original heights and faces.
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    towers, positions = {}, []
    for cell in calendar:
        position = cell.attrib["transform"]
        faces = ET.Element(cell.tag)
        faces.extend(cell)
        shape = ET.tostring(faces, encoding="unicode").replace(' xmlns="http://www.w3.org/2000/svg"', '')
        key = towers.setdefault(shape, f"day{len(towers)}")
        positions.append(f'<use xlink:href="#{key}" transform="{position}"/>')
    definitions = "\n".join(f'<g id="{key}">{shape}</g>' for shape, key in towers.items())
    # A shallower viewing angle leaves room for the three columns above.
    return (f"<defs>\n{definitions}\n</defs>\n"
            '<g id="skyline" transform="matrix(1 -.435 0 1 22 202)">\n'
            + "\n".join(positions) + "\n</g>")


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

    def row(x, y, label, value):
        return (f'<text x="{x}" y="{y}">{escape(label)}</text>'
                f'<text class="value" x="{x + 335}" y="{y}">{value}</text>')

    lang_rows = "\n".join(row(896, 113 + 43 * i, name, f"{count/size:.1%}")
                          for i, (name, count) in enumerate(languages.most_common(3)))
    colors = "\n".join(line for line in source.findtext("{*}style").splitlines()
                       if line.startswith(".cont-"))
    if colors.count("fill:") != 15:
        raise ValueError("Missing skyline colors")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="596" viewBox="0 0 1280 596" role="img" aria-labelledby="title desc">
<title id="title">GitHub activity from {start} to {end}</title>
<desc id="desc">{total:,} contributions over {sum(active)} active days. Streaks cover this calendar. Language shares are by bytes across public, non-fork repositories.</desc>
<style>
text {{ font: 26px "Segoe UI", Arial, sans-serif; fill: #D1C9DE; }}
.heading {{ font-weight: 700; font-size: 31px; fill: #FFF7F2; }}
.value {{ text-anchor: end; font-weight: 700; fill: #FFF7F2; }}
@media (prefers-reduced-motion: no-preference) {{
  .light {{ animation: pass 13s cubic-bezier(.35, 0, .65, 1) -2s infinite; }}
}}
@keyframes pass {{
  0% {{ transform: translateX(0); }}
  72%,100% {{ transform: translateX(1800px); }}
}}
@media (max-width: 570px) {{
  text {{ font-size: 33px; }}
  .heading {{ font-size: 37px; }}
}}
{colors}
</style>
<rect width="1280" height="596" rx="22" fill="#100D1C"/>
<path d="M426 41V207M853 41V207" stroke="#3F354F" stroke-width="2"/>
<g fill="none" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
  <path stroke="#68FFDB" d="M47 58H55L61 40L70 68L76 51H84"/>
  <path stroke="#FF9774" d="M490 37L474 57H488L484 71L505 49H490Z"/>
  <path stroke="#F989CA" d="M906 45L895 55L906 65M923 45L934 55L923 65M919 39L910 71"/>
</g>
<text class="heading" x="100" y="65">GitHub stats</text>
<text class="heading" x="522" y="65">Streaks</text>
<text class="heading" x="951" y="65">Top languages</text>
{row(48, 113, "Contributions", f"{total:,}")}
{row(48, 156, "Source repos", len(repos))}
{row(48, 199, "Stars / forks", f"{stars} / {forks}")}
{row(472, 113, "Current", f"{current} d")}
{row(472, 156, "Longest", f"{longest} d")}
{row(472, 199, "Active days", sum(active))}
{lang_rows}
{skyline(calendar)}
<defs>
  <mask id="faces" mask-type="alpha" maskUnits="userSpaceOnUse" x="0" y="210" width="1280" height="386">
    <use xlink:href="#skyline"/>
  </mask>
  <linearGradient id="sunlight">
    <stop stop-color="#A4F9FF" stop-opacity="0"/>
    <stop offset=".5" stop-color="#FFF8D5" stop-opacity=".25"/>
    <stop offset="1" stop-color="#FF9169" stop-opacity="0"/>
  </linearGradient>
</defs>
<g mask="url(#faces)">
  <g class="light">
    <rect x="-310" y="210" width="310" height="386" transform="skewX(-18)" fill="url(#sunlight)"/>
  </g>
</g>
<text x="48" y="546">{start:%d %b %Y} &#8212; {end:%d %b %Y}</text>
</svg>
"""


if __name__ == "__main__":
    source = ET.parse("profile-3d-contrib/skyline.svg").getroot()
    image = render(source, list(repositories()))
    ET.fromstring(image)
    Path("assets/activity.svg").write_text(image, encoding="utf-8")
