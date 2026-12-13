"""GitHub Pages 用の静的サイトを _site/ に生成する。

- web/ 以下（手書きの静的ページ・共通アセット）をそのままコピー
- Streamlit 版の pages/*.py に埋め込まれている HTML（Na補正・尿中電解質・KFRE・PREVENT）を
  そのまま取り出して単独ページ化する（Streamlit 側を編集すれば静的版にも自動で反映される）
- ICLS Tips は pages/09_.ICLS_tips.py の ICLS_DATA から HTML を生成
- 全ファイルを事前キャッシュする Service Worker（sw.js）を生成（オフライン対応）

使い方:
    python scripts/build_pages.py            # _site/ を生成
    python -m http.server -d _site 8000      # ローカル確認 → http://localhost:8000/
"""

from __future__ import annotations

import ast
import hashlib
import html
import json
import re
import shutil
import sys
import textwrap
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
PAGES = ROOT / "pages"
OUT = ROOT / "_site"

# Streamlit ページ → 静的ページ（HTML 埋め込み型）
EMBEDDED = {
    "04_sodium_calc.py": "sodium.html",
    "04_urine_calc.py": "urine.html",
    "12_KFRE_yosoku.py": "kfre.html",
    "13_PREVENT_yosoku.py": "prevent.html",
}
ICLS_SRC = "09_.ICLS_tips.py"

PWA_HEAD = """
<link rel="manifest" href="../manifest.webmanifest">
<meta name="theme-color" content="#0b1424">
<link rel="icon" href="../img/icon-192.png">
<link rel="apple-touch-icon" href="../img/icon-192.png">
<script src="../assets/pwa.js" defer></script>
"""

HOME_BAR = """
<div style="position:sticky;top:0;z-index:2147483000;display:flex;align-items:center;gap:10px;background:#0b1424;padding:6px 12px;font-family:'Hiragino Kaku Gothic ProN','Meiryo',sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.2)">
  <a href="../index.html" style="color:#e0f2fe;text-decoration:none;font-weight:700;font-size:13px;border:1px solid rgba(125,211,252,.5);border-radius:8px;padding:3px 10px;white-space:nowrap">← ホーム</a>
  <span style="color:#94a3b8;font-size:12px;line-height:1.3">信州上田医療センター 腎臓内科 Clinical Suite</span>
</div>
"""


def module_constant(py_file: Path, name: str):
    """Python ファイルを実行せずに、トップレベル定数 name の値を取り出す。"""
    tree = ast.parse(py_file.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise SystemExit(f"{py_file.name}: {name} が見つかりません")


def build_embedded(src: Path, dst: Path) -> None:
    doc = module_constant(src, "html_code").strip()
    if "<head>" not in doc or "<body" not in doc:
        raise SystemExit(f"{src.name}: <head>/<body> が見つからないため変換できません")
    doc = doc.replace("<head>", "<head>" + PWA_HEAD, 1)
    doc = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + HOME_BAR, doc, count=1)
    dst.write_text(doc + "\n", encoding="utf-8")


# ---------------------------------------------------------------- ICLS
def icls_markdown(text: str) -> str:
    # Streamlit の st.markdown と同じく dedent + strip してから CommonMark で描画する。
    # 字下げ由来の「コードブロック化」は意図しない表示なので無効化している。
    body = textwrap.dedent(text).strip()
    # 元データの "$\rightarrow$" は Python の通常文字列なので "\r" が改行文字になっている
    body = re.sub(r"\$(?:\\r|\r)ightarrow\$", "→", body)
    md = MarkdownIt("commonmark", {"html": False}).enable("table").disable("code")
    return md.render(body)


