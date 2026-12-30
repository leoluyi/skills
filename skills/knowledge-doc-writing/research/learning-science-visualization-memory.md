# 學習研究調查：動態視覺化與概念記憶怎麼取得平衡

調查日期：2026-12-30。
用途：支撐互動元件與記憶點規則的設計，屬研發參考，不是 runtime 指令。
範圍：以 meta-analysis 為主，涵蓋到 2026 年的研究。

## 結論

- 讀者要學的是「怎麼變」時，用動畫；要學的是「長什麼樣、誰連到誰」時，用靜態圖。
- 動畫與圖要標出關鍵字，並拿掉與重點無關的裝飾。
- 記憶點靠意義、因果與對比建立，不以諧音或字首口訣為預設。
- 自測題要附答案；沒有答案的自測幾乎沒有效果。

## 證據

效果量為 Cohen's *d* 或 Hedges' *g*，正值代表該做法較有利。
各研究的對照組不同，數字不能跨列直接比大小。

| 主題 | 發現 | 來源 | 查證程度 |
|---|---|---|---|
| 動畫 vs 靜態圖，整體 | 優勢小到中等：*d* = 0.37（2007）、*g* = 0.226（2016） | [Höffler & Leutner 2007][hoffler]、[Berney & Bétrancourt 2016][berney] | 摘錄，並與 Ploetzner 2021 的引述相符 |
| 動畫 vs 靜態圖，依學習內容 | 要學複雜變化（例如快慢、加減速）*g* = 0.647；要學簡單變化（例如移動方向）*g* = 0.340；不必學變化 *g* = 0.043 | Ploetzner et al. 2020，轉引自 [Ploetzner et al. 2021][ploetzner] | 讀 2021 年論文的引述，未讀 2020 年原文 |
| 動作 vs 空間配置 | 88 名大學生學齒輪機構：看動畫的人較會辨認動作，看圖片的人較會辨認空間配置 | [Ploetzner et al. 2021][ploetzner] | 已核對原文摘要 |
| 互動與動畫呈現健康風險機率 | 整體沒有強證據顯示優於靜態圖 | [Ancker et al. 2024][ancker] | 已核對原文摘要 |
| 播放控制 | 不能控制速度的動畫，相對靜態圖的優勢反而較大（*g* = 0.309） | [Berney & Bétrancourt 2016][berney] | 僅看搜尋摘錄 |
| 提示重點（signaling、cueing） | 學習成效 *d* = 0.38；另一篇為記憶 *d* = 0.27、遷移 *d* = 0.34 | [2020 meta-analysis][signal]、[2017 meta-analysis][cue] | 已核對原文摘要 |
| 有趣但無關的細節 | 有小幅負面影響：整體 *g* = −0.16，理解 *g* = −0.19 | [2025 meta-analysis][seductive] | 已核對原文摘要 |
| 比較案例 | 優於只看單一案例等對照做法，*d* = 0.50 | [Alfieri et al. 2013][alfieri] | 僅看搜尋摘錄 |
| 記憶術整體 | *d* = 0.50，在十種學習技巧中屬後段；大學生的平均為 0.20 | [Donoghue & Hattie 2021][donoghue] | 已核對原文表格 |
| Keyword mnemonic 的持久度 | 立即測驗較好，兩天後反而輸給從語意脈絡學習；多次練習可以改善 | [Wang & Thomas 1995][wang] | 已核對原文摘要 |
| 自我回想，教室情境 | 整體 *g* = 0.37；事實知識 *g* = 0.53，概念知識未達顯著（*p* = .10，只有 10 個效果量） | [2026 meta-analysis][classroom] | 已核對原文 |
| 自我回想 vs 深入加工 | 整體只略勝（*g* = 0.14）；沒有回饋時，深入加工較好 | [2025 meta-analysis][elaborative] | 已核對原文 |
| 在心裡回想 | 有正確答案回饋 *g* = 0.59；沒有回饋 *g* = 0.04，未達顯著 | [2025 meta-analysis][covert] | 已核對原文 |
| 讀之前先猜答案 | 有幫助的是被問到的內容（*g* = 0.54），沒問到的幾乎沒有（*g* = 0.04） | [St. Hilaire et al. 2024][prequestion] | 已核對原文摘要 |

Keyword mnemonic 指用諧音或圖像聯想來記單字的技巧，不是「列出關鍵字」。

## 對 skill 設計的推論

以下是從證據推出的設計建議，沒有研究直接測過這種知識文件。

- **動畫門檻**：先問「讀者要記住的是變化本身嗎」，例如累積速度、先後順序、彼此影響。是才做動畫；架構與歸屬關係用靜態圖。
- **每個動畫綁一個記憶點**：關鍵字在轉折那一格標出來，圖說用一句因果收尾。
- **記憶點格式**：關鍵字 + 一句因果 + 一個線索。線索優先用與相近概念的對比，其次才是類比、公式或畫面。
- **數量要少**：被提示與被問到的內容受益最明顯，所以只選讀者最該帶走的幾個。「3-5 個」是經驗值，不是研究結論。
- **自測題維持 opt-in**：對概念知識的效果還不確定，而且文件主要供查閱。啟用時每題都附答案，用 `<details>` 收起。
- **保留播放控制**：證據不支持「能自己控制就學得更好」，保留它是為了無障礙與查閱。因此轉折點要由畫面標出，不能指望讀者自己停在對的地方。

## 限制

- 多數研究的對象是學生，教材是課程內容；本 skill 的讀者是查文件的工程師。
- 「自我解釋」等技巧的效果來自學習者自己產生解釋，不能直接推論「文件替讀者寫好因果句」有同樣效果。
- 沒找到直接比較「互動式技術文件」與「靜態技術文件」長期記憶的 meta-analysis。
- 標示「摘錄」或「引述」的項目，寫進對外文件前要先讀原文。

[hoffler]: https://psycnet.apa.org/record/2007-18737-010
[berney]: https://tecfa.unige.ch/perso/sandra/pdf/Earli2016_berney_betrancourt_FINAL.pdf
[ploetzner]: https://link.springer.com/article/10.1007/s11251-021-09541-w
[ancker]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11491620
[signal]: https://link.springer.com/article/10.1007/s11423-020-09748-7
[cue]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5576760
[seductive]: https://link.springer.com/article/10.1007/s10648-025-10099-z
[alfieri]: https://eric.ed.gov/?id=EJ1000186
[donoghue]: https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2021.581216/full
[wang]: https://ovid.com/journals/jedup/pdf/00004760-199509000-00011~effect-of-keywords-on-long-term-retention-help-or-hindrance
[classroom]: https://link.springer.com/article/10.1007/s10648-026-10225-5
[elaborative]: https://link.springer.com/article/10.1007/s10648-025-10076-6
[covert]: https://link.springer.com/article/10.1007/s10648-025-10024-4
[prequestion]: https://pubmed.ncbi.nlm.nih.gov/37640836/
