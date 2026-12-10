<div align="center">

# bache-agent-system-seed-kit

**把巴哲自己用的 agent 工作規則整理成一份純文字種子：一句話請你的 agent 安裝，結果只多一個資料夾加兩段文字，隨時可以還原。種下去之後它會跟著你的使用長大，不是裝好就定型的一包。**

這是巴哲自己的工作系統，拿出來給大家參考的設計，不是標準。給 Claude Code 用；沒有 hook、沒有工具、沒有 skill、沒有記憶，只有文字。裡面附了維護規則（怎麼安全地改規則）和成長規則（什麼時候該長出下一層），所以它是起點，不是一次性的範本。

**繁體中文** · [English](README.en.md)

[![release](https://img.shields.io/github/v/release/WizerdBaChe/bache-agent-system-seed-kit?style=flat-square)](https://github.com/WizerdBaChe/bache-agent-system-seed-kit/releases/latest)
[![code: MIT](https://img.shields.io/badge/code-MIT-22863a?style=flat-square)](LICENSE)
[![docs: CC BY 4.0](https://img.shields.io/badge/docs-CC_BY_4.0-22863a?style=flat-square)](LICENSE-DOCS)

[安裝](#安裝) · [安裝流程](#安裝流程) · [限制](#限制) · [開發者文件](docs/DEVELOPER.md) · [給 agent 的入口](AGENTS.md) · [版本紀錄](CHANGELOG.md)

<img src="docs/assets/hero.png" alt="左側是新手對 agent 說的一句話（請讀這個 repo 的 v1.0.2 版 AGENTS.md，照 SETUP-AND-UPGRADE.md 的 Part B 安裝）和一個空的設定資料夾；右側是安裝後多出來的東西：bache-seed 資料夾與它的檔案樹（core.md、ops 資料夾裡五個檔案、questions.json 等，另有 install-record.json），以及附加在 CLAUDE.md 末尾的兩段：一段是五行預設偏好（你的區），一段是三行管理區塊，中間那行是 @bache-seed/core.md。" width="960">

<sub>圖由 <code>docs/assets/build_assets.py</code> 讀本 repo 的 <code>seed/</code> 檔案產生：檔案樹來自 <code>SEED-MANIFEST.json</code>，偏好行是 <code>questions.json</code> 的預設答案，兩段文字來自 <code>owner-zone.template.md</code>。圖內說明文字為繁體中文，檔名與規則文字保持原樣（英文）。</sub>

</div>

## 它解決什麼

作者曾經把一整包很大的規則直接裝到別人的機器上，看到五種壞結果。這個種子就是照著這五種設計的：

- **路徑對不上**：規則裡寫死作者機器上的資料夾，換一台電腦就找不到。種子裡每個路徑都相對於自己的資料夾，安裝時也不問你路徑，由 agent 自己去看。
- **問題答不出來**：安裝時一口氣問新手一堆他沒碰過的選項。種子最多問三題，每題都標好建議答案，回「不確定」就採用建議。
- **和你原有的設定打架**：蓋掉或撞上你已經寫好的規則。種子只在你的 `CLAUDE.md` 末尾附加，你已經寫過的主題以你的為準。
- **hook 和工具跑不起來**：依賴某個程式或某個資料夾，裝完沒反應。種子只有文字，安裝不需要 Python、git 或任何腳本。
- **agent 根本沒用到規則**：裝好了，agent 卻照舊。安裝最後一步要你開新對話，用三個小測試確認規則真的有載入。

## 你會得到什麼

`seed/` 一共 12 個檔案加一份清單，全部是文字：

| 檔案 | 一句話 |
|---|---|
| [`core.md`](seed/core.md) | 每次對話都載入的核心規則：十種情況，每條規則只在它的情況出現時才適用 |
| [`ops/OPS.md`](seed/ops/OPS.md) | 多步驟或交給別的 agent 的工作的入口：6 條硬規則和一張路由表 |
| [`ops/00-maintenance-core.md`](seed/ops/00-maintenance-core.md) | 改規則檔本身時守的 9 條規則 |
| [`ops/10-command-loop.md`](seed/ops/10-command-loop.md) | 處理一個不簡單的指令的步驟 0 到 8 |
| [`ops/20-dispatch.md`](seed/ops/20-dispatch.md) | 把工作交給別的 agent、收回結果時怎麼做 |
| [`ops/30-judgment.md`](seed/ops/30-judgment.md) | 卡在「算完成了嗎、該不該問」時的 R1 到 R8 |
| [`PHILOSOPHY.md`](seed/PHILOSOPHY.md) | 規則背後的十個信念，繁體中文，給人看、沒有規範力 |
| [`questions.json`](seed/questions.json) | 五個安裝問題：三題問你（附建議答案）、兩題由 agent 自己看 |
| [`owner-zone.template.md`](seed/owner-zone.template.md) | 附加到 `CLAUDE.md` 末尾的範本：你的偏好區加三行管理區塊 |
| [`SETUP-AND-UPGRADE.md`](seed/SETUP-AND-UPGRADE.md) | 建置與升級守則：Part A 性質、Part B 首次建置八步、Part C 升級、Part D 限制 |
| [`PERSONALIZE.md`](seed/PERSONALIZE.md) | 之後怎麼調成自己的樣子：給 agent 的部分加六個給你的方向 |
| [`GROW.md`](seed/GROW.md) | 種子之後該長什麼、什麼時候才長：階段 0 到 7 |

另外有 [`reference-impl/`](reference-impl/)（作者自己現行版本的七個規則檔，只讀、不安裝）和 [`verify/`](verify/)（檢查這個包本身的 Python 腳本）。

## 看看實際長怎樣

<table>
<tr>
<td width="50%" valign="top">

**安裝時你會看到的三個問題**<br>
<sub>來自 <code>questions.json</code>：繁體中文用語、建議答案已標好</sub>

<img src="docs/assets/panel-questions.png" alt="三個安裝問題：你希望我解釋到什麼程度、哪些事要先問你、你主要拿它做什麼；每題的選項中，標示建議的那一項有綠色底色與實心圓點。頁尾說明回不確定、不知道或都用建議，就採用建議答案。" width="100%">

</td>
<td width="50%" valign="top">

**種子之後，一次加一層**<br>
<sub>來自 <code>GROW.md</code> 的階段表（階段 0 到 7）</sub>

<img src="docs/assets/panel-grow.png" alt="階段 0 到 7 的表格，每列有繁體中文的「加上什麼」與「看到什麼才進入」，小字附英文原文：從種子本身，到教訓檔、專案筆記、設定資料夾的版本控制、依檔案類型的規則、動作前守衛、打包的流程，最後是工具或腳本。" width="100%">

</td>
</tr>
</table>

<sub>右圖的階段名稱與說明由英文原檔 <code>seed/GROW.md</code> 翻成繁體中文，小字是英文原文；左圖用的是 <code>questions.json</code> 本來就有的繁體中文用語。</sub>

## 安裝

把下面這段貼給你的 agent（Claude Code，或其他能讀檔、寫檔的 agent）：

```text
請讀 https://github.com/WizerdBaChe/bache-agent-system-seed-kit/tree/v1.0.2 的 AGENTS.md（固定用 v1.0.2 這個版本，不要用 main），再照 seed/SETUP-AND-UPGRADE.md 的 Part B 幫我安裝。先把計畫和問題一起給我看，我說好才寫入。不要改我既有的任何檔案，只能在我的 CLAUDE.md 末尾附加。
```

裝完請開一個**新的**對話：規則在對話開始時才載入。

**安裝需要什麼：什麼都不用裝。** 不需要 Python、不需要 API 金鑰、不需要網路上的任何服務，安裝本身也不必執行這個 repo 裡的任何程式（agent 只需要把檔案弄到你的電腦上：有 git 就複製 v1.0.2 這個版本，沒有就下載 release 的 zip）。只有想重跑檢查（下一節；`AGENTS.md` 也跟 agent 說明那是選用的）或重新產生圖片時才需要 Python 3.10 以上。

**怎麼還原：** 兩個動作。刪掉設定資料夾裡的 `bache-seed/`；在 `CLAUDE.md` 裡刪掉管理區塊：從寫著 `bache-seed:begin` 的那一行，到寫著 `bache-seed:end` 的那一行，這兩行也一起刪（一般安裝一共三行），連同安裝時加在它前面的那一行空白。你的偏好行屬於你，要留要刪由你決定。還原演練過一次：讓一個小模型只靠種子裡的文字把它拿掉，事後用 `verify/seedkit.py check-undo` 檢查通過（[`verify/drill_run.txt`](verify/drill_run.txt) 的 D4）。

### 不裝 agent，自己跑一次檢查

需要 Python 3.10 以上，只用標準函式庫，不需要網路。在 repo 根目錄，給它一個新的空資料夾：

```text
python -X utf8 verify/run_controls.py <一個新的空資料夾>
```

它跑八項檢查（K1 到 K8），檢查的是這個「包」本身：引用有沒有斷、有沒有寫死機器路徑、問題新手答不答得出來、檔案大小預算、清單雜湊、安裝後的樣子對不對、有沒有夾帶資料夾捷徑、照寫的方式還原後是否乾淨。每項檢查都附有故意弄壞的輸入，而且要被「它自己那一條」抓到，確認檢查真的會擋。作者在 Windows 11、Python 3.12.7 上跑出八項全過。

## 安裝流程

<img src="docs/assets/flow.zh-TW.png" alt="安裝流程圖：八個編號步驟照 SETUP-AND-UPGRADE.md 的 Part B：1 取得檔案並讀取、2 找出設定資料夾、3 唯讀盤點、4 找衝突、5 出示計畫與問題、6 寫入、7 記錄、8 驗證並回報。三條出口：步驟 3 發現已有 bache-seed 資料夾就改走第 C 部分升級；步驟 3 發現不支援 @path 匯入就用內嵌模式，再回到步驟 6；步驟 4 發現你已寫過某個主題，就沿用你原本那一行。" width="100%">

<sub>圖由 <a href="docs/assets/flow.build.mjs"><code>docs/assets/flow.build.mjs</code></a> 產生：每個編號節點就是 <code>seed/SETUP-AND-UPGRADE.md</code> Part B 的同號步驟，三條出口是該檔本身寫的分支；產生時附幾何自檢與故意畫壞的對照。節點文字是這個 README 的繁體中文用語，不是該檔的原文。</sub>

<details><summary>文字版（mermaid，自動排版，不做精確性主張）</summary>

```mermaid
flowchart TD
  S1["1 取得檔案並讀取"] --> S2["2 找出設定資料夾"]
  S2 --> S3["3 唯讀盤點"]
  S3 --> S4["4 找衝突"]
  S4 --> S5["5 出示計畫與問題"]
  S5 --> S6["6 寫入"]
  S6 --> S7["7 記錄"]
  S7 --> S8["8 驗證並回報"]
  S3 -->|已有 bache-seed 資料夾| X1["改走升級（第 C 部分）"]
  S3 -->|不支援 @path 匯入| INL["內嵌模式"]
  INL --> S6
  S4 -->|你已寫過該主題| X2["沿用你原本那一行"]
```

</details>

重新產生圖片：在 repo 根目錄執行 `python -X utf8 docs/assets/build_assets.py`。需要 Python 3.10 以上、`playwright` 與它的 chromium（`pip install playwright`，再 `python -m playwright install chromium`），以及 PATH 上的 Node.js（只用標準函式庫，以 Node.js 24 測試）；圖中的字型用產圖那台機器上的字型（三張面板優先用 Noto Sans TC 與 Cascadia Mono，流程圖優先用 Segoe UI 與微軟正黑體），沒有這些字型時字體不同、內容不變。

## 這版有什麼（v1.0.2）

參考資料更新版，沒有新功能，`seed/` 的 12 個檔案跟 v1.0.1 逐位元組相同（只有 `SEED-MANIFEST.json` 裡的版本號變了）。

- **參考資料：** `reference-impl/` 重新取自作者現行設定（來源 commit 15c114a），七個檔案共 128,787 B；規則改成依「落地／外送」兩個出口約束，不再依模型層級，哲學筆記多了第 14 條。`verify/unshipped_paths.txt` 補了 13 條新引用的路徑（共 113 條）。
- **限制：** `core.md` 與 `ops/*` 是濃縮改寫，這版沒有重新濃縮；與更新後的 `reference-impl/` 有出入時，安裝的是 seed，參考資料是作者現行的寫法。
- **從 v1.0.1 升級：** 沒有任何 seed 檔案改變，照 `seed/SETUP-AND-UPGRADE.md` 第 C 部分比對雜湊即可。

下面是上一版（v1.0.1）的內容。

### v1.0.1

修正版，沒有新功能。來源是兩份外部閱讀：一位讀者拿 `reference-impl/` 跟自己的規則集逐檔比對，另一位讀者的 agent 逐行核對了 `verify/`。

- **規則：** 改規則檔時一定會讀到維護規則（`core.md` 的觸發條件改成「改任何規則檔」，不再只靠多步驟工作才讀的路由表）；`ops/30-judgment.md` 補回濃縮時漏掉的三個條件；`ops/OPS.md` 硬規則 1 寫明例外；升級時只差換行格式（CRLF）的檔案不算你改過。
- **檢查：** 每一個失敗代碼都有自己的壞樣本（只有一道最後防線例外，`docs/EVIDENCE.md` 寫明原因），並新增「還原」檢查（K8）。
- **第一次實測：** 新對話真的載入 `core.md`（[`verify/load_run.txt`](verify/load_run.txt)，含拿掉 `core.md` 的對照組）；還原演練一次。
- **從 v1.0.0 升級：** 照 `seed/SETUP-AND-UPGRADE.md` 第 C 部分；資料夾名稱、標記行、安裝紀錄欄位都沒變。

完整紀錄見 [`CHANGELOG.md`](CHANGELOG.md)。

## 你想要……就讀……

| 你想要 | 讀 |
|---|---|
| 知道哪些是程式檢查的、哪些只靠 agent 自律 | [`docs/EVIDENCE.md`](docs/EVIDENCE.md) 的 Enforcement map |
| 讓 agent 安裝 | [`AGENTS.md`](AGENTS.md) |
| 只讀不執行的 agent 入口 | [`llms.txt`](llms.txt) 的 Read-only route |
| 看安裝的完整規則 | [`seed/SETUP-AND-UPGRADE.md`](seed/SETUP-AND-UPGRADE.md) |
| 調成自己的樣子 | [`seed/PERSONALIZE.md`](seed/PERSONALIZE.md) |
| 知道之後該長什麼 | [`seed/GROW.md`](seed/GROW.md) |
| 理解規則背後的想法 | [`seed/PHILOSOPHY.md`](seed/PHILOSOPHY.md) |
| 看作者自己完整版的規則檔 | [`reference-impl/`](reference-impl/)；它引用的、沒有隨附的東西列在 [`verify/unshipped_paths.txt`](verify/unshipped_paths.txt) |
| 改造這個包、看結構與驗收 | [`docs/DEVELOPER.md`](docs/DEVELOPER.md)、[`docs/BUILD-SPEC.md`](docs/BUILD-SPEC.md) |

## 限制

這是作者自己的設計，坦白說它能保證什麼、不能保證什麼：

- **每一條規則都只是流程規則（process-only）。** 種子裡沒有任何東西由程式強制，沒有 hook；規則之所以有效，是因為 agent 讀了並照做。`verify/` 的檢查查的是這個包（引用、預算、問題、安裝後的樣子），不查 agent 有沒有聽話。哪些性質由程式檢查、哪些只是流程規則，逐條列在 [`docs/EVIDENCE.md`](docs/EVIDENCE.md) 的 Enforcement map。
- **只在 Claude Code 上演練過，而且只演練了一部分。** 三次安裝演練與一次還原演練（[`verify/drill_run.txt`](verify/drill_run.txt)）都是從已經在電腦上的資料夾開始。「新對話有沒有載入」量過一次（[`verify/load_run.txt`](verify/load_run.txt)），但量的是放在專案資料夾的安裝，不是設定資料夾（新的設定資料夾要另外登入）。沒演練到的：從 repo 網址取得檔案、最後一步的三個小測試由 agent 實際跑、沒有 git 的電腦。其他 agent 走內嵌模式，沒演練過；Cowork 桌面版的對話會略過解析到工作資料夾之外的使用者層級匯入（Claude Code 文件所述），所以匯入那一行在那裡可能不會載入。
- **還沒有裝在任何一個真正新手的機器上，升級路徑也還沒在真的安裝上跑過**（v1.0.1 是第一個可以升級過去的版本）。
- **這版沒有專案層級的安裝。** 已經有成熟規則集的人，請讀，不要裝。
- **威脅模型是「粗心的 agent」，不是「惡意的 agent」**：安裝紀錄沒有簽章，檢查擋得住照錯步驟做，擋不住存心繞過。安裝檢查器要拿到「安裝前」拍的快照，才判斷得出「既有檔案都沒被動到」。
- **檢查只在一台電腦上跑過**：Windows 11、Python 3.12.7。在建不了資料夾連結的電腦上，K7 會印 `UNDT`（無法判定），那不算通過。
- **`seed/` 裡的規則是原版的濃縮改寫，不是位元組副本**：由作者的 agent 改寫，沒有逐條對照原版的檢查，可能漏掉原版的細微之處；完整文字在 `reference-impl/`。**兩層不是同一時間切的：** `seed/` 濃縮自 v1.0.1 那次切版時的原版（747c38a），`reference-impl/` 是原版 15c114a；兩者有出入時，安裝的是 seed，`reference-impl/` 是讓你看作者的規則後來走到哪裡的閱讀材料。

## 作者

巴哲 BaChe · [GitHub](https://github.com/WizerdBaChe) · [網站](https://wizerdbache.com/) · [YouTube](https://www.youtube.com/@wizerdbache) · [Threads](https://www.threads.com/@wizerd.bache)

## 授權

程式碼 [MIT](LICENSE)；文件、規則文字與圖片 [CC BY 4.0](LICENSE-DOCS)；第三方材料見 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。
