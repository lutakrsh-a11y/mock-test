# -*- coding: utf-8 -*-
"""
Fast Chunked Parallel 50-Mock Generator & PDF Factory for SSC CGL 2026 Tier 2.
Uses local FreeLLMAPI gateway (http://127.0.0.1:31415/v1/chat/completions).
"""
import argparse
import base64
import concurrent.futures
import html
import json
import os
import random
import re
import time
import urllib.request

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API_URL = "http://127.0.0.1:31415/v1/chat/completions"
API_KEY = "freellmapi-81154c45e8dc55e1d3aa28a0eac48b3870be8bbd27316315"
MODELS = ["gemini-3.8-flash", "gemini-flash", "gpt-oss-120b", "qwen3.8-27b", "auto"]

# Split each mock into small 12-23Q chunks so LLM calls are fast (~15s) and never truncate!
CHUNK_SPECS = [
    ("maths", "Mathematical Abilities", 30, 15, True,
     "15 SSC CGL Tier 2 Maths Qs: Number System (3), Percentage/Profit-Loss/SI-CI (4), Ratio/Mixture/Time-Work/TSD/Average (5), Algebra (3). Verify every calculation!"),
    ("maths", "Mathematical Abilities", 30, 15, True,
     "15 SSC CGL Tier 2 Maths Qs: Geometry (4), Mensuration (3), Trigonometry + Heights & Distances (3), Statistics [Mean, Median, Mode, SD/Variance] (3), Probability (1), Data Interpretation with HTML <table> (1). Verify every calculation!"),
    ("reasoning", "Reasoning & General Intelligence", 30, 15, True,
     "15 SSC CGL Tier 2 Reasoning Qs: Sitting Arrangement [circular/linear/square, 100% consistent clues] (4), Critical Thinking [Assumption/Course of Action/Argument/Cause-Effect] (4), Equality/Inequality (3), Analytical Reasoning [Coded Blood Relation, Direction, Ranking, Box Puzzle] (4)."),
    ("reasoning", "Reasoning & General Intelligence", 30, 15, True,
     "15 SSC CGL Tier 2 Reasoning Qs: Syllogism (2), Coding-Decoding (2), Number & Alphabet Series (2), Analogy & Classification (2), Venn Diagram & Word Building (2), Dice/Paper-Folding/Figural Counting (3), Emotional & Social Intelligence (2)."),
    ("english", "English Language & Comprehension", 40, 22, False,
     "22 SSC CGL Tier 2 English Qs (ALL in English): Spot the Error (5), Sentence Improvement (4), Fill in the Blanks (4), Synonyms (3), Antonyms (3), One-Word Substitution (3)."),
    ("english", "English Language & Comprehension", 40, 23, False,
     "23 SSC CGL Tier 2 English Qs (ALL in English): Idioms & Phrases (3), Spelling Correction (2), Active/Passive Voice (4), Direct/Indirect Narration (4), Para Jumbles PQRS (3), Cloze Test passage with 3 blanks (3 Qs, include passage in each), Reading Comprehension passage with 4 Qs (include passage in each)."),
    ("ga", "General Awareness", 20, 13, True,
     "13 SSC CGL Tier 2 GA Qs: History [Ancient/Medieval/Modern] (4), Polity & Constitution (4), Geography [India & World] (5). 100% factually accurate."),
    ("ga", "General Awareness", 20, 12, True,
     "12 SSC CGL Tier 2 GA Qs: Economy & RBI (3), Physics (2), Chemistry (2), Biology (2), Static GK & Current Affairs 2025-2026 (3). 100% factually accurate."),
    ("computer", "Computer Knowledge", 15, 20, True,
     "20 SSC CGL Tier 2 Computer Knowledge Qs: CPU/Registers, RAM/ROM/Cache, OS/BIOS/POST, OSI/TCP-IP/Ports/Topologies, DNS/SMTP/HTTPS, Cyber Security/Phishing/Malware, MS Word/Excel/PowerPoint shortcuts & formulas, Binary/Hex, I/O devices."),
]


def call_llm(prompt, model, timeout=75):
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Output ONLY a valid JSON array of question objects. No markdown, no extra text."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.45,
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


def extract_json_array(raw):
    text = raw.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    s, e = text.find("["), text.rfind("]")
    if s == -1 or e == -1 or e <= s:
        raise ValueError("No JSON array found")
    return json.loads(text[s : e + 1])


