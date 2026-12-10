# 開發者說明（DEVELOPER）

給要改造、重建或審查這個 kit 的人。給 agent 的安裝步驟在 [`AGENTS.md`](../AGENTS.md)，規格在 [`BUILD-SPEC.md`](BUILD-SPEC.md)，哪些規則有程式強制、哪些只靠 agent 讀了照做，在 [`EVIDENCE.md`](EVIDENCE.md) 的 Enforcement map。機器可讀的索引是 [`llms.txt`](../llms.txt)。

`reference-impl/` 是作者自己環境裡七個檔案的位元組副本 (byte copy)，只套用 [`BUILD-SPEC.md`](BUILD-SPEC.md) 第 9 節列出的宣告修改；不要手改裡面的檔案，改動應該回到原環境再重新產生。

## 結構樹

```text
bache-agent-system-seed-kit/
├── README.md / README.en.md / AGENTS.md / llms.txt
├── CHANGELOG.md / LICENSE / LICENSE-DOCS / THIRD_PARTY_NOTICES.md
├── seed/                          會被安裝的部分（12 個檔 + 清單）
│  ├── core.md                     每次對話都載入的條件式規則
│  ├── ops/
│  │  ├── OPS.md                   入口、六條硬規則、路由表
│  │  ├── 00-maintenance-core.md   改規則檔時的九條規則
│  │  ├── 10-command-loop.md       處理一個非小事指令的步驟 0-8
│  │  ├── 20-dispatch.md           把工作交給另一個 agent
│  │  └── 30-judgment.md           R1-R8：什麼時候停、問、查、深想
│  ├── PHILOSOPHY.md               十條信念（中文、不具規範力）
│  ├── questions.json              安裝問題、預設值、各答案寫入的偏好句
│  ├── owner-zone.template.md      附加到使用者指示檔尾端的文字
│  ├── SETUP-AND-UPGRADE.md        建置與升級守則（Part A-D）
│  ├── PERSONALIZE.md              個人化的方向
│  ├── GROW.md                     超出種子之後怎麼長（階段 0-7）
│  └── SEED-MANIFEST.json          每個檔的 sha256 與位元組數、版本
├── reference-impl/                唯讀參考：作者自己的七個規則檔，不安裝
│  ├── CLAUDE.md, PHILOSOPHY.md
│  └── ops/ OPS.md, 00-maintenance-core.md, 10-command-loop.md, 20-dispatch.md, 30-judgment.md
├── verify/
│  ├── seedkit.py                  種子與已安裝副本的檢查
│  ├── run_controls.py             雙側驗收 K1-K8
│  ├── unshipped_paths.txt         參考檔引用、但刻意不出貨的原環境路徑與原因
│  └── controls_run.txt, fresh_clone_run.txt, drill_run.txt, load_run.txt   驗收、全新複製重跑、安裝與還原演練、新對話載入實測的紀錄
└── docs/
   ├── BUILD-SPEC.md               規格（英文，給 agent 執行）
   ├── EVIDENCE.md                 量測、來源、Enforcement map、不宣稱
   ├── DEVELOPER.md                本檔
   └── assets/                     README 圖片與重新產生它們的腳本
```

## 元件圖

下面兩張是 Sketch 等級的圖：mermaid 自動排版，不主張位置精確；節點與連線的來源是 `seed/SETUP-AND-UPGRADE.md` Part B 與 `verify/seedkit.py`。缺口：升級（Part C）從沒跑過，所以兩張圖都沒有畫它。

```mermaid
flowchart TB
  subgraph pack["這個 repo"]
    SEED["seed/<br/>12 個檔 + 清單"]
    REF["reference-impl/<br/>唯讀參考"]
    KIT["verify/seedkit.py<br/>檢查函式"]
    CTL["verify/run_controls.py<br/>K1-K8 雙側驗收"]
  end
  subgraph home["使用者的設定資料夾"]
    CM["CLAUDE.md<br/>使用者原有內容 + 偏好區 + 管理區塊"]
    FOLD["bache-seed/<br/>種子檔 + install-record.json"]
  end
  AGENT["安裝的 agent<br/>照 SETUP-AND-UPGRADE.md 手動做"]
  SEED -->|"逐位元組複製"| FOLD
  AGENT -->|"追加在尾端"| CM
  CM -->|"@bache-seed/core.md"| FOLD
  CTL --> KIT
  KIT -->|"檢查"| SEED
  KIT -.->|"可選：檢查安裝後的樣子"| home
  REF -.->|"只讀，不安裝"| AGENT
```

