"""Build the static company-research index published by GitHub Pages."""

from __future__ import annotations

import argparse
import html
import re
import sys
import tempfile
from dataclasses import dataclass
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROFILES_DIR = REPO_ROOT / "profiles"
PROFILE_NAME = re.compile(
    r"^(?P<symbol>[A-Za-z0-9]+\.[A-Za-z]+)-"
    r"(?P<date>\d{4}-\d{2}-\d{2})(?P<variant>-[^.]+)?\.html$"
)
TITLE_DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


class _TitleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_title = False
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "title":
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.parts.append(data)

    @property
    def title(self) -> str:
        return " ".join("".join(self.parts).split())


@dataclass(frozen=True)
class Profile:
    company: str
    symbol: str
    market: str
    as_of: date
    variant: str
    filename: str
    markdown_filename: str | None


def _title_from_document(document: str) -> str:
    parser = _TitleParser()
    parser.feed(document)
    return parser.title


def _company_from_title(title: str, symbol: str) -> str:
    escaped_symbol = re.escape(symbol)
    patterns = (
        rf"Profile\s*[—-]\s*(.+?)\s*[（(]\s*{escaped_symbol}",
        rf"^(.+?)\s*[（(]\s*{escaped_symbol}",
    )
    for pattern in patterns:
        match = re.search(pattern, title, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return symbol


def _market_for(symbol: str) -> str:
    suffix = symbol.rsplit(".", 1)[-1].upper()
    return {"SH": "A股", "SZ": "A股", "HK": "港股", "US": "美股"}.get(suffix, "其他")


def discover_profiles(profiles_dir: Path) -> list[Profile]:
    profiles: list[Profile] = []
    for path in sorted(profiles_dir.glob("*.html")):
        if path.name == "index.html":
            continue
        match = PROFILE_NAME.fullmatch(path.name)
        if match is None:
            continue

        document = path.read_text(encoding="utf-8")
        title = _title_from_document(document)
        filename_date = date.fromisoformat(match.group("date"))
        title_dates = TITLE_DATE.findall(title)
        as_of = date.fromisoformat(title_dates[-1]) if title_dates else filename_date
        markdown_path = path.with_suffix(".md")
        profiles.append(
            Profile(
                company=_company_from_title(title, match.group("symbol")),
                symbol=match.group("symbol").upper(),
                market=_market_for(match.group("symbol")),
                as_of=as_of,
                variant=(match.group("variant") or "").removeprefix("-"),
                filename=path.name,
                markdown_filename=markdown_path.name if markdown_path.exists() else None,
            )
        )
    return sorted(
        profiles,
        key=lambda profile: (
            profile.as_of,
            profile.company.casefold(),
            profile.symbol,
            profile.variant,
        ),
        reverse=True,
    )


def latest_profiles(profiles: list[Profile]) -> list[Profile]:
    latest_by_symbol: dict[str, Profile] = {}
    for profile in profiles:
        current = latest_by_symbol.get(profile.symbol)
        if current is None or (profile.as_of, profile.variant) > (
            current.as_of,
            current.variant,
        ):
            latest_by_symbol[profile.symbol] = profile
    return sorted(
        latest_by_symbol.values(),
        key=lambda profile: (profile.as_of, profile.company.casefold(), profile.symbol),
        reverse=True,
    )


def _profile_rows(profiles: list[Profile]) -> str:
    rows: list[str] = []
    for profile in profiles:
        variant = html.escape(profile.variant or "正式版")
        source = (
            f'<a class="source-link" href="{html.escape(profile.markdown_filename)}">源文件</a>'
            if profile.markdown_filename
            else '<span class="source-missing">未附源文件</span>'
        )
        search_text = " ".join(
            (profile.company, profile.symbol, profile.market, profile.as_of.isoformat())
        ).casefold()
        rows.append(
            "\n".join(
                (
                    f'<tr data-market="{html.escape(profile.market)}" '
                    f'data-search="{html.escape(search_text)}">',
                    f"  <td><strong>{html.escape(profile.company)}</strong>"
                    f'<span class="symbol">{html.escape(profile.symbol)}</span></td>',
                    f'  <td><span class="market market-{profile.market}">'
                    f"{html.escape(profile.market)}</span></td>",
                    f'  <td><time datetime="{profile.as_of.isoformat()}">'
                    f"{profile.as_of.isoformat()}</time></td>",
                    f"  <td>{variant}</td>",
                    f'  <td class="actions"><a class="report-link" '
                    f'href="{html.escape(profile.filename)}">阅读报告</a>{source}'
                    '<span class="status">最新</span></td>',
                    "</tr>",
                )
            )
        )
    return "\n".join(rows)


def render_index(profiles: list[Profile]) -> str:
    profiles = latest_profiles(profiles)
    companies = len({profile.symbol for profile in profiles})
    markets = len({profile.market for profile in profiles})
    latest_date = max((profile.as_of for profile in profiles), default=None)
    latest_label = latest_date.isoformat() if latest_date else "暂无"
    rows = _profile_rows(profiles)
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="AH Research 公司价值投资研究档案">
  <title>公司研究档案 · AH Research</title>
  <style>
    :root {{
      color-scheme: light;
      --ink: #202124;
      --muted: #667085;
      --line: #d8dde3;
      --soft: #f5f7f8;
      --accent: #0b57d0;
      --positive: #137333;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      background: #fff;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
        "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
      font-size: 15px;
      line-height: 1.55;
      letter-spacing: 0;
    }}
    a {{ color: var(--accent); text-underline-offset: 3px; }}
    .masthead {{ border-bottom: 1px solid var(--line); background: #f8fafb; }}
    .masthead-inner, main, footer {{ width: min(1120px, calc(100% - 40px)); margin: 0 auto; }}
    .masthead-inner {{ padding: 42px 0 34px; }}
    .brand {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      margin: 0 0 14px;
      color: #344054;
      font-size: 13px;
      font-weight: 700;
    }}
    .brand-mark {{
      display: grid;
      width: 30px;
      height: 30px;
      place-items: center;
      border: 1px solid #98a2b3;
      border-radius: 6px;
      background: #fff;
      color: #101828;
      font-size: 11px;
    }}
    h1 {{ margin: 0; font-size: 34px; line-height: 1.25; letter-spacing: 0; }}
    .subtitle {{ max-width: 700px; margin: 10px 0 0; color: var(--muted); font-size: 16px; }}
    .stats {{ display: flex; flex-wrap: wrap; gap: 0; margin-top: 28px; }}
    .stat {{ min-width: 140px; padding: 0 24px; border-left: 1px solid var(--line); }}
    .stat:first-child {{ padding-left: 0; border-left: 0; }}
    .stat strong {{ display: block; font-size: 21px; font-variant-numeric: tabular-nums; }}
    .stat span {{ color: var(--muted); font-size: 13px; }}
    main {{ padding: 32px 0 56px; }}
    .toolbar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
      margin-bottom: 20px;
    }}
    .search {{
      width: min(360px, 100%);
      height: 40px;
      padding: 0 12px;
      border: 1px solid #98a2b3;
      border-radius: 6px;
      color: var(--ink);
      background: #fff;
      font: inherit;
    }}
    .search:focus {{ outline: 2px solid #84adff; outline-offset: 1px; }}
    .filters {{ display: inline-flex; border: 1px solid #98a2b3; border-radius: 6px; overflow: hidden; }}
    .filter {{
      min-width: 58px;
      height: 38px;
      padding: 0 13px;
      border: 0;
      border-left: 1px solid #98a2b3;
      color: #344054;
      background: #fff;
      font: inherit;
      cursor: pointer;
    }}
    .filter:first-child {{ border-left: 0; }}
    .filter[aria-pressed="true"] {{ color: #fff; background: #344054; }}
    .table-wrap {{ overflow-x: auto; border-top: 2px solid #344054; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th, td {{ padding: 13px 12px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }}
    th {{ color: #475467; background: var(--soft); font-size: 12px; font-weight: 700; }}
    td:first-child {{ min-width: 180px; }}
    .symbol {{ display: block; margin-top: 2px; color: var(--muted); font-size: 12px; font-variant-numeric: tabular-nums; }}
    .market {{ display: inline-block; min-width: 42px; color: #344054; font-weight: 600; }}
    .market-A股 {{ color: #b42318; }}
    .market-港股 {{ color: #175cd3; }}
    .market-美股 {{ color: #067647; }}
    time {{ font-variant-numeric: tabular-nums; white-space: nowrap; }}
    .actions {{ min-width: 230px; white-space: nowrap; }}
    .report-link {{ font-weight: 700; }}
    .source-link {{ margin-left: 14px; color: #475467; }}
    .source-missing {{ margin-left: 14px; color: #98a2b3; }}
    .status {{
      display: inline-block;
      margin-left: 14px;
      padding: 1px 7px;
      border: 1px solid #75b985;
      border-radius: 999px;
      color: var(--positive);
      background: #ecf8ef;
      font-size: 12px;
      font-weight: 700;
    }}
    .empty {{ display: none; padding: 48px 12px; border-bottom: 1px solid var(--line); color: var(--muted); text-align: center; }}
    footer {{ padding: 20px 0 36px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }}
    @media (max-width: 720px) {{
      .masthead-inner, main, footer {{ width: min(100% - 28px, 1120px); }}
      .masthead-inner {{ padding: 30px 0 26px; }}
      h1 {{ font-size: 28px; }}
      .stat {{ min-width: 112px; padding: 0 14px; }}
      .toolbar {{ align-items: stretch; flex-direction: column; }}
      .search {{ width: 100%; }}
      .filters {{ align-self: flex-start; max-width: 100%; }}
      .filter {{ min-width: 52px; padding: 0 10px; }}
      th, td {{ padding: 11px 9px; }}
    }}
  </style>
</head>
<body>
  <header class="masthead">
    <div class="masthead-inner">
      <p class="brand"><span class="brand-mark" aria-hidden="true">AH</span>AH RESEARCH</p>
      <h1>公司研究档案</h1>
      <p class="subtitle">基于公开披露、长期财务数据与业务战略变化形成的价值投资研究。</p>
      <div class="stats" aria-label="档案概览">
        <div class="stat"><strong>{companies}</strong><span>家公司</span></div>
        <div class="stat"><strong>{len(profiles)}</strong><span>份报告</span></div>
        <div class="stat"><strong>{markets}</strong><span>个市场</span></div>
        <div class="stat"><strong>{latest_label}</strong><span>最新研究日期</span></div>
      </div>
    </div>
  </header>
  <main>
    <div class="toolbar">
      <input class="search" id="search" type="search" placeholder="搜索公司、代码或日期" aria-label="搜索研究报告">
      <div class="filters" role="group" aria-label="按市场筛选">
        <button class="filter" type="button" data-market="全部" aria-pressed="true">全部</button>
        <button class="filter" type="button" data-market="A股" aria-pressed="false">A股</button>
        <button class="filter" type="button" data-market="港股" aria-pressed="false">港股</button>
        <button class="filter" type="button" data-market="美股" aria-pressed="false">美股</button>
      </div>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>公司</th><th>市场</th><th>研究日期</th><th>版本</th><th>文档</th></tr></thead>
        <tbody id="reports">
{rows}
        </tbody>
      </table>
      <p class="empty" id="empty">没有匹配的研究报告。</p>
    </div>
  </main>
  <footer>研究资料仅供学习与分析，不构成投资建议。</footer>
  <script>
    const search = document.querySelector("#search");
    const filters = [...document.querySelectorAll(".filter")];
    const rows = [...document.querySelectorAll("#reports tr")];
    const empty = document.querySelector("#empty");
    let activeMarket = "全部";

    function applyFilters() {{
      const query = search.value.trim().toLocaleLowerCase("zh-CN");
      let visible = 0;
      rows.forEach((row) => {{
        const marketMatches = activeMarket === "全部" || row.dataset.market === activeMarket;
        const searchMatches = !query || row.dataset.search.includes(query);
        row.hidden = !(marketMatches && searchMatches);
        if (!row.hidden) visible += 1;
      }});
      empty.style.display = visible ? "none" : "block";
    }}

    search.addEventListener("input", applyFilters);
    filters.forEach((button) => {{
      button.addEventListener("click", () => {{
        activeMarket = button.dataset.market;
        filters.forEach((candidate) => candidate.setAttribute("aria-pressed", candidate === button));
        applyFilters();
      }});
    }});
  </script>
</body>
</html>
"""


def _write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, prefix=f".{path.name}.", delete=False
    ) as handle:
        handle.write(content)
        temporary = Path(handle.name)
    temporary.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profiles-dir", type=Path, default=DEFAULT_PROFILES_DIR, help="Profile directory"
    )
    parser.add_argument(
        "--check", action="store_true", help="Fail when the checked-in index is stale"
    )
    args = parser.parse_args()

    profiles_dir = args.profiles_dir.resolve()
    output = profiles_dir / "index.html"
    content = render_index(discover_profiles(profiles_dir))
    if args.check:
        if not output.exists() or output.read_text(encoding="utf-8") != content:
            print(f"stale profile index: {output}", file=sys.stderr)
            return 1
        print(output)
        return 0

    _write_atomic(output, content)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
