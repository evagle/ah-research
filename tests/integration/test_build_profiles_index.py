from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "build_profiles_index.py"


def _write_profile(directory: Path, name: str, title: str, *, markdown: bool = True) -> None:
    (directory / name).write_text(
        f"<!doctype html><html><head><title>{title}</title></head><body></body></html>",
        encoding="utf-8",
    )
    if markdown:
        (directory / name).with_suffix(".md").write_text("# source\n", encoding="utf-8")


def test_build_profiles_index_lists_only_latest_version_per_company(tmp_path: Path) -> None:
    _write_profile(
        tmp_path,
        "00700.HK-2026-08-02.html",
        "腾讯控股（00700.HK）价值投资研究",
    )
    _write_profile(
        tmp_path,
        "00700.HK-2026-11-22.html",
        "腾讯控股（00700.HK）价值投资研究",
    )
    _write_profile(
        tmp_path,
        "ABNB.US-2026-11-28.html",
        "Airbnb（ABNB.US）价值投资研究",
        markdown=False,
    )

    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--profiles-dir", str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    index = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert "腾讯控股" in index
    assert "Airbnb" in index
    assert "00700.HK-2026-11-22.html" in index
    assert "00700.HK-2026-08-02.html" not in index
    assert "ABNB.US-2026-11-28.html" in index
    assert index.count('class="status">最新</span>') == 2
    assert index.count("<tr data-market=") == 2
    assert 'data-market="港股"' in index
    assert 'data-market="美股"' in index
    assert "未附源文件" in index

    check = subprocess.run(
        [sys.executable, str(SCRIPT), "--profiles-dir", str(tmp_path), "--check"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert check.returncode == 0, check.stderr


def test_build_profiles_index_check_rejects_stale_output(tmp_path: Path) -> None:
    _write_profile(tmp_path, "600519.SH-2026-11-05.html", "贵州茅台（600519.SH）价值投资研究")
    (tmp_path / "index.html").write_text("stale", encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--profiles-dir", str(tmp_path), "--check"],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert "stale profile index" in result.stderr
