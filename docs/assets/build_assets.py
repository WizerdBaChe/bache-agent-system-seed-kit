"""Regenerate every README image from the shipped seed files and the shipped pages (no hand-made picture).

Usage (from the repo root):  python -X utf8 docs/assets/build_assets.py [--only flow]

Outputs (docs/assets/, all @2x): hero.png (1440 px wide CSS canvas), panel-questions.png and panel-grow.png
(720 px wide), flow.zh-TW.png and flow.en.png (the SVG's own size).

Where each picture's content comes from (nothing is typed into the pages):
  hero.png            seed/SEED-MANIFEST.json (the folder tree), seed/questions.json (the default preference
                      lines), seed/owner-zone.template.md (the owner zone and the managed block)
  panel-questions.png seed/questions.json (zh-TW wording; the default option is the one marked)
  panel-grow.png      the stage table of seed/GROW.md (English kept small under the zh-TW label; the zh-TW
                      labels are in ZH_GROW below and the build STOPS when the English source changed)
  flow.<lang>.png     docs/assets/flow.build.mjs: the 8 steps of Part B in seed/SETUP-AND-UPGRADE.md and its
                      three exits; its model asserts and known-bad controls run first, then an in-browser
                      text-fit check (with a known-bad copy that must fail)

Needs (nothing else; nothing touches the network):
  Python 3.10+ with `playwright` and its chromium (pip install playwright; python -m playwright install chromium)
  Node.js on PATH (standard library only; tested with Node.js 24) for the flow diagram.
The pages use local fonts ("Noto Sans TC" / "Microsoft JhengHei", "Cascadia Mono" / "Consolas"); with other
fonts the type differs, the content does not.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parents[2]
ASSETS = REPO / "docs" / "assets"
SRC = ASSETS / "src"
SEED = REPO / "seed"
esc = html.escape

# zh-TW labels of seed/GROW.md's stage table: stage -> (English add, zh add, English enter-when, zh enter-when).
# The English strings must equal the parsed table cells, so a changed GROW.md stops the build instead of
# leaving a stale translation in the picture.
ZH_GROW = {
    0: ("The seed: core rules, the `ops/` files, the owner zone", "種子：核心規則、`ops/` 檔案、你的偏好區",
        "(you are here)", "（你在這裡）"),
    1: ("A lessons file: one dated entry per mistake, with its cause and the fix", "教訓檔：每個錯誤一則有日期的紀錄，寫原因與修正",
        "the same mistake a second time", "同一個錯誤出現第二次"),
    2: ("A project note per long-running project: status, decisions, the next step", "每個長期專案一份專案筆記：進度、決定、下一步",
        "a session that had to rediscover where the work stood", "有一次對話得重新摸索工作做到哪了"),
    3: ("Version control for the config home itself", "對設定資料夾本身做版本控制",
        "a rule change you wanted to undo and could not", "想還原一條規則的修改，卻還原不了"),
    4: ("Rules scoped to a kind of file (loaded only when such a file is touched)", "只針對某一類檔案的規則（碰到那類檔案才載入）",
        "a rule that matters for one file type and costs attention everywhere else", "某條規則只對一種檔案重要，卻在其他地方都占用注意力"),
    5: ("A pre-action guard (a hook) for one rule", "針對一條規則的動作前守衛（hook）",
        "a written rule broken twice, where the violation is visible in a tool call's input", "寫下的規則被違反兩次，而且違反看得出來在工具呼叫的輸入裡"),
    6: ("A packaged procedure (a skill)", "打包好的流程（skill）",
        "the same multi-step task done by hand three times", "同一個多步驟的工作手動做了三次"),
    7: ("A tool or script", "工具或腳本",
        "fixed-format output being typed out by the model again and again", "固定格式的輸出，一再由模型逐字打出來"),
}

FIT_JS = """() => {
  const box = (e) => e.getBoundingClientRect(), bad = [];
  for (const t of document.querySelectorAll('[data-name],[data-role]')) {
    const id = t.dataset.name || t.dataset.role, n = document.querySelector(`[data-node="${id}"]`);
    const a = box(t), b = box(n);
    if (a.left < b.left + 6 || a.right > b.right - 6 || a.top < b.top || a.bottom > b.bottom) bad.push(`text of ${id} outside its node`);
  }
  for (const g of document.querySelectorAll('[data-chip]')) {
    const r = box(g.querySelector('rect'));
    for (const t of g.querySelectorAll('text')) { const a = box(t);
      if (a.left < r.left + 4 || a.right > r.right - 4) bad.push(`chip ${g.dataset.chip} text overflows`); }
  }
  for (const g of document.querySelectorAll('[data-badge]')) {
    const c = box(g.querySelector('circle')), t = box(g.querySelector('text'));
    if (t.left < c.left || t.right > c.right || t.top < c.top || t.bottom > c.bottom) bad.push(`badge ${g.dataset.badge} text outside its circle`);
    const n = box(document.querySelector(`[data-name="${g.dataset.badge}"]`));
    if (c.right > n.left && c.bottom > n.top && c.left < n.right && c.top < n.bottom) bad.push(`badge ${g.dataset.badge} touches the node name`);
  }
  return bad;
}"""

OVERFLOW_JS = """() => { const b = document.body.getBoundingClientRect();
  const over = [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > b.right + 0.5
    || (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible')).map(e => e.tagName + '.' + e.className);
  return {h: Math.ceil(b.height), over}; }"""


def build_flow() -> None:
    """Render flow.<lang>.svg (from flow.build.mjs) to PNG @2x. The model controls must fire, the in-browser
    text-fit check must be quiet on the real SVG and must fire on a copy whose node S2 is shrunk to 40 px."""
    for lang in ("zh-TW", "en"):
        st = subprocess.run(["node", str(ASSETS / "flow.build.mjs"), "--selftest", "--lang", lang],
                            capture_output=True, text=True, encoding="utf-8")
        print(f"selftest {lang}:\n{st.stdout.strip()}")
        if st.returncode:
            sys.exit(f"flow.build.mjs --selftest --lang {lang} failed")
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(device_scale_factor=2)
        for lang in ("zh-TW", "en"):
            b = subprocess.run(["node", str(ASSETS / "flow.build.mjs"), "--lang", lang],
                               capture_output=True, text=True, encoding="utf-8")
            print(b.stdout.strip())
            if b.returncode:
                sys.exit(f"flow {lang}: model asserts failed")
            svg = (ASSETS / f"flow.{lang}.svg").read_text(encoding="utf-8")
            w, h = (int(float(x)) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
            page.set_viewport_size({"width": w, "height": h})
            page.set_content(f"<html><body style='margin:0'>{svg}</body></html>")
            bad = page.evaluate(FIT_JS)
            shrunk = re.sub(r'(<rect data-node="S2" x=")([\d.]+)(" y="[\d.]+" width=")([\d.]+)',
                            lambda m: f"{m[1]}{float(m[2]) + float(m[4]) / 2 - 20}{m[3]}40", svg, count=1)
            page.set_content(f"<html><body style='margin:0'>{shrunk}</body></html>")
            ctl = page.evaluate(FIT_JS)
            print(f"text-fit {lang}: real {len(bad)} problem(s); known-bad (S2 shrunk to 40 px) {len(ctl)} problem(s)"
                  f" -> {'ok' if not bad and ctl else 'FAIL'}")
            if bad or not ctl:
                sys.exit(f"flow {lang}: text-fit {bad or 'control silent'}")
            page.set_content(f"<html><body style='margin:0'>{svg}</body></html>")
            page.screenshot(path=str(ASSETS / f"flow.{lang}.png"), clip={"x": 0, "y": 0, "width": w, "height": h})
            print(f"wrote docs/assets/flow.{lang}.png ({w}x{h} css px, @2x)")
        browser.close()


# ---------------------------------------------------------------- slots filled from the shipped seed files

def load() -> tuple[dict, dict, str, str]:
    q = json.loads((SEED / "questions.json").read_text(encoding="utf-8"))
    m = json.loads((SEED / "SEED-MANIFEST.json").read_text(encoding="utf-8"))
    tpl = (SEED / "owner-zone.template.md").read_text(encoding="utf-8")
    grow = (SEED / "GROW.md").read_text(encoding="utf-8")
    return q, m, tpl, grow


def default_line(qq: dict) -> str:
    """The preference line the DEFAULT answer writes (what an owner who says 'not sure' gets)."""
    if "options" in qq:
        return qq["options"][qq["default"]]["line"]
    return qq["line"].replace("{value}", qq["default"])


def hero_slots(q: dict, m: dict, tpl: str) -> dict:
    files = sorted(set(m["files"]) | {"SEED-MANIFEST.json", "install-record.json"}, key=str.lower)
    top = [f for f in files if "/" not in f]
    subs = sorted({f.split("/")[0] for f in files if "/" in f}, key=str.lower)
    entries = sorted(top + [s + "/" for s in subs], key=str.lower)
    lines = ["設定資料夾/", "├─ CLAUDE.md  <span class=\"dim\">← 原有內容不動，末尾附加兩段</span>", "└─ bache-seed/"]
    for i, e in enumerate(entries):
        last = i == len(entries) - 1
        branch = "└─" if last else "├─"
        note = "  <span class=\"dim\">← 安裝時寫的紀錄</span>" if e == "install-record.json" else ""
        lines.append(f"   {branch} {esc(e)}{note}")
        if e.endswith("/"):
            kids = sorted((f.split("/", 1)[1] for f in files if f.startswith(e)), key=str.lower)
            for j, k in enumerate(kids):
                kb = "└─" if j == len(kids) - 1 else "├─"
                lines.append(f"   {'   ' if last else '│  '}{kb} {esc(k)}")
    zone_lines = re.findall(r"^- \{\{(\w+)\}\}$", tpl, re.M)
    byid = {x["id"]: x for x in q["questions"]}
    if zone_lines != ["reply_language", "explain_level", "autonomy", "work_focus", "git"]:
        sys.exit(f"owner-zone.template.md placeholders changed: {zone_lines}")
    heading = re.search(r"^## .*$", tpl, re.M)[0]
    comment = re.search(r"^<!-- bache-seed owner zone:.*-->$", tpl, re.M)[0].replace("{{install_date}}", "<install date>")
    zone = [f"<span class=\"c\">{esc(heading)}</span>", f"<span class=\"c\">{esc(comment)}</span>", ""]
    zone += [esc("- " + default_line(byid[i])) for i in zone_lines]
    begin = re.search(r"^<!-- bache-seed:begin.*-->$", tpl, re.M)[0]
    imp = re.search(r"^@bache-seed/core\.md$", tpl, re.M)[0]
    end = re.search(r"^<!-- bache-seed:end -->$", tpl, re.M)[0]
    block = [f"<span class=\"c\">{esc(begin)}</span>", f"<span class=\"imp\">{esc(imp)}</span>", f"<span class=\"c\">{esc(end)}</span>"]
    return {"TREE": "\n".join(lines), "ZONE": "\n".join(zone), "BLOCK": "\n".join(block)}


def question_slots(q: dict) -> dict:
    asked = [x for x in q["questions"] if x["mode"] == "ask"]
    probes = [x["id"] for x in q["questions"] if x["mode"] == "probe"]
    if len(asked) != q["max_asked"] or probes != ["reply_language", "git"]:
        sys.exit(f"questions.json shape changed: asked={len(asked)} probes={probes}")
    out = []
    for n, x in enumerate(asked, 1):
        opts = []
        for oid, o in x["options"].items():
            rec = oid == x["default"]
            if rec != ("建議" in o["label"]["zh-TW"]):
                sys.exit(f"{x['id']}.{oid}: the zh-TW label and the default flag disagree about 建議")
            opts.append(f'<div class="opt{" rec" if rec else ""}"><span class="dot"></span><span>{esc(o["label"]["zh-TW"])}</span></div>')
        out.append(f'<div class="q"><h2><span class="n">{n}</span>{esc(x["ask"]["zh-TW"])}</h2>{"".join(opts)}</div>')
    unsure = [u for u in q["unsure_answers"] if re.search(r"[一-鿿]", u)]
    foot = ("綠底實心圓點是建議答案。回" + "".join(f"「{u}」" for u in unsure)
            + "，或不回答，就採用建議答案。另外兩題（回覆語言、有沒有 git）不問，由 agent 自己看。")
    return {"QUESTIONS": "".join(out), "FOOT": esc(foot)}


def code(s: str) -> str:
    return re.sub(r"`([^`]+)`", lambda m: f"<code>{esc(m[1])}</code>", esc(s).replace("&#x27;", "'"))


def grow_slots(grow: str) -> dict:
    rows = re.findall(r"^\| (\d) \| (.+?) \| (.+?) \|$", grow, re.M)
    if [int(r[0]) for r in rows] != list(ZH_GROW):
        sys.exit(f"GROW.md stage rows changed: {[r[0] for r in rows]}")
    out = []
    for n, add, enter in rows:
        en_add, zh_add, en_enter, zh_enter = ZH_GROW[int(n)]
        if (add, enter) != (en_add, en_enter):
            sys.exit(f"GROW.md stage {n} changed in English; update ZH_GROW:\n  {add!r} | {enter!r}")
        cls = ' class="here"' if int(n) == 0 else ""
        out.append(f'<tr{cls}><td class="st">{n}</td><td>{code(zh_add)}<span class="en">{code(add)}</span></td>'
                   f'<td>{code(zh_enter)}<span class="en">{code(enter)}</span></td></tr>')
    foot = "階段名稱與說明由英文原檔 seed/GROW.md 翻成繁體中文；小字是英文原文。"
    return {"ROWS": "".join(out), "FOOT": esc(foot)}


def pages() -> None:
    q, m, tpl, grow = load()
    jobs = [("hero", 1440, hero_slots(q, m, tpl)), ("panel-questions", 720, question_slots(q)),
            ("panel-grow", 720, grow_slots(grow))]
    work = Path(tempfile.mkdtemp(prefix="seedkit-assets-"))
    try:
        shutil.copyfile(SRC / "base.css", work / "base.css")
        for name, _, fill in jobs:
            text = (SRC / f"{name}.html").read_text(encoding="utf-8")
            for k, v in fill.items():
                text = text.replace("{{" + k + "}}", v)
            left = re.findall(r"\{\{(\w+)\}\}", text)
            if left:
                sys.exit(f"{name}: unfilled slots {left}")
            (work / f"{name}.html").write_text(text, encoding="utf-8")
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for name, width, _ in jobs:
                page = browser.new_page(viewport={"width": width, "height": 1200}, device_scale_factor=2)
                page.goto((work / f"{name}.html").as_uri())
                page.wait_for_load_state("networkidle")
                geo = page.evaluate(OVERFLOW_JS)
                if geo["over"]:
                    sys.exit(f"{name}: elements overflow the canvas: {geo['over'][:5]}")
                page.screenshot(path=str(ASSETS / f"{name}.png"), clip={"x": 0, "y": 0, "width": width, "height": geo["h"]})
                print(f"wrote docs/assets/{name}.png ({width}x{geo['h']} css px, @2x)")
                page.close()
            browser.close()
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main() -> int:
    if "--only" in sys.argv:
        if sys.argv[sys.argv.index("--only") + 1:][:1] != ["flow"]:
            sys.exit("usage: build_assets.py [--only flow]")
        build_flow()
        return 0
    build_flow()
    pages()
    return 0


if __name__ == "__main__":
    sys.exit(main())
