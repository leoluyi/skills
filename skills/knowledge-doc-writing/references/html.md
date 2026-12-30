# HTML 產出規則

產出單一自足的 `.html` 檔：CSS 與 script 內嵌，不依賴外部資源，離線可讀。
複製 [../assets/shell.html](../assets/shell.html)，填入 `{{…}}` 與各 `<section>` 的內容；`<style>` 與 `<script>` 原樣保留。
章節標題依文件定位調整，文件不是中文時一併改 `<html lang>` 與固定標題。
四型各自一個帶 `id` 的 `<section>`，跨型內容用頁內錨點互指。
`blocks.md` 的組裝模板以 Markdown 示意章節順序；輸出 HTML 時沿用順序，換成語意標籤：開頭用 `<blockquote class="thesis">`，程式碼用 `<pre><code>`，結尾總結用 `.summary`。
程式碼與設定檔裡的 `<`、`>`、`&` 要 escape。
文末 `<section id="trust">` 以可見的 `<dl>` 列出 `sources`、`verified`、`stale_after`，填寫規則見 SKILL.md S6；沒有查證紀錄時，`verified` 的 `<dd>` 寫「無」。
參考來源併入這裡，不重複列兩份；內文引用來源時連到 `#src-<id>`。

## inline SVG 與固定外殼

- **所有圖表（infographic）一律用 inline SVG**，不用 canvas、點陣圖、或外部圖片。理由：SVG 是文字，未來要調整（改標籤、換配色、加節點）時人和模型都能直接編輯，不必重畫。既有 Markdown 文件裡的 Mermaid 圖轉 HTML 時**重繪為手工 inline SVG，不嵌 Mermaid runtime**——執行期渲染的圖無法離線閱讀，DOM 也難維護。
- **文件外殼固定套用預設模板，每次都一樣，不重新設計**。色彩、字體、版面、表格與區塊樣式一律用 `shell.html` 的 CSS，不因主題另挑色票或字體。一致的外觀是知識庫的資產：讀者掃過十份文件會認得「這是我們的知識文件」。
- SVG 圖要能獨立讀懂：圖內標籤完整，不依賴周邊文字；配色與整體 token 一致。
- 條列項目符號用真正的 bullet，不用破折號充當（破折號在條列裡是「概念名 — 說明」的分隔符，兩者不可混用）；樣式用 `ul.kv`。
- 尊重 `prefers-reduced-motion`，行動裝置可讀（`shell.html` 已含）。

## 互動元件

互動只強化已經寫在頁面上的靜態內容：停用 JS、列印或轉成 Markdown 時，全文仍然完整。
預設用靜態文字與靜態圖。

過程播放、逐步走查與滑桿要不要做，依 SKILL.md S5 替每個記憶點決定；畫面上只放說明那個記憶點需要的東西。
分頁、篩選、搜尋是幫讀者找資料用的，依下表的需求決定。
下表是值得加的情況，不是要湊齊的清單。

目錄與程式碼複製鈕由 script 自動加上，不必標記。

| 讀者需求 | 放在哪一型 | 標記 |
|---|---|---|
| 跟著流程一步步看，並對照圖、程式碼或公式同時怎麼變 | explanation | `<div class="walkthrough">` 包住這些 view 與 `<ol class="steps">`；第 n 項對應 `data-step` 含 n 的元素（SVG 節點、程式碼行的 `<span>`、表格列），跨步驟寫 `data-step="1 3"` |
| 看懂數量怎麼累積、項目怎麼在各階段之間移動（排隊、連線池、rolling update、重試） | explanation | `<div class="explorer">` 加上 `frames`，見「過程播放」 |
| 感受參數改變時結果怎麼跟著變 | explanation | `<div class="explorer" data-model="…">`，見下節 |
| 在一長串事件、log 或案例裡找到相關的幾筆 | reference | `<div class="records">`，每筆一個 `<details data-type="類型">`；`<summary>` 寫出類型與重點 |
| 從一長串參數找到某一個 | reference | `<table data-filter>`，約十列以上才值得 |
| 只看自己環境的做法 | how-to | `<div class="tabs">`，每個選項一個帶 `id` 的 `<section>`，第一個子元素是 `<h4>` 標題 |
| 需要時才看的長輸出 | 任何一型 | `<details><summary>` |
| 比較數量或看趨勢 | explanation、reference | 靜態 SVG 圖表，讀者需要精確數字時附資料表 |

