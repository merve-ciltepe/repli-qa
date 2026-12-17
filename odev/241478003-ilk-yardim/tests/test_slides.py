import json
import re
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

CATALOG_PATH = ROOT / "catalog.json"
EVAL_REPORT_PATH = ROOT / "eval_report.md"


def test_slide_count_matches_catalog():
    from tools.build_slides import build_slides

    md = build_slides()
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    clip_markers = re.findall(r"<!--\s*clip_id:\s*([A-Za-z0-9_-]+)\s*-->", md)
    assert len(clip_markers) == len(catalog)


def test_slide_urls_and_titles_exist_in_catalog():
    from tools.build_slides import build_slides

    md = build_slides()
    catalog = {c["clip_id"]: c for c in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))}
    sections = re.split(r"(?=<!--\s*clip_id:\s*[A-Za-z0-9_-]+\s*-->)", md)
    clip_sections = [s for s in sections if s.lstrip().startswith("<!-- clip_id:")]
    assert len(clip_sections) == len(catalog)
    for sec in clip_sections:
        m = re.search(r"<!--\s*clip_id:\s*([A-Za-z0-9_-]+)\s*-->", sec)
        assert m is not None
        cid = m.group(1)
        assert cid in catalog
        assert catalog[cid]["title"] in sec
        assert catalog[cid]["source_url"] in sec


def test_build_slides_deterministic():
    from tools.build_slides import build_slides

    first = build_slides()
    second = build_slides()
    assert first == second


def test_eval_numbers_match_report():
    from tools.build_slides import build_slides, parse_eval_report

    md = build_slides()
    metrics = parse_eval_report(EVAL_REPORT_PATH)
    assert metrics["top1"] in md
    assert metrics["p95"] in md
    assert metrics["cost"] in md
    assert metrics["kw_top1"] in md


@pytest.mark.xfail(strict=True, reason="TDD red: slides/cards/<clip_id>.png henüz üretilmedi")
def test_all_clip_cards_exist():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    cards_dir = ROOT / "slides" / "cards"
    for item in catalog:
        card_path = cards_dir / f"{item['clip_id']}.png"
        assert card_path.is_file() and card_path.stat().st_size > 0
