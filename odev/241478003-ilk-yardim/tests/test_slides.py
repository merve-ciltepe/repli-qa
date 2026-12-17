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


def test_all_clip_cards_exist():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    cards_dir = ROOT / "slides" / "cards"
    for item in catalog:
        card_path = cards_dir / f"{item['clip_id']}.png"
        assert card_path.is_file() and card_path.stat().st_size > 0


def test_clip_slide_card_layout_and_max_three_bullets():
    from tools.build_slides import build_slides

    md = build_slides()
    clip_sections = [s for s in md.split("\n---\n") if "<!-- clip_id:" in s]
    assert len(clip_sections) >= 21
    for sec in clip_sections:
        assert "Ciddi durumda 112'yi ara" in sec
        bullets = [ln for ln in sec.splitlines() if ln.strip().startswith("- ")]
        assert 1 <= len(bullets) <= 3
        assert "text-gray-" in sec or "text-xs" in sec


def test_bullets_capitalized_and_concise():
    from tools.build_slides import build_slides

    md = build_slides()
    clip_sections = [s for s in md.split("\n---\n") if "<!-- clip_id:" in s]
    for sec in clip_sections:
        bullets = [ln.strip()[2:].strip() for ln in sec.splitlines() if ln.strip().startswith("- ")]
        assert 1 <= len(bullets) <= 3
        for b in bullets:
            first_alpha = next((ch for ch in b if ch.isalpha()), "")
            assert first_alpha and first_alpha.isupper(), f"Küçük harfle başlayan madde: {b}"
            assert len(b) <= 130, f"Çok uzun madde ({len(b)} krk): {b}"


@pytest.mark.xfail(strict=True, reason="TDD red: güncel ilk yardım kılavuzu transkriptleri ve BAYILMA_01 henüz işlenmedi")
def test_clinical_guidelines_and_bayilma_id():
    cat = {c["clip_id"]: c for c in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))}
    assert "BAYILMA_01" in cat
    assert "-QyeQ0DKdek" not in cat
    assert "100-120" in cat["CPR_YETISKIN_01"]["transcript"]
    assert "kuduz" in cat["KOPEK_ISIRMASI_01"]["transcript"].lower()
    assert "tetanoz" in cat["KOPEK_ISIRMASI_01"]["transcript"].lower()
    assert "114" in cat["ZEHIRLENME_01"]["transcript"]
    assert cat["BURUN_KANAMASI_01"]["transcript"].startswith("Baş öne eğilir,")
    assert "kuvvetlice" in cat["BEBEK_TIKANMA_01"]["transcript"]
    assert "hafifçe" not in cat["BEBEK_TIKANMA_01"]["transcript"]