def validate_chunk(arr, count, sec_id, bilingual, mock_num, chunk_idx):
    if not isinstance(arr, list) or len(arr) < count:
        raise ValueError(f"{sec_id}: got {len(arr) if isinstance(arr, list) else 0}/{count}")
    arr = arr[:count]
    rng = random.Random(2026000 + mock_num * 31 + chunk_idx)
    out = []
    for i, q in enumerate(arr, 1):
        qt = str(q.get("question", "")).strip()
        opts = q.get("options")
        ans = q.get("answer")
        exp = str(q.get("explanation", "")).strip()
        if not qt or not isinstance(opts, list) or len(opts) != 4:
            raise ValueError(f"{sec_id} Q{i}: invalid question/options")
        opts = [str(o).strip() for o in opts]
        if any(not o for o in opts) or len(set(opts)) != 4:
            raise ValueError(f"{sec_id} Q{i}: duplicate/empty options")
        if not isinstance(ans, int) or ans not in (0, 1, 2, 3):
            raise ValueError(f"{sec_id} Q{i}: invalid answer {ans}")

        perm = [0, 1, 2, 3]
        rng.shuffle(perm)
        item = {
            "id": f"m{mock_num}_{sec_id[0]}{chunk_idx}_{i}",
            "topic": str(q.get("topic") or sec_id).strip(),
            "difficulty": q.get("difficulty") if q.get("difficulty") in ("Easy", "Moderate", "Difficult") else "Moderate",
            "question": qt,
            "options": [opts[p] for p in perm],
            "answer": perm.index(ans),
            "explanation": exp or f"सही उत्तर विकल्प {['A','B','C','D'][perm.index(ans)]} है।",
        }
        if bilingual:
            q_en = str(q.get("question_en") or "").strip()
            opts_en = q.get("options_en")
            exp_en = str(q.get("explanation_en") or "").strip()
            if q_en and isinstance(opts_en, list) and len(opts_en) == 4:
                opts_en = [str(o).strip() for o in opts_en]
                item["question_en"] = q_en
                item["options_en"] = [opts_en[p] for p in perm]
                item["explanation_en"] = exp_en or f"Correct option is {['A','B','C','D'][item['answer']]}."
        out.append(item)
    return out


def generate_chunk(mock_num, chunk_idx, spec):
    sec_id, _, _, count, bilingual, rules = spec
    schema = (
        '{"topic":"...","difficulty":"Moderate|Difficult","question":"Hindi text","question_en":"English text",'
        '"options":["Hi A","Hi B","Hi C","Hi D"],"options_en":["En A","En B","En C","En D"],'
        '"answer":0,"explanation":"Hindi solution","explanation_en":"English solution"}'
        if bilingual else
        '{"topic":"...","difficulty":"Moderate|Difficult","question":"English text",'
        '"options":["Opt A","Opt B","Opt C","Opt D"],"answer":0,"explanation":"English solution"}'
    )
    prompt = (
        f"SSC CGL 2026 Tier 2 Mock #{mock_num} (Chunk {chunk_idx+1}).\n{rules}\n"
        f"Make questions unique for Mock #{mock_num}. High-level Mains PYQ style, ZERO errors.\n"
        f"Return ONLY a JSON array of {count} objects matching:\n{schema}"
    )
    last_err = None
    for attempt in range(6):
        model = MODELS[(attempt + chunk_idx) % len(MODELS)]
        try:
            raw = call_llm(prompt, model=model, timeout=90)
            arr = extract_json_array(raw)
            res = validate_chunk(arr, count, sec_id, bilingual, mock_num, chunk_idx)
            print(f"  [Mock {mock_num:02d}] chunk {chunk_idx+1}/9 ({sec_id} {count}Q) OK via {model}", flush=True)
            return res
        except Exception as e:
            last_err = e
            wait = min(4 * (2 ** attempt), 25) if "429" in str(e) else 2.0
            time.sleep(wait)
    raise RuntimeError(f"Mock {mock_num:02d} chunk {chunk_idx+1} failed: {last_err}")