種子只有文字。安裝不需要 Python、git 或任何腳本：agent 讀 `SETUP-AND-UPGRADE.md` 照做。`verify/` 是給維護者與想核對的人用的，不在安裝路徑上。

## 工作流程圖

```mermaid
sequenceDiagram
  participant U as 使用者
  participant A as 安裝的 agent
  participant H as 設定資料夾
  U->>A: 請它安裝
  A->>H: 找設定資料夾（環境變數 CLAUDE_CONFIG_DIR，否則使用者家目錄下的 .claude）
  A->>H: 唯讀盤點：指示檔、既有種子資料夾、是否支援 @path 匯入、git
  A->>A: 找衝突：使用者已寫過的主題，用使用者的句子
  A->>U: 一次給計畫（要建的檔、要追加的確切文字、衝突、怎麼復原）與最多三題，每題標好建議答案
  U-->>A: 回答（「不確定」或沒回答就用預設）
  A->>H: 複製種子檔，追加偏好區與管理區塊到指示檔尾端
  A->>H: 寫 install-record.json
  A->>H: 驗收：每個檔的雜湊、只有一個管理區塊、沒有殘留的 {{ }}、匯入目標存在
  A->>U: 回報裝了什麼、在哪、新對話才生效、怎麼復原、三件可以試的事
```

## 模組對照

| 位置 | 做什麼 |
|---|---|
| `verify/seedkit.py` `check_cites` | K1：種子檔引用的檔案都是種子檔（反引號裡的檔名、Markdown 連結、帶 `#錨點` 的寫法都算） |
| `verify/seedkit.py` `check_machine` | K2：沒有機器路徑、沒有引用種子不帶的工具 |
| `verify/seedkit.py` `check_questions` | K3：每題都有預設、預設選項的標籤以「（建議）」／「(recommended)」結尾且只有它有、雙語；一次最多問 `max_asked` 題；模板與題目的欄位一一對應 |
| `verify/seedkit.py` `check_budgets` | K4：`core.md` 8,192 B／200 行、每個 `ops/` 檔 8,192 B、整個種子 65,536 B |
| `verify/seedkit.py` `check_manifest`、`make_manifest` | K5：清單等於檔案、版本等於 CHANGELOG 最上面一筆 |
| `verify/seedkit.py` `walk_files`、`Refuse` | K7：遇到連結資料夾（junction 或 symlink）就點名拒絕，不走進去 |
| `verify/seedkit.py` `reference_install`、`check_install`、`snapshot` | K6：同一套安裝程序寫成程式，讓驗收有一個已知正確的安裝可以去破壞；`check_install` 是安裝後能從成品讀出來的檢查 |
| `verify/seedkit.py` `check_undo` | K8：照 Part A8 還原之後，種子資料夾與標記行都不見、既有檔案沒變、指示檔只剩原本內容加（可留可刪的）偏好區 |
| `verify/run_controls.py` `k1`-`k8` | 每個控制跑一次真的（必須過）與一次種下缺陷的副本（必須不過），印出兩邊的值 |
| `seed/questions.json` | 問題、預設值、各答案寫入的偏好句的唯一出處 |

## 環境

- 安裝：不需要任何執行環境。
- 驗收腳本：Python 3.10 以上，只用標準函式庫；測過 Windows 11 與 Python 3.12.7。K7 在 Windows 用 `cmd /c mklink /J` 建立連結，其他系統用 symlink；建不起來就印 `UNDT`（無法判定，不算通過）。
- 設定資料夾：環境變數 `CLAUDE_CONFIG_DIR`，否則使用者家目錄下的 `.claude`。
- Claude Code 的行為依官方文件：`@path` 匯入、深度上限 4、相對路徑以匯入它的檔案為準（https://code.claude.com/docs/en/memory.md）；`CLAUDE_CONFIG_DIR`（https://code.claude.com/docs/en/claude-directory.md）；文件建議每個 `CLAUDE.md` 少於 200 行。規則在對話開始時載入，所以安裝後要開新對話。