def build_icls(dst: Path) -> None:
    data = module_constant(PAGES / ICLS_SRC, "ICLS_DATA")
    tabs, panels = [], []
    for i, (title, items) in enumerate(data.items()):
        pid = f"icls{i}"
        active = ' class="active"' if i == 0 else ""
        tabs.append(f'<button data-tab="{pid}"{active}>{html.escape(title)}</button>')
        dets = "".join(
            f'<details class="exp icls-item"><summary>📌 {html.escape(it["title"])}</summary>'
            f'<div class="exp-body md">{icls_markdown(it["text"])}</div></details>'
            for it in items
        )
        panels.append(f'<section id="{pid}" class="tab-panel" data-title="{html.escape(title)}"{" hidden" if i else ""}>{dets}</section>')

    page = f"""<!DOCTYPE html>
<html lang="ja" translate="no">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="google" content="notranslate">
<title>ICLS Guide</title>
<link rel="stylesheet" href="../assets/common.css">
{PWA_HEAD.strip()}
<script src="../assets/common.js"></script>
<style>
  .md table {{ border-collapse: collapse; width: 100%; font-size: .9rem; margin: 8px 0; display: block; overflow-x: auto; }}
  .md th, .md td {{ border: 1px solid var(--border); padding: 6px 9px; vertical-align: top; }}
  .md th {{ background: #f1f5f9; }}
  .md p {{ margin: .5em 0; }}
  .md ul, .md ol {{ padding-left: 1.4em; }}
  .md li {{ margin: .25em 0; }}
  .search-row {{ display: flex; gap: 8px; align-items: center; margin: 4px 0 6px; }}
  .search-row input {{ flex: 1; }}
  .tab-panel .tab-head {{ display: none; }}
  body.searching .tabs {{ display: none; }}
  body.searching .tab-panel .tab-head {{ display: block; font-weight: 700; color: var(--red); margin: 14px 0 4px; }}
  #noHit {{ display: none; }}
</style>
</head>
<body>
<header class="topbar">
  <a class="home" href="../index.html">← ホーム</a>
  <div class="ttl">🚑 ICLS Instructor Guide<small>急変対応・ICLSプロトコルの要点</small></div>
</header>
<main class="main narrow">
  <div class="search-row"><input id="q" type="search" placeholder="🔍 全タブから検索（例: CCF, 同期, アドレナリン）" autocomplete="off"></div>
  <div class="tabs" data-tabs>{"".join(tabs)}</div>
  {"".join(panels)}
  <div id="noHit" class="alert info">該当する項目がありません。</div>
</main>
<script>
(function () {{
  // 検索中は全タブを縦に並べ、ヒットした項目だけを開いて表示する
  const q = document.getElementById("q");
  const noHit = document.getElementById("noHit");
  const panels = Array.from(document.querySelectorAll(".tab-panel"));
  panels.forEach((p) => p.insertAdjacentHTML("afterbegin", '<div class="tab-head">' + p.dataset.title + "</div>"));
  let saved = null; // 検索前に開いていたタブ
  q.addEventListener("input", () => {{
    const s = q.value.trim().toLowerCase();
    if (s) {{
      if (saved === null) saved = Math.max(0, panels.findIndex((p) => !p.hidden));
      document.body.classList.add("searching");
      let any = false;
      panels.forEach((p) => {{
        let hit = 0;
        p.querySelectorAll(".icls-item").forEach((d) => {{
          const ok = d.textContent.toLowerCase().includes(s);
          d.hidden = !ok;
          d.open = ok;
          if (ok) hit++;
        }});
        p.hidden = hit === 0;
        if (hit) any = true;
      }});
      noHit.style.display = any ? "none" : "block";
    }} else {{
      document.body.classList.remove("searching");
      panels.forEach((p, i) => {{
        p.hidden = i !== saved;
        p.querySelectorAll(".icls-item").forEach((d) => {{ d.hidden = false; d.open = false; }});
      }});
      saved = null;
      noHit.style.display = "none";
    }}
  }});
}})();
</script>
</body>
</html>
"""
    dst.write_text(page, encoding="utf-8")


# ---------------------------------------------------------------- Service Worker
SW_TEMPLATE = """/* 自動生成: scripts/build_pages.py */
const CACHE = "nephro-tools-%(version)s";
const FILES = %(files)s;

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});
// キャッシュ優先（即時表示）。キャッシュに無いものだけネットへ。
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then((hit) => hit || fetch(e.request))
  );
});
"""


def build_sw(out: Path) -> None:
    files = sorted(p for p in out.rglob("*") if p.is_file() and p.name not in ("sw.js", ".nojekyll"))
    h = hashlib.sha256()
    for p in files:
        h.update(p.relative_to(out).as_posix().encode())
        h.update(p.read_bytes())
    rel = ["./"] + [p.relative_to(out).as_posix() for p in files]
    (out / "sw.js").write_text(
        SW_TEMPLATE % {"version": h.hexdigest()[:12], "files": json.dumps(rel, ensure_ascii=False, indent=2)},
        encoding="utf-8",
    )


def main() -> None:
    # フォルダ自体は残して中身だけ消す（ローカルサーバーが _site を開いていても再ビルドできるように）
    OUT.mkdir(exist_ok=True)
    for p in OUT.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    shutil.copytree(WEB, OUT, dirs_exist_ok=True)
    tools = OUT / "tools"
    tools.mkdir(exist_ok=True)
    for src, name in EMBEDDED.items():
        build_embedded(PAGES / src, tools / name)
    build_icls(tools / "icls.html")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    build_sw(OUT)
    n = sum(1 for p in OUT.rglob("*") if p.is_file())
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"built {OUT} : {n} files, {size / 1024:.0f} KiB")


if __name__ == "__main__":
    sys.exit(main())