def render_pdf(mock, out_pdf_path):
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
            q_body = q["question"].replace("\n", "<br/>") if "<table" in q["question"] else html.escape(q["question"]).replace("\n", "<br/>")
            q_parts.append("<div class='q-block'>")
            q_parts.append(f"<div class='q-text'>Q{q_num}. [{html.escape(q['topic'])}] {q_body}</div>")
            for idx, opt in enumerate(q["options"]):
                q_parts.append(f"<div class='opt'><b>({keys[idx]})</b> {html.escape(opt)}</div>")
            q_parts.append("</div>")
            sol_parts.append(
                f"<div class='sol-item'><b>Q{q_num}. [{keys[q['answer']]}]</b> {html.escape(q['options'][q['answer']])} — "
                f"{html.escape(q['explanation'])}</div>"
            )
            q_num += 1

    body_html = "<html><body>" + "\n".join(q_parts) + "\n<div style='page-break-before: always;'></div>\n" + "\n".join(sol_parts) + "</body></html>"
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

    b64 = base64.b64encode(json.dumps(mock, ensure_ascii=False).encode("utf-8")).decode("ascii")
    doc = pymupdf.open(tmp_pdf)
    meta = doc.metadata or {}
    meta["keywords"] = f"AVADESH_MOCK_B64_START:{b64}:AVADESH_MOCK_B64_END"
    doc.set_metadata(meta)
    doc.save(out_pdf_path, garbage=4, deflate=True)
    doc.close()
    try:
        os.remove(tmp_pdf)
    except OSError:
        pass


def build_single_mock(mock_num, force=False):
    pad = f"{mock_num:02d}"
    json_path = os.path.join(ROOT, "mocks", f"mock_{pad}.json")
    js_path = os.path.join(ROOT, "mocks", f"mock_{pad}.js")
    pdf_path = os.path.join(ROOT, "pdfs", f"SSC_CGL_2026_Tier2_Mock_{pad}.pdf")

    if not force and os.path.exists(json_path) and os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 50000:
        return f"Mock {pad}: SKIPPED (already exists)"

    t0 = time.time()
    chunk_results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(generate_chunk, mock_num, idx, spec): idx for idx, spec in enumerate(CHUNK_SPECS)}
        for fut in concurrent.futures.as_completed(futs):
            idx = futs[fut]
            chunk_results[idx] = fut.result()

    sec_order = [
        ("maths", "Mathematical Abilities", 30, [0, 1]),
        ("reasoning", "Reasoning & General Intelligence", 30, [2, 3]),
        ("english", "English Language & Comprehension", 40, [4, 5]),
        ("ga", "General Awareness", 20, [6, 7]),
        ("computer", "Computer Knowledge", 15, [8]),
    ]
    sections = []
    for sid, sname, tmin, idxs in sec_order:
        qs = []
        for idx in idxs:
            qs.extend(chunk_results[idx])
        sections.append({"id": sid, "name": sname, "timeMin": tmin, "questions": qs})

    mock = {
        "id": f"ssc_cgl_2026_t2_mock_{pad}",
        "title": f"SSC CGL 2026 Tier 2 — Full Mock Test {pad}",
        "description": "150 Questions • 450 Marks • 135 Min | Genuine Tier 2 PYQ-Oriented Paper (Hindi + English)",
        "sections": sections,
    }

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(mock, f, ensure_ascii=False, indent=2)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.AVADESH_MOCKS = window.AVADESH_MOCKS || [];\nwindow.AVADESH_MOCKS.push(")
        json.dump(mock, f, ensure_ascii=False)
        f.write(");\n")

    render_pdf(mock, pdf_path)
    dt = round(time.time() - t0, 1)
    return f"Mock {pad}: DONE (150 Qs + PDF {os.path.getsize(pdf_path)//1024} KB) in {dt}s"


def rebuild_bundle():
    mocks_dir = os.path.join(ROOT, "mocks")
    all_mocks = []
    for i in range(1, 51):
        p = os.path.join(mocks_dir, f"mock_{i:02d}.json")
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                all_mocks.append(json.load(f))
    bundle_path = os.path.join(mocks_dir, "mocks_bundle.js")
    with open(bundle_path, "w", encoding="utf-8") as f:
        f.write("window.AVADESH_MOCKS = ")
        json.dump(all_mocks, f, ensure_ascii=False)
        f.write(";\n")
    print(f"BUNDLE UPDATED: {len(all_mocks)} mocks -> {bundle_path} ({os.path.getsize(bundle_path)//1024} KB)", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=2)
    parser.add_argument("--end", type=int, default=50)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    os.makedirs(os.path.join(ROOT, "mocks"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "pdfs"), exist_ok=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(build_single_mock, n, args.force): n for n in range(args.start, args.end + 1)}
        for fut in concurrent.futures.as_completed(futs):
            n = futs[fut]
            try:
                print(fut.result(), flush=True)
            except Exception as e:
                print(f"Mock {n:02d}: ERROR -> {e}", flush=True)

    rebuild_bundle()


if __name__ == "__main__":
    main()