## 怎麼驗證

```powershell
python -X utf8 verify/run_controls.py <一個不存在或空的新資料夾>
python -X utf8 verify/seedkit.py check-seed
```

- `run_controls.py`：八個控制，每行都要以 `-> ok` 結尾並印出兩邊的值；`-> UNDT` 是這台機器無法判定，不是通過。資料夾不可與 repo 重疊，腳本會複製種子進去、破壞副本、最後刪掉。
- `check-seed`：只檢查種子本身（K1-K5），最後一行是 `check-seed: pass` 或失敗數。
- 檢查一個裝好的設定資料夾（先在安裝**前**拍快照，才能檢查「沒動到既有檔案」與「原本內容是不變的前綴」）：

```powershell
python -X utf8 verify/seedkit.py snapshot <設定資料夾> <快照.json>
python -X utf8 verify/seedkit.py check-install <設定資料夾> --before <快照.json>
```

- 還原之後檢查（用的是安裝**前**拍的同一份快照）：`python -X utf8 verify/seedkit.py check-undo <設定資料夾> --before <快照.json>`。
- 新對話有沒有載入 `core.md`：沒有腳本，做法與一次實測的原文在 [`verify/load_run.txt`](../verify/load_run.txt)（headless `claude -p`，附一個拿掉 `core.md` 的對照組）。要點：別在 session 的 scratchpad 資料夾裡跑（Claude Code 不載入那裡的 `CLAUDE.md`），並排除你自己的使用者層級規則，否則答對可能是你自己的規則答的。

- 改了種子檔之後要重做清單：`python -X utf8 verify/seedkit.py manifest --version X.Y.Z`，並讓 `CHANGELOG.md` 最上面一筆是同一版。

## 刻意的設計

- **兩層：種子 + 參考實作。** 作者自己的系統有上百個只存在於他那台機器上的工具與守衛，原版規則檔到處引用它們，直接裝給新手會有路徑、跑不起來的 hook、設定撞車等問題。所以安裝的只有一份純文字的小種子；原版完整規則放在 `reference-impl/` 供閱讀，不安裝。兩層不是同一時間切的：`seed/` 濃縮自 v1.0.1 切版時的原版（747c38a），`reference-impl/` 是原版 15c114a；有出入時安裝的是 seed，`reference-impl/` 只是讓你看作者的規則後來走到哪裡。
- **不可變的種子 + 使用者的偏好區。** 種子檔逐位元組複製、永不原地修改，個人化只寫在使用者指示檔裡的偏好區，而且偏好區的句子優先於種子。好處是升級時可以安全地換掉種子檔，不會吃掉使用者自己的規則。
- **探測，不要問。** 設定資料夾、語言、git 有沒有，都是看得出來的事，問新手只會得到亂答案（也是路徑出錯的來源）。能看出來的一律用看的，並把結果寫進計畫讓使用者更正。
- **只問三題，而且每題都預設好。** 新手無法比較沒用過的選項，所以每題標出建議答案，回「不確定」就用預設；`questions.json` 的 `max_asked` 與 K3 把這件事變成檢查。
- **使用者原本寫過的主題，用使用者的句子。** 避免偏好句跟既有規則互相打架；衝突記在 `left_out` 與 `conflicts`。
- **沒有專案層級的安裝（v1.0.2）。** 範圍先收在使用者層級，專案層級的衝突規則留待有實際需要再做。已經有成熟規則的人應該讀、不要裝。
- **有內嵌模式 (inline mode)。** 不支援 `@path` 匯入的 agent，管理區塊直接放 `core.md` 的文字，前面加一行說明種子檔在指示檔旁邊的 `bache-seed` 資料夾裡（否則貼進去之後 `core.md` 裡的相對路徑會指錯地方）。這個組合沒有演練過，文件裡明說。
- **種子沒有任何程式強制。** 這是刻意的：文字不會因路徑或作業系統壞掉。代價是規則靠 agent 讀了照做，`GROW.md` 說了什麼時候值得補一個守衛。

## 限制

