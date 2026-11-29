"""Render the last twelve complete Sunday–Saturday weeks from GitHub's calendar."""
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ASSET = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"


def render(weeks, today):
    daily = {
        date.fromisoformat(day["date"]): day["contributionCount"]
        for week in weeks for day in week["contributionDays"]
    }
    this_sunday = today - timedelta(days=(today.weekday() + 1) % 7)
    start = this_sunday - timedelta(weeks=12)
    end = this_sunday - timedelta(days=1)
    sundays = [start + timedelta(weeks=i) for i in range(12)]
    # Indexing every date also prevents missing API data from becoming zero bars.
    counts = [sum(daily[sunday + timedelta(days=i)] for i in range(7)) for sunday in sundays]
    peak = max(1, max(counts))
    bars = []
    for i, (sunday, count) in enumerate(zip(sundays, counts)):
        x = 269 + i * 45
        height = round(count / peak * 77)
        bars.append(f'<g><title>Week of {sunday.isoformat()}: {count}</title>')
        bars.append(f'<text x="{x}" y="{133-height}" text-anchor="middle" font-size="14">{count}</text>')
        bars.append(f'<rect x="{x-12}" y="{140-height}" width="24" height="{height}" fill="#ff6600"/>')
        bars.append(f'<path d="M{x-12} 140h24" stroke="#86877d"/></g>')
    period = f'{start.strftime("%d %b %Y")} – {end.strftime("%d %b %Y")}'
    first = start.strftime("%d %b")
    last = sundays[-1].strftime("%d %b")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="810" height="184" viewBox="0 0 810 184" role="img" aria-labelledby="title description">
  <title id="title">GitHub contributions over twelve complete weeks</title>
  <desc id="description">{period}. Weekly counts, oldest first: {", ".join(map(str, counts))}.</desc>
  <rect width="810" height="184" rx="9" fill="#23251f"/>
  <g fill="#f5f5ee" font-family="Arial,Helvetica,sans-serif">
    <text x="23" y="38" font-family="monospace" font-size="15" fill="#ff9c58">12 COMPLETE WEEKS</text>
    <text x="20" y="101" font-size="63" font-weight="bold">{sum(counts):,}</text>
    <text x="25" y="127" font-size="19">GitHub contributions</text>
    <text x="25" y="158" font-size="13" fill="#d2d2c7">{period}</text>
    <path d="M230 23v139" stroke="#575a4e"/>
    {"".join(bars)}
    <g font-family="monospace" font-size="13" fill="#d2d2c7">
      <text x="256" y="163">{first}</text><text x="510" y="163" text-anchor="middle">WEEK STARTING</text>
      <text x="777" y="163" text-anchor="end">{last}</text>
    </g>
  </g>
</svg>
'''


if __name__ == "__main__":
    payload = json.load(sys.stdin)
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    chart = render(weeks, datetime.now(timezone.utc).date())
    ASSET.write_text(chart, encoding="utf-8")
