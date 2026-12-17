#!/usr/bin/env python3
"""Programatik Slidev sunumu üreticisi (LLM kullanmaz; yalnızca catalog.json + eval_report.md)."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"
EVAL_REPORT_PATH = ROOT / "eval_report.md"
SLIDES_PATH = ROOT / "slides" / "slides.md"


def parse_eval_report(path: Path = EVAL_REPORT_PATH) -> dict[str, str]:
    """eval_report.md içindeki nicel metrikleri deterministik olarak okur."""
    txt = path.read_text(encoding="utf-8")

    def _grab(pattern: str, default: str = "—") -> str:
        m = re.search(pattern, txt)
        return m.group(1).strip() if m else default

    top1 = _grab(r"\*\*Top-1 Doğruluk:\*\*\s*([^\n]+)")
    p95 = _grab(r"\*\*p95 Gecikme:\*\*\s*([^\n]+)")
    avg_ms = _grab(r"\*\*Ortalama Gecikme:\*\*\s*([^\n·]+)")
    cost = _grab(r"\*\*Sorgu Başına Ortalama Maliyet:\*\*\s*([^\s(]+)")
    cost = cost.replace("\\$", "$")

    kw_row = re.search(
        r"\|\s*Yalnızca Anahtar Kelime\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|",
        txt,
    )
    hybrid_row = re.search(
        r"\|\s*Kural \+ LLM[^|]*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|",
        txt,
    )

    return {
        "top1": top1,
        "p95": p95,
        "avg_ms": avg_ms,
        "cost": cost,
        "kw_top1": kw_row.group(1).strip() if kw_row else "—",
        "kw_avg": kw_row.group(2).strip() if kw_row else "—",
        "kw_p95": kw_row.group(3).strip() if kw_row else "—",
        "kw_cost": (kw_row.group(4).strip().replace("\\$", "$")) if kw_row else "—",
        "hyb_top1": hybrid_row.group(1).strip() if hybrid_row else top1,
        "hyb_avg": hybrid_row.group(2).strip() if hybrid_row else avg_ms,
        "hyb_p95": hybrid_row.group(3).strip() if hybrid_row else p95,
        "hyb_cost": (hybrid_row.group(4).strip().replace("\\$", "$")) if hybrid_row else cost,
    }


def build_slides(
    catalog_path: Path = CATALOG_PATH,
    eval_report_path: Path = EVAL_REPORT_PATH,
    out_path: Path = SLIDES_PATH,
) -> str:
    catalog: list[dict] = json.loads(catalog_path.read_text(encoding="utf-8"))
    ev = parse_eval_report(eval_report_path)

    slides: list[str] = []

    # 1. Kapak
    slides.append(
        "\n".join(
            [
                "---",
                "theme: default",
                "title: İlk Yardım Video Klip Rehberi · repli-qa v2",
                "class: text-center",
                "---",
                "",
                "# İlk Yardım Video Klip Rehberi",
                "",
                "**İlke:** *Üretme, Seç!* (`repli-qa v2` · JEV System One)",
                "",
                f"Katalog: **{len(catalog)}** doğrulanmış YouTube eğitim klibi (10–60 sn)",
                "",
                "Canlı Demo: [https://ilk-yardim.vercel.app](https://ilk-yardim.vercel.app)",
            ]
        )
    )

    # 2. JEV System One Mimarisi (Mermaid)
    slides.append(
        "\n".join(
            [
                "# JEV System One Karar Akışı",
                "",
                "```mermaid",
                "flowchart LR",
                "    Q[Kullanıcı Sorusu] --> G{Ön Katman}",
                "    G -->|Boş / >500 krk / Injection / Alan Dışı| FB[FALLBACK_112]",
                "    G -->|Tek Anlamlı Anahtar Kelime| KW[keyword: Doğrudan Klip]",
                "    G -->|Belirsiz / Çoklu Aday| LLM[Gemini Flash ENUM Seçici]",
                "    LLM -->|Geçerli clip_id| OUT[Seçilen YouTube Klibi]",
                "    LLM -->|Hata / Zaman Aşımı / Katalog Dışı| FB",
                "    KW --> OUT",
                "    FB --> OUT",
                "```",
            ]
        )
    )

    # 3. Katalogdaki her klip için bir slayt (birebir catalog.json sırasıyla)
    for item in catalog:
        cid = item["clip_id"]
        dur = int(item["end_s"]) - int(item["start_s"])
        tags = ", ".join(f"`{t}`" for t in item.get("tags", []))
        verified_badge = "elle doğrulandı (`verified: true`)" if item.get("verified") else "doğrulanmadı"
        channel_line = f"- **Kanal:** {item['channel']}" if item.get("channel") else f"- **Video ID:** `{item['video_id']}`"

        slides.append(
            "\n".join(
                [
                    f"<!-- clip_id: {cid} -->",
                    f"## {item['title']}",
                    "",
                    f"- **clip_id:** `{cid}` · **Durum:** {verified_badge}",
                    channel_line,
                    f"- **Aralık:** `{item['start_s']}s – {item['end_s']}s` ({dur} sn)",
                    f"- **Etiketler:** {tags}",
                    f"- **Kaynak:** [{item['source_url']}]({item['source_url']})",
                    "",
                    f"> {item['transcript']}",
                ]
            )
        )

    # 4. Değerlendirme Sonuçları Slaytı
    slides.append(
        "\n".join(
            [
                "# Değerlendirme Sonuçları (`eval_report.md`)",
                "",
                f"- **Top-1 Doğruluk:** {ev['top1']}",
                f"- **Ortalama Gecikme:** {ev['avg_ms']} · **p95 Gecikme:** {ev['p95']}",
                f"- **Sorgu Başına Maliyet:** {ev['cost']}",
                "",
                "## Yalnızca Anahtar Kelime vs. Kural + LLM",
                "",
                "| Yöntem | Top-1 Doğruluk | Ortalama Gecikme | p95 Gecikme | Sorgu Başına Maliyet |",
                "|---|---:|---:|---:|---:|",
                f"| Yalnızca Anahtar Kelime | {ev['kw_top1']} | {ev['kw_avg']} | {ev['kw_p95']} | {ev['kw_cost']} |",
                f"| Kural + LLM | {ev['hyb_top1']} | {ev['hyb_avg']} | {ev['hyb_p95']} | {ev['hyb_cost']} |",
            ]
        )
    )

    content = "\n\n---\n\n".join(slides) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
    return content


def map_cards(
    catalog_path: Path = CATALOG_PATH,
    raw_dir: Path = ROOT / "slides" / "cards_raw",
    cards_dir: Path = ROOT / "slides" / "cards",
) -> int:
    import shutil

    catalog: list[dict] = json.loads(catalog_path.read_text(encoding="utf-8"))
    cards_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for idx, item in enumerate(catalog, start=3):
        src = raw_dir / f"{idx}.png"
        if src.is_file():
            shutil.copy2(src, cards_dir / f"{item['clip_id']}.png")
            count += 1
    if raw_dir.exists():
        shutil.rmtree(raw_dir)
    return count


if __name__ == "__main__":
    import sys

    if "--map-cards" in sys.argv:
        n = map_cards()
        print(f"Mapped {n} cards to {ROOT / 'slides' / 'cards'}")
    else:
        build_slides()
        print(f"Generated {SLIDES_PATH}")