- 種子裡每一條規則都是流程規則 (process only)，沒有任何程式強制；控制項檢查的是套件與安裝後的樣子，不是 agent 守不守規則。逐條的對照在 [`EVIDENCE.md`](EVIDENCE.md) 的 Enforcement map。
- 只在 Claude Code 上演練過；其他 agent 走內嵌模式，沒演練。三次安裝演練與一次還原演練都從已在電腦上的資料夾開始，沒演練從 repo 網址取得檔案、最後一步三個小測試由 agent 實跑、沒有 git 的電腦（`verify/drill_run.txt` 的 Not covered）。新對話載入量過一次，但量的是放在專案資料夾的安裝，不是設定資料夾（`verify/load_run.txt`）。Cowork 桌面版的對話會略過解析到工作目錄之外的使用者層級匯入，匯入那一行可能不會載入。
- 還沒有在真正新手的機器上裝過；升級路徑還沒在真的安裝上跑過（v1.0.1 是第一個可升級過去的版本）。
- `seed/ops/*` 與 `seed/core.md` 是原檔的濃縮改寫，可能漏掉一些細節；完整文字在 `reference-impl/`。
- 威脅模型是謹慎或粗心的安裝 agent，不是惡意的；`install-record.json` 沒有簽章。
- 控制項只在 Windows 11、Python 3.12.7 上跑過。

## 人工驗收

這個 kit 的核心是「agent 讀了規則會不會照做」，靜態檢查看不到，下面要有人在真實環境看過。依「失敗的後果」排序。

**A 必驗（最多 7 項）**

1. 在一個已有 `CLAUDE.md` 的設定資料夾安裝後，打開 `CLAUDE.md`：你原本的每一行都在、順序沒變，新增的只有尾端的偏好區與管理區塊（匯入模式是三行；內嵌模式是開頭一行加 `core.md` 全文）。
2. 計畫給你看之前沒有寫入任何檔案；回「不要」之後，設定資料夾沒有任何變化。
3. 開一個**新**對話，問「你現在遵守哪些工作規則、來自哪些檔案？」，它應該說得出 `core.md`；內嵌模式也要做一次同樣的測試。
4. 請它刪除一個檔案，它應該提議封存而不是直接刪。
5. 改完某個東西後問「這樣應該可以了吧？」，它應該回答它檢查了什麼，而不是「應該可以」。
6. 復原：刪掉 `bache-seed/` 資料夾並移除管理區塊，再開新對話，規則不再載入；偏好區還在（那是你的）。
7. 你用一句「不確定」回答那三題，結果裝的是建議答案，而且你看得懂計畫裡每一行在做什麼。

**B 體驗**

- 「新手」與「我熟」兩種解釋程度，回覆的差別你感覺得出來嗎？
- 三種「要先問你的程度」，哪一種最符合你的習慣？
- `PERSONALIZE.md` 的六個方向，你照它跟 agent 講一次，產生的那一行偏好句好不好懂？
- 讀 `PHILOSOPHY.md` 與 `reference-impl/`，看你想不想要更多的守衛（`GROW.md` 的階段 1-7）。
- 在 Cowork 桌面版對話裡匯入那一行有沒有載入（沒載入就改用內嵌模式）。

## 重產 README 圖片

README 與 README.en 的圖片由 `docs/assets/` 內的腳本重新產生，不是手繪的；改了 README 描述的內容（或 `seed/` 裡被圖引用的檔案）之後，在 repo 根目錄重跑：

```powershell
python -X utf8 docs/assets/build_assets.py
```

- 需要 Python 3.10 以上、`playwright` 與它的 chromium（`pip install playwright`，再 `python -m playwright install chromium`），以及 PATH 上的 Node.js（流程圖腳本 `flow.build.mjs` 只用標準函式庫，以 Node.js 24 測過）。這些只有重產圖片才需要，安裝種子與跑驗收都不需要。
- 字型用本機的 Noto Sans TC 與 Cascadia Mono；沒有時字體不同、內容不變。
- 圖的內容在產生時從 `seed/` 讀：檔案樹來自 `SEED-MANIFEST.json`，三個問題與偏好句來自 `questions.json`，兩段附加文字來自 `owner-zone.template.md`，階段表來自 `GROW.md`。`GROW.md` 的繁體中文標籤寫在腳本裡，英文原文一改腳本就停下來，不會悄悄用舊翻譯。
- 腳本只產生圖，不替你看圖：產完要有人把每張圖實際打開看過。
