# -*- coding: utf-8 -*-
"""Assemble, verify, shuffle options, and export Mock 01 to JS, JSON, and PDF."""
import base64
import html
import json
import os
import random
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mock01_sec1_2 import MATHS_QUESTIONS, REASONING_QUESTIONS
from mock01_sec3 import ENGLISH_QUESTIONS
from mock01_sec4_5 import GA_QUESTIONS, COMPUTER_QUESTIONS


def shuffle_question_options(q, rng):
    """Shuffle 4 options deterministically while tracking the correct answer."""
    q = dict(q)
    opts = list(q["options"])
    correct_text = opts[q["answer"]]
    rng.shuffle(opts)
    q["options"] = opts
    q["answer"] = opts.index(correct_text)
    return q


def validate_section(name, qs, expected_count):
    assert len(qs) == expected_count, f"{name}: expected {expected_count}, got {len(qs)}"
    for i, q in enumerate(qs, 1):
        assert len(q["options"]) == 4, f"{name} Q{i}: must have 4 options"
        assert len(set(q["options"])) == 4, f"{name} Q{i}: duplicate options found"
        assert q["answer"] in (0, 1, 2, 3), f"{name} Q{i}: invalid answer index"
        assert q.get("topic"), f"{name} Q{i}: missing topic"
        assert q.get("explanation"), f"{name} Q{i}: missing explanation"


def build_mock():
    rng = random.Random(202601)
    sections_raw = [
        ("maths", "Mathematical Abilities", 30, 30, MATHS_QUESTIONS),
        ("reasoning", "Reasoning & General Intelligence", 30, 30, REASONING_QUESTIONS),
        ("english", "English Language & Comprehension", 40, 45, ENGLISH_QUESTIONS),
        ("ga", "General Awareness", 20, 25, GA_QUESTIONS),
        ("computer", "Computer Knowledge", 15, 20, COMPUTER_QUESTIONS),
    ]

    sections = []
    for sid, sname, time_min, exp_cnt, qs in sections_raw:
        validate_section(sname, qs, exp_cnt)
        shuffled = [shuffle_question_options(q, rng) for q in qs]
        sections.append({
            "id": sid,
            "name": sname,
            "timeMin": time_min,
            "questions": shuffled
        })

    mock = {
        "id": "ssc_cgl_2026_t2_mock_01",
        "title": "SSC CGL 2026 Tier 2 — Full Mock Test 01",
        "description": "150 Questions • 450 Marks • 135 Min | Genuine Tier 2 PYQ-Oriented Paper (Hindi + English)",
        "sections": sections
    }
    return mock


