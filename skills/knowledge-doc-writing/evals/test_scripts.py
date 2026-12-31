"""scripts/ 與 assets/shell.html 的自我檢查：uv run python evals/test_scripts.py（轉檔測試需要 pandoc）"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check_html import check  # noqa: E402

BODY = """
<section id="explanation"><h2>概觀與原理（Explanation）</h2>
<p>參數見 <a href="#reference">Reference</a>，圖見 <a href="#fig-flow">圖 1</a>，依據 <a href="#src-newman">Newman</a>。</p>
<ul class="kv"><li><b>佔滿</b> — 歸還比請求慢，連線就會用完。線索：佔滿看「幾條」，逾時看「多久」。</li></ul>
<table><thead><tr><th>時刻</th><th>使用中</th><th>排隊</th></tr></thead><tbody><tr><td>轉折：<b>佔滿</b></td><td>50</td><td>1</td></tr></tbody></table>
<div class="walkthrough">
<figure id="fig-flow"><svg viewBox="0 0 420 120" role="img" aria-label="請求路徑"><g data-step="1"><rect x="5" y="30" width="110" height="50" fill="#E8EDF4"/><text x="20" y="60">行動 App</text></g><g data-step="1 2"><rect x="150" y="30" width="110" height="50" fill="#E3F2F1"/><text x="165" y="60">Mobile BFF</text></g><g data-step="2"><rect x="295" y="30" width="110" height="50" fill="#E8EDF4"/><text x="310" y="60">訂單服務</text></g></svg>
<details class="diagram-source"><summary>圖的文字版</summary><pre><code class="language-mermaid">flowchart LR
  A[行動 App] --&gt; B[Mobile BFF]
  B --&gt; C[(訂單服務)]</code></pre></details>
