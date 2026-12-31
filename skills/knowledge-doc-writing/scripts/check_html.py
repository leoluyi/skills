#!/usr/bin/env python3
"""檢查 HTML 文件的圖文是否一致、能不能轉回 Markdown。只提出建議，一律 exit 0。

用法：python3 scripts/check_html.py doc.html
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VOID = set("area base br col embed hr img input link meta source track wbr".split())
CONTROLS = {"button", "input", "select", "textarea"}
SHELL = Path(__file__).resolve().parent.parent / "assets/shell.html"
KEYWORDS = {"TD", "TB", "BT", "LR", "RL"}


def squash(text):
    return re.sub(r"\s+", "", text)


def shell_script_intact(html):
    script = re.search(r"<script>(.*?)</script>", SHELL.read_text(encoding="utf-8"), re.S)[1]
    return squash(script) in squash(html)


def mermaid_labels(source):
    """節點與參與者的文字。連線標籤不算，圖上常會省略。"""
    source = re.sub(r"\|[^|\n]*\|", " ", source)
    labels = re.findall(r'"([^"\n]+)"', source)
    source = re.sub(r'"[^"\n]*"', "", source)
    labels += re.findall(r"\w[\[({]+([^\[\](){}\n]+)[\])}]+", source)
    labels += re.findall(r"^\s*(?:participant|actor)\s+(?:\S+\s+as\s+)?(.+)$", source, re.M)
    labels = [re.sub(r"<br\s*/?>", "", label).strip(" /\\") for label in labels]
    return [label for label in dict.fromkeys(labels) if label and label not in KEYWORDS]


class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.figures, self.notes = [], [], []
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and (attrs.get("href") or "").startswith("#"):
            self.links.append(attrs["href"][1:])
        if tag in CONTROLS:
            self.notes.append(f"第 {self.getpos()[0]} 行寫死了 <{tag}>，控制元件應由固定 script 產生")
        if tag == "figure":
            self.figures.append({"line": self.getpos()[0], "svg": None, "texts": [], "mermaid": ""})
        if self.figures and "figure" in self.stack:
            figure = self.figures[-1]
            if tag == "svg" and figure["svg"] is None:
                figure["svg"] = ""
            if tag == "text" and "svg" in self.stack:
                figure["texts"].append("")
        if tag not in VOID:
            self.stack.append("mermaid" if "language-mermaid" in (attrs.get("class") or "") else tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i] == tag or (tag == "code" and self.stack[i] == "mermaid"):
                del self.stack[i:]
                return

    def handle_data(self, data):
        if "figure" not in self.stack:
            return
        figure = self.figures[-1]
        if "mermaid" in self.stack:
            figure["mermaid"] += data
        elif "svg" in self.stack and "style" not in self.stack:
            figure["svg"] += data
            if "text" in self.stack:
                figure["texts"][-1] += data


def check(html):
    doc = Doc()
    doc.feed(html)
    notes = doc.notes
    if "</html>" in html.lower() and not shell_script_intact(html):
        notes.append("固定 script 與 assets/shell.html 不同，互動可能失效：從 shell.html 原樣複製（舊版外殼產生的文件可略過）")
    for figure in doc.figures:
        if figure["svg"] is None:
            continue
        where = f"第 {figure['line']} 行的 figure"
        drawn = squash(figure["svg"])
        missing = [label for label in mermaid_labels(figure["mermaid"]) if squash(label) not in drawn]
        if missing:
            notes.append(f"{where} 的 Mermaid 有、SVG 沒有：{'、'.join(missing)}")
        if figure["mermaid"]:
            source = squash(re.sub(r"<br\s*/?>", "", figure["mermaid"]))
            texts = dict.fromkeys(" ".join(text.split()) for text in figure["texts"])
            # 沒有文字的片段是步驟編號或符號
            extra = [text for text in texts if re.search(r"[^\W\d_]", text) and squash(text) not in source]
            if extra:
                notes.append(f"{where} 的 SVG 有、Mermaid 沒有（轉 Markdown 會消失，純註解可略過）：{'、'.join(extra)}")
    notes += [f"錨點 #{link} 找不到目標" for link in dict.fromkeys(doc.links) if link and link not in doc.ids]
    return notes


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as handle:
        found = check(handle.read())
    print("\n".join(f"- {note}" for note in found) if found else "沒有發現問題")