def render_pdf(mock, out_pdf_path):
    """Render clean Hindi+English PDF via PyMuPDF Story and embed importable payload."""
    import pymupdf

    keys = ["A", "B", "C", "D"]
    css = """
    @font-face { font-family: 'Nirmala'; src: url('Nirmala.ttf'); font-weight: normal; }
    @font-face { font-family: 'Nirmala'; src: url('NirmalaB.ttf'); font-weight: bold; }
    body { font-family: 'Nirmala', sans-serif; font-size: 10pt; line-height: 1.4; color: #111827; }
    .cover { border: 1.5px solid #1e40af; padding: 12px; margin-bottom: 14px; background-color: #eff6ff; }
    h1 { margin: 0 0 4px 0; color: #1e3a8a; font-size: 15pt; }
    .sec-title { background-color: #1e40af; color: #ffffff; padding: 5px 10px; font-size: 11.5pt; font-weight: bold; margin: 14px 0 8px 0; }
    .q-block { margin-bottom: 9px; padding-bottom: 6px; border-bottom: 0.5px solid #cbd5e1; }
    .q-text { font-weight: bold; margin-bottom: 3px; }
    table { border-collapse: collapse; margin: 4px 0; font-size: 9pt; }
    th, td { border: 1px solid #64748b; padding: 2px 6px; text-align: center; }
    .opt { margin-left: 10px; font-size: 9.5pt; }
    .sol-item { margin-bottom: 6px; font-size: 9pt; border-bottom: 0.5px solid #e2e8f0; padding-bottom: 4px; }
    """

    q_parts = [
        f"<div class='cover'><h1>{html.escape(mock['title'])}</h1>",
        "<p><b>Pattern:</b> Paper-I (150 Questions | 450 Marks | 135 Minutes | +3 / -1 Marking)</p>",
        "<p><b>Note:</b> उत्तर कुंजी (Answer Key) और विस्तृत हल (Detailed Solutions) पेपर के अंत में दिए गए हैं।</p></div>"
    ]

    q_num = 1
    sol_parts = ["<div class='sec-title'>Answer Key &amp; Detailed Solutions</div>"]
    for sec in mock["sections"]:
        q_parts.append(f"<div class='sec-title'>{html.escape(sec['name'])} ({len(sec['questions'])} Q • {sec['timeMin']} Min)</div>")
        for q in sec["questions"]:
            if "<table" in q["question"]:
                q_body = q["question"].replace("\n", "<br/>")
            else:
                q_body = html.escape(q["question"]).replace("\n", "<br/>")
            q_parts.append("<div class='q-block'>")
            q_parts.append(f"<div class='q-text'>Q{q_num}. [{html.escape(q['topic'])}] {q_body}</div>")
            for idx, opt in enumerate(q["options"]):
                q_parts.append(f"<div class='opt'><b>({keys[idx]})</b> {html.escape(opt)}</div>")
            q_parts.append("</div>")

            ans_key = keys[q["answer"]]
            sol_parts.append(
                f"<div class='sol-item'><b>Q{q_num}. [{ans_key}]</b> {html.escape(q['options'][q['answer']])} — "
                f"{html.escape(q['explanation'])}</div>"
            )
            q_num += 1

    body_html = "<html><body>" + "\n".join(q_parts) + "\n<div style='page-break-before: always;'></div>\n" + "\n".join(sol_parts) + "</body></html>"

    if os.path.exists(out_pdf_path):
        os.remove(out_pdf_path)
    tmp_pdf = out_pdf_path + ".raw.pdf"

    archive = pymupdf.Archive(r"C:\Windows\Fonts")
    story = pymupdf.Story(html=body_html, user_css=css, archive=archive)
    writer = pymupdf.DocumentWriter(tmp_pdf)
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (36, 36, -36, -36)
    more = True
    while more:
        dev = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(dev, None)
        writer.end_page()
    writer.close()

    # Embed importable JSON inside PDF metadata so Avadesh App can import this PDF directly
    b64 = base64.b64encode(json.dumps(mock, ensure_ascii=False).encode("utf-8")).decode("ascii")
    doc = pymupdf.open(tmp_pdf)
    meta = doc.metadata or {}
    meta["keywords"] = f"AVADESH_MOCK_B64_START:{b64}:AVADESH_MOCK_B64_END"
    doc.set_metadata(meta)
    doc.save(out_pdf_path, garbage=4, deflate=False)
    doc.close()
    os.remove(tmp_pdf)


def main():
    mock = build_mock()
    os.makedirs(os.path.join(ROOT, "mocks"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "pdfs"), exist_ok=True)

    js_path = os.path.join(ROOT, "mocks", "mock_01.js")
    json_path = os.path.join(ROOT, "mocks", "mock_01.json")
    pdf_path = os.path.join(ROOT, "pdfs", "SSC_CGL_2026_Tier2_Mock_01.pdf")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(mock, f, ensure_ascii=False, indent=2)

    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.AVADESH_MOCKS = window.AVADESH_MOCKS || [];\n")
        f.write("window.AVADESH_MOCKS.push(")
        json.dump(mock, f, ensure_ascii=False)
        f.write(");\n")

    render_pdf(mock, pdf_path)

    # Print distribution summary
    total = sum(len(s["questions"]) for s in mock["sections"])
    ans_dist = [0, 0, 0, 0]
    for s in mock["sections"]:
        for q in s["questions"]:
            ans_dist[q["answer"]] += 1
    print(f"SUCCESS: Built {total} questions. Answer distribution A/B/C/D = {ans_dist}")
    print(f"JS:   {js_path}")
    print(f"JSON: {json_path}")
    print(f"PDF:  {pdf_path} ({os.path.getsize(pdf_path)} bytes)")


if __name__ == "__main__":
    main()