tutorial 只有一條路線，所以不用分頁。
按鈕、輸入框由 script 在載入時產生，HTML 只寫上表的標記。
讀者需求不在表內時，用靜態寫法。
要上傳檔案、手動校正或匯出成果的是工具，不是知識文件，建議使用者另外製作。

### 參數探索

一組參數是唯一的狀態，數值與圖都由同一個 model 函式算出，所以各個 view 一定同步。
在固定 script 之前加一個 `<script>` 定義 model，它回傳所有輸出，包含 SVG 屬性值：

```html
<div class="explorer" data-model="littles-law">
  <ul class="params">
    <li data-param="rps" data-min="50" data-max="1000" data-by="50" data-value="200">每秒請求數：<b data-out="rps">200</b></li>
    <li data-param="ms" data-min="10" data-max="500" data-by="10" data-value="100">平均延遲（ms）：<b data-out="ms">100</b></li>
  </ul>
  <p>同時處理中的請求數：<b data-out="inflight">20</b></p>
  <figure><svg viewBox="0 0 500 30"><rect height="30" width="20" data-bind="width:bar"/></svg>
    <figcaption>同時處理中的請求數</figcaption></figure>
</div>
<script>window.models={'littles-law':({rps,ms})=>({inflight:rps*ms/1000,bar:rps*ms/1000})}</script>
```

- HTML 裡寫好預設值算出的數字與圖形，載入前後一致。
- 正文寫出結論與結果轉折處，讀者不拉滑桿也讀得到；需要對照多組數字時再附代表值表。
- 公式要有來源，並寫明適用範圍；簡化過的模型標示為示意。

### 過程播放

model 回傳 `frames` 時，script 會加上播放、逐格與時間軸，並讓每個項目在區域之間移動：

```html
<div class="explorer" data-model="tiny-pool" data-tick="800">
  <p>使用中 <b data-out="poolCount">2</b>，排隊 <b data-out="queueCount">1</b>　<b data-out="hook">排隊</b></p>
  <figure><svg viewBox="0 0 400 110">
    <rect data-zone="queue" data-tone="warn" x="10" y="30" width="180" height="70" fill="#FBF3E4" stroke="#B97514"/>
    <rect data-zone="pool" data-tone="b" x="210" y="30" width="180" height="70" fill="#E3F2F1" stroke="#0E7C7B"/>
    <g data-static>…手繪關鍵時刻的項目，給沒有 JS 與轉檔時看…</g>
  </svg><figcaption>…連線歸還得比請求來得慢，池子一滿，新請求只能排隊。</figcaption></figure>
</div>
<script>window.models={'tiny-pool':()=>({capacity:{pool:2},hook:'',frames:[
  {label:'請求 1、2 取得連線',zones:{queue:[],pool:[1,2]}},
  {label:'沒有空連線，請求 3 排隊',hook:'排隊',zones:{queue:[3],pool:[1,2]}},
  {label:'請求 1 歸還，請求 3 遞補',zones:{queue:[],pool:[3,2]}}]})}</script>
```

- `zones` 列出每一格各區域有哪些項目；同一個編號換區域就會移動過去。用 `null` 留空位，項目才會待在原本的位置。
- `capacity` 畫出空位，讓讀者看到還剩多少。`<區域名>Count` 自動算好，用 `data-out` 顯示在區域標題。
- 每一格的其他欄位也能用 `data-out`、`data-bind` 連動，例如時間折線圖上的游標。
- `hook` 是關鍵字：頂層給空字串，從轉折那格起填上，條件解除才清掉；HTML 裡的預設文字直接寫關鍵字。
- 素材只有公式或前後數字時，依它推算中間各格，圖說標明「示意」與推算方式。
- 需要改變條件重看時，加上 `.params`，由 model 依參數算出 `frames`；步數少就直接手寫。