<figcaption>圖 1：請求路徑</figcaption></figure>
<ol class="steps"><li>App 只呼叫自己的 BFF。</li><li>BFF 向訂單服務取資料。</li></ol>
</div>
<div class="explorer" data-model="law"><ul class="params"><li data-param="rps" data-min="50" data-max="1000" data-by="50" data-value="200">每秒請求數：<b data-out="rps">200</b></li></ul>
<figure><svg viewBox="0 0 500 30"><defs><linearGradient id="g"><stop offset="0" stop-color="var(--ink)"/></linearGradient><marker id="m" refX="5" markerWidth="6"><path d="M0 0L5 3"/></marker></defs><style>text{font:600 14px var(--font-body)}</style><text x="30" y="20">a &lt; b &amp; 流量</text><rect id="bar" fill="var(--accent-b)" height="30" width="20" data-bind="width:n"/></svg><figcaption>處理中請求</figcaption>
<table><thead><tr><th>rps</th><th>結果</th></tr></thead><tbody><tr><td>1000</td><td>100</td></tr></tbody></table></figure><p>結果：<b id="result" data-out="n">20</b></p></div>
<script>window.models={law:({rps})=>({n:rps/10})}</script>
<div class="records"><details data-type="錯誤"><summary>錯誤：逾時</summary><p>上游沒回應</p></details><details data-type="查詢"><summary>查詢：訂單</summary><p>成功</p></details></div>
<dl class="adr"><dt>決策</dt><dd>先不導入。</dd></dl>
</section>
<section id="reference"><h2>參數與結構（Reference）</h2>
<table data-filter><thead><tr><th>參數</th><th>說明</th></tr></thead><tbody>
<tr><td><code>Image</code></td><td><ul><li>必填</li><li>完整映像名稱</li></ul></td></tr>
<tr><td><code>Volume</code></td><td>掛載點</td></tr></tbody></table>
</section>
<section id="how-to"><h2>操作任務（How-to）</h2>
<div class="tabs"><section id="docker"><h4>Docker</h4><pre><code class="language-bash">docker run web</code></pre></section>
<section id="podman"><h4>Podman</h4><pre><code class="language-bash">podman run web &lt; in</code></pre></section></div>
<details><summary>完整輸出</summary><p>輸出內容</p></details>
</section>
<section id="trust"><h2>來源與查證</h2><dl>
<dt>sources</dt><dd><ul class="src"><li id="src-newman"><a href="https://samnewman.io/patterns/architectural/bff/">Sam Newman: "BFF"</a></li></ul></dd>
<dt>verified</dt><dd><ul class="src"><li>codex/5.6 @ 2026-07-31T12:00:00Z</li></ul></dd>
<dt>stale_after</dt><dd>2027-01-31T00:00:00Z</dd></dl></section>
"""


def sample():
    shell = (ROOT / "assets/shell.html").read_text(encoding="utf-8")
    head, rest = shell.split('<section id="explanation">', 1)
    tail = rest[rest.index("</main>"):]
    return re.sub(r"\{\{(.*?)\}\}", r"\1", head) + BODY + tail


def convert(html):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "doc.html"
        path.write_text(html, encoding="utf-8")
        run = subprocess.run(
            ["pandoc", str(path), "-f", "html", "-t", "gfm-raw_html", "--wrap=none",
             f"--lua-filter={ROOT / 'scripts/html2md.lua'}", "-o", f"{tmp}/doc.md"],
            capture_output=True, text=True, check=True)
        svgs = [p.read_text(encoding="utf-8") for p in sorted(Path(tmp).glob("doc.assets/*.svg"))]
        return (Path(tmp) / "doc.md").read_text(encoding="utf-8"), run.stderr, svgs


class Convert(unittest.TestCase):
    def test_keeps_all_content(self):
        md, err, svgs = convert(sample())
        self.assertEqual(err, "")
        for text in (
            "``` mermaid", "[(訂單服務)]",
            "1.  App 只呼叫自己的 BFF。", "**決策**", "先不導入。",
            "**佔滿** — 歸還比請求慢，連線就會用完。線索：", "| 轉折：**佔滿** | 50", "必填；完整映像名稱", "docker run web", "podman run web < in", "完整輸出", "輸出內容",
            "#### Podman", "每秒請求數：**200**", "| 1000 | 100", "錯誤：逾時", "上游沒回應", "查詢：訂單", "*圖 1：請求路徑*",
            "[Reference](#參數與結構reference)", "[圖 1](#概觀與原理explanation)", "[Newman](https://samnewman.io/patterns/architectural/bff/)",
            "id: newman", 'title: "Sam Newman: \\"BFF\\""', '{ by: "codex/5.6", at: 2026-07-31T12:00:00Z }',
            "stale_after: 2027-01-31T00:00:00Z",
        ):
            self.assertIn(text, md)
        # 有 Mermaid 的圖不存 SVG；其餘存檔，且脫離頁面 CSS 也能看
        self.assertIn("![處理中請求](doc.assets/figure-1.svg)", md)
        self.assertEqual(len(svgs), 1)
        self.assertIn('fill="#0E7C7B"', svgs[0])
        ElementTree.fromstring(svgs[0])
        for text in ("xmlns=", 'viewBox="0 0 500 30"', "<linearGradient", "</linearGradient>", "refX=", "markerWidth="):
            self.assertIn(text, svgs[0])
        self.assertTrue(md.startswith("---\nsources:"))
        self.assertIn("\n> 一句話定義", md)
        for text in ("base64", "[TABLE]", "window.models", "圖的文字版", "來源與查證", "<div"):
            self.assertNotIn(text, md)

    def test_reports_loss(self):
        _, err, _ = convert('<h1>x</h1><svg><text>A</text></svg><p><a href="#gone">y</a></p><table><tr><th>a</th><th>b</th></tr>'
                         '<tr><td colspan="2">c</td></tr></table>')
        for text in ("不在 <figure> 內", "#gone", "合併儲存格"):
            self.assertIn(text, err)


class Check(unittest.TestCase):
    def test_clean_document(self):
        self.assertEqual(check(sample()), [])

    def test_findings(self):
        notes = "\n".join(check(
            '<button>x</button><a href="#gone">y</a>'
            '<figure><svg><text>Client</text></svg><pre><code class="language-mermaid">'
            'flowchart LR\n a[Client] --&gt; b["新節點"]</code></pre></figure>'))
        for text in ("<button>", "#gone", "SVG 沒有：新節點"):
            self.assertIn(text, notes)

    def test_shell_script(self):
        html = sample()
        for broken in (html.replace("classList.toggle", "classList.add", 1), re.sub(r"<script>.*?</script>", "", html, flags=re.S)):
            self.assertNotEqual(broken, html)
            self.assertIn("固定 script", "\n".join(check(broken)))

    def test_svg_only_node(self):
        def notes(extra):
            return check(f'<figure><svg><text>1</text><text>API <tspan>Gateway</tspan></text><text>驗證</text>{extra}</svg>'
                         '<pre><code class="language-mermaid">flowchart LR\n a[API&lt;br/&gt;Gateway] --&gt;|驗證| b[API]'
                         '</code></pre></figure>')
        self.assertEqual(notes(""), [])
        self.assertIn("Mermaid 沒有（轉 Markdown 會消失，純註解可略過）：快取", notes("<text>快取</text>")[0])


if __name__ == "__main__":
    if sys.argv[1:2] == ["--sample"]:
        print(sample())
    else:
        unittest.main()