設計過程時：

- 每個項目都看得到、有編號，讀者能追著同一個從頭看到尾；數量與容量標在它所在的區域旁。
- 依「正常 → 條件改變 → 開始累積 → 後果」安排，每格的 `label` 說明這一刻發生什麼、為什麼；使用中與排隊等數量一直顯示在畫面上。
- 先寫好關鍵時刻表，每一列對應一格，數字相同；需要更細的過程時在中間加格。
- 每格只前進一小步，轉折點之前與之後都要看得到。讀者不一定會停在轉折那格，所以由畫面標出關鍵字。有上限時，把總數拆成「使用中」與「等待中」兩個區域分別計數，不只畫總數超過上限；容量剛好用滿、還沒有項目在等的那一刻自成一格，下一格才開始等待，並標出關鍵字。
- 項目數與容量來自素材，不沿用範例的數字。數量大到畫不下時，項目與容量用同一個比例縮小並寫明，例如上限 200、尖峰 600、一點代表 50，就是 4 格容量與 12 個點；這時畫面上的數字由每格自填實際數量再用 `data-out` 顯示，不用自動算的 `<區域名>Count`。
- 重點是累積的速度時，在下方加時間折線圖，與動畫共用同一個時間。
- 靜態圖、`data-out` 的預設數字與圖說都寫轉折那一刻，三者一致，旁邊放關鍵時刻表（見 [blocks.md](blocks.md)），不播放也能懂。
- 交付前在瀏覽器播完一次，核對每一格的數量與規則一致；沒有瀏覽器就回報未檢查。

## 可轉回 Markdown 的寫法

- 轉成 Markdown 時不保留互動，只留核心文字與靜態圖表，所以知識都寫在正文，不只放在操作結果裡。
- 流程與架構圖在同一個 `<figure>` 裡附 Mermaid，轉檔後仍可用文字編輯。Mermaid 只當文字，不載入 runtime：

  ```html
  <figure id="fig-flow">
    <svg>…</svg>
    <details class="diagram-source"><summary>圖的文字版</summary><pre><code class="language-mermaid">flowchart LR
    A[行動 App] --&gt; B[Mobile BFF]</code></pre></details>
    <figcaption>圖 1：請求路徑</figcaption>
  </figure>
  ```

- 其他圖轉檔時存成 `.svg` 檔，所以每張圖在預設狀態就要完整可讀；樣式寫在 SVG 屬性或它自己的 `<style>`，顏色用固定 token。
- SVG 與 Mermaid 的節點名稱一字不差，改圖時兩邊一起改。
- 表格 cell 只放行內內容，不合併儲存格；需要條列時改用清單或拆成多列。

有 Python 時，交付前執行 `python3 scripts/check_html.py <doc>.html`，處理它列出的項目；沒有就照上面逐項目視檢查。

## 圖表內容設計掛法

需要設計圖表（架構圖、流程圖、對照圖）時，引用 `infographic-design` skill 處理**圖的內容設計**，只用在圖本身、不用在文件外殼。畫「這個協定／管線／架構怎麼運作」這類機制圖時，另讀該 skill 的 `references/bytebytego-style.md`，用編號走查（numbered walkthrough）把複雜流程講成可循序讀懂的序列，不是泛泛的方框加箭頭。

**文件外殼與整體視覺語言以本檔固定模板為準，覆蓋該 skill 自己的色彩與字體系統**：圖表顏色一律從文件既有 token（`--ink`、`--muted`、`--accent-a`、`--accent-b`、`--warn`）裡挑，不新開色票；字體沿用 `--font-body`／`--font-mono`。同一份文件裡圖表與正文永遠是同一套視覺語言，換主題也不重新設計外觀。
