# TOEIC-coach

**Personalized TOEIC learning coach**  
**多益個人化學習教練**

Build a personal TOEIC Listening & Reading learning system with AI, without designing databases or managing multiple conversations yourself.  
透過 AI 建立個人化 TOEIC 聽力與閱讀學習系統，不必自行設計資料庫或管理多個對話。

Start with 4,059 core candidates and expand to 5,620 distinct candidates with the two included optional packs.  
預設使用 4,059 個核心候選單字，啟用兩個內建擴充包後可增加至 5,620 個不重複候選單字。

**[Download the complete Skill (ZIP)](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip)**  
**[下載完整 Skill（ZIP）](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip)**

## Quick launch

**快速啟動**

Choose your platform and copy its prompt into a chat.  
選擇你的 AI 平台，將對應的提示詞複製到對話中。

[ChatGPT](#chatgpt) · [Claude](#claude) · [Gemini](#gemini) · [Other AI agents](#other-ai-agents--cli)

If you prefer to copy only one language, see the [English and Chinese versions](toeic-coach/references/launch-prompts.md).  
若偏好純英文或純中文版，可查看[單一語言提示詞](toeic-coach/references/launch-prompts.md)。

### ChatGPT

```text
Use TOEIC-coach to build or continue my personal TOEIC learning system.
請使用 TOEIC-coach 建立或繼續我的個人化 TOEIC 學習系統。

Repository:
公開專案：
https://github.com/PotatooWang/TOEIC-coach
Download ZIP:
完整下載：
https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip

Load the installed Skill or obtain the complete package and follow SKILL.md.
載入已安裝的 Skill，或取得完整套件並依 SKILL.md 執行。

Ask me to upload the package only if necessary.
必要時才請我上傳套件。

Find and resume any existing authorized installation; do not duplicate it.
先尋找並接續原有授權實例，不要重複建置。

Use this chat for setup and create role chats only if verified.
以目前對話進行建置，僅在驗證支援時建立角色對話。

Otherwise, continue here as the integrated Coach after setup.
否則建置後由目前對話擔任整合教練。

Use a TOEIC Project when supported and useful; prefer verified private Library or Space storage, otherwise use my authorized Google Drive or another eligible durable store.
若支援且適合，使用 TOEIC 專案；優先驗證私有 Library 或 Space 儲存，否則使用我授權的 Google Drive 或其他合格的持久化儲存。

Use one submit-ready form, or brief choices if forms are unavailable.
優先使用一份可填寫及送出的表單；不支援時一次提供簡短選項。

Automate technical decisions.
技術設定由 AI 自動決定。

Enforce voice/text handoffs and verify storage and setup.
遵守語音與文字模式切換規則，並驗證儲存及建置結果。

Complete the initial diagnostic before asking for explicit activation.
完成初始診斷後，再徵求我正式啟用的同意。

Disclose unsupported capabilities; do not claim that unverified operations are complete.
如實說明不支援的功能，不得宣稱未驗證的操作已完成。
```

### Claude

```text
Use TOEIC-coach to build or continue my personal TOEIC learning system.
請使用 TOEIC-coach 建立或繼續我的個人化 TOEIC 學習系統。

Repository:
公開專案：
https://github.com/PotatooWang/TOEIC-coach
Download ZIP:
完整下載：
https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip

Load the installed Skill or obtain the complete package and follow SKILL.md.
載入已安裝的 Skill，或取得完整套件並依 SKILL.md 執行。

Ask me to upload the package only if necessary.
必要時才請我上傳套件。

Find and resume any existing authorized installation; do not duplicate it.
先尋找並接續原有授權實例，不要重複建置。

Use this chat for setup and create role chats only if verified.
以目前對話進行建置，僅在驗證支援時建立角色對話。

Otherwise, continue here as the integrated Coach after setup.
否則建置後由目前對話擔任整合教練。

Use a Claude Project when supported; verify whether private native storage can be safely accessed, updated, backed up and restored by the coach.
若支援，使用 Claude 專案；先驗證教練能否安全存取、更新、備份及還原平台內建私有儲存。

Do not assume Projects or Artifacts provide a writable shared database; fall back to an authorized connected or durable local JSON store if needed.
不可假設專案知識或 Artifacts 是可寫入的共用資料庫；必要時改用已授權的連接儲存或耐久本地 JSON。

Use one submit-ready form, or brief choices if forms are unavailable.
優先使用一份可填寫及送出的表單；不支援時一次提供簡短選項。

Automate technical decisions.
技術設定由 AI 自動決定。

Enforce voice/text handoffs and verify storage and setup.
遵守語音與文字模式切換規則，並驗證儲存及建置結果。

Complete the initial diagnostic before asking for explicit activation.
完成初始診斷後，再徵求我正式啟用的同意。

Disclose unsupported capabilities; do not claim that unverified operations are complete.
如實說明不支援的功能，不得宣稱未驗證的操作已完成。
```

### Gemini

```text
Use TOEIC-coach to build or continue my personal TOEIC learning system.
請使用 TOEIC-coach 建立或繼續我的個人化 TOEIC 學習系統。

Repository:
公開專案：
https://github.com/PotatooWang/TOEIC-coach
Download ZIP:
完整下載：
https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip

Load the installed Skill or obtain the complete package and follow SKILL.md.
載入已安裝的 Skill，或取得完整套件並依 SKILL.md 執行。

Ask me to upload the package only if necessary.
必要時才請我上傳套件。

Find and resume any existing authorized installation; do not duplicate it.
先尋找並接續原有授權實例，不要重複建置。

Use this chat for setup and create role chats only if verified.
以目前對話進行建置，僅在驗證支援時建立角色對話。

Otherwise, continue here as the integrated Coach after setup.
否則建置後由目前對話擔任整合教練。

Use a Gem for shared instructions if supported, but do not assume it can automatically manage chats or update a shared database.
若支援，可使用 Gem 保存共用指令，但不可假設它能自動管理對話或更新共用資料庫。

Qualify private native persistence first; otherwise use my authorized Google Drive or another durable store, with an honest manual fallback if none qualifies.
優先驗證私有原生持久化儲存；否則使用我授權的 Google Drive 或其他耐久儲存，沒有合格方案時如實提供手動備援。

Use one submit-ready form, or brief choices if forms are unavailable.
優先使用一份可填寫及送出的表單；不支援時一次提供簡短選項。

Automate technical decisions.
技術設定由 AI 自動決定。

Enforce voice/text handoffs and verify storage and setup.
遵守語音與文字模式切換規則，並驗證儲存及建置結果。

Complete the initial diagnostic before asking for explicit activation.
完成初始診斷後，再徵求我正式啟用的同意。

Disclose unsupported capabilities; do not claim that unverified operations are complete.
如實說明不支援的功能，不得宣稱未驗證的操作已完成。
```

### Other AI agents / CLI

**其他 AI 助理／命令列工具**

```text
Use TOEIC-coach to build or continue my personal TOEIC learning system.
請使用 TOEIC-coach 建立或繼續我的個人化 TOEIC 學習系統。

Repository:
公開專案：
https://github.com/PotatooWang/TOEIC-coach
Download ZIP:
完整下載：
https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip

Load the installed Skill or obtain the complete package and follow SKILL.md.
載入已安裝的 Skill，或取得完整套件並依 SKILL.md 執行。

Ask me to upload the package only if necessary.
必要時才請我上傳套件。

Find and resume any existing authorized installation; do not duplicate it.
先尋找並接續原有授權實例，不要重複建置。

Use this chat for setup and create role chats only if verified.
以目前對話進行建置，僅在驗證支援時建立角色對話。

Otherwise, continue here as the integrated Coach after setup.
否則建置後由目前對話擔任整合教練。

Prefer a verified private native store, then authorized connected storage or durable local JSON; use the same logical data contract.
優先使用已驗證的私有平台原生儲存，其次為已授權的連接儲存或耐久本地 JSON，並沿用相同資料契約。

Use one submit-ready form, or brief choices if forms are unavailable.
優先使用一份可填寫及送出的表單；不支援時一次提供簡短選項。

Automate technical decisions.
技術設定由 AI 自動決定。

Enforce voice/text handoffs and verify storage and setup.
遵守語音與文字模式切換規則，並驗證儲存及建置結果。

Complete the initial diagnostic before asking for explicit activation.
完成初始診斷後，再徵求我正式啟用的同意。

Disclose unsupported capabilities; do not claim that unverified operations are complete.
如實說明不支援的功能，不得宣稱未驗證的操作已完成。
```

### Resume an existing installation

**接續既有學習系統**

```text
Continue my existing TOEIC learning system.
繼續我的 TOEIC 學習系統。

Find and verify my authorized private TOEIC manifest and database.
尋找並驗證我原本授權的私有 TOEIC Manifest 與資料庫。

Read the latest rules and learning state, and resume unfinished work without rebuilding or asking me to choose a role.
讀取最新規範與學習狀態，接續未完成的學習，不要重新建置或要求我選擇角色。

If the data cannot be safely accessed, explain how to recover it; never fabricate progress.
若無法安全取得資料，請告訴我如何恢復，不得捏造學習進度。
```

## Getting started

**使用方式**

1. If the AI platform supports Skills, import the complete `toeic-coach/` folder.  
   若 AI 平台支援 Skills，請匯入完整的 `toeic-coach/` 資料夾。
2. Otherwise, give the AI the complete package and ask it to follow [SKILL.md](toeic-coach/SKILL.md).  
   否則將完整套件交給 AI，請它依照 [SKILL.md](toeic-coach/SKILL.md) 執行。
3. If the AI cannot download or extract the package, [download the ZIP](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip) and upload it through the supported interface.  
   如果 AI 無法下載或解壓，請[下載 ZIP](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip)，再透過平台支援的介面上傳。
4. Submit one compact onboarding form (aim: 1–3 minutes, excluding account authorization and the initial diagnostic).  
   填寫並送出一份簡短初始化表單（目標 1–3 分鐘，不含帳號授權與初始能力診斷）。
5. Let the AI build and verify the system, then explicitly confirm formal activation.  
   讓 AI 自動建置及驗證系統，最後明確確認正式啟用。

A project is optional; you do not need to manually create role conversations or choose which role to use.  
專案並非必要；你不必手動建立各角色對話，也不必選擇要使用哪個角色。

## Core features

**核心功能**

- **Low-friction onboarding:** one interactive form with recommended defaults, or concise numbered choices if forms are unavailable.  
  **低門檻初始化：** 使用一份具推薦預設值的互動表單；不支援表單時改用簡短編號選項。

- **Private persistent storage:** prefer verified platform-native storage; support authorized connected storage and durable local JSON.  
  **私有持久化儲存：** 優先使用已驗證的平台內建儲存，並支援已授權的連接儲存與耐久本地 JSON。

- **Ready-to-use database:** a blank 13-table template, reusable system rules, role prompts and portable schema.  
  **即用資料庫：** 內附 13 張空白表格、可重複利用的系統規範、角色指令及可攜式資料結構。

- **Adaptive coaching:** default 15 minutes per day, flexible baseline assessment and evidence-based progress tracking.  
  **適性教學：** 預設每日 15 分鐘，提供彈性初始診斷及以實際證據為基礎的進度追蹤。

- **Vocabulary:** 4,059 NGSL/TSL core candidates, optional BSL/NAWL packs and private custom lists, with deterministic spaced repetition.  
  **單字學習：** 內附 4,059 個 NGSL／TSL 核心候選單字、選用 BSL／NAWL 擴充包與私人自訂字庫，採用固定規則的間隔複習。

- **Seven roles:** verified separate conversations when available, or automatic routing in one integrated Coach conversation.  
  **七種角色：** 支援且驗證成功時使用獨立對話，否則在同一個整合教練對話中自動分流。

- **Voice/text handoffs:** pause and wait for confirmation before switching between listening, speaking and text exercises.  
  **語音／文字切換：** 切換聽力、口說及文字練習前，先提醒並等待使用者確認。

- **Optional automation:** daily scheduling, reports, guarded updates, verified backups and strict opt-in activation.  
  **選用自動化：** 每日排程、學習報告、受保護的資料更新、備份驗證及明確授權啟用。

## Vocabulary expansion

**單字庫擴充**

The complete Skill already includes the core vocabulary and both optional licensed packs; no separate vocabulary download is required.  
完整 Skill 已內含核心字庫及兩個公開授權的選用擴充包，不需要另外下載單字庫。

| Enabled vocabulary<br>啟用字庫 | Source entries<br>來源筆數 | New distinct candidates<br>新增不重複候選字 | Total<br>總數 |
|---|---:|---:|---:|
| Core NGSL + TSL<br>核心字庫 | 4,059 | — | 4,059 |
| Core + BSL<br>職場商業 | 1,744 BSL | 1,169 | 5,228 |
| Core + NAWL<br>學術英文 | 957 NAWL | 728 | 4,787 |
| Core + both<br>全部內建 | 2,701 optional | 1,561 | **5,620** |

BSL 1.2 serves workplace and business English, while NAWL 1.2 serves academic and advanced reading.  
BSL 1.2 適用於職場商業英文；NAWL 1.2 則適用於學術及進階閱讀。

The official BSL statistics CSV contains 1,744 distinct entries; NAWL 1.2 contains 957 entries.  
官方 BSL 統計 CSV 實際有 1,744 個不重複詞條；NAWL 1.2 則有 957 個詞條。

The AI recommends packs when needed, asks for your approval, and verifies and deduplicates candidates before enabling them.  
AI 會視需求推薦擴充包，在取得你的同意後完成驗證、去重及啟用。

You can also privately import your own word list or learn new words and collocations encountered during lessons.  
你也可以私下匯入自己的單字表，或持續收錄課程中實際遇到的生字及搭配詞。

Expansion does not increase your daily study workload or reset learning history, review intervals, or the original 13-table database.  
擴充字庫不會增加你的每日學習負擔，也不會重設學習歷史、複習間隔或原有 13 張資料表。

Candidate counts are not mastered vocabulary counts or a TOEIC score guarantee.  
候選字庫數量不代表已掌握單字數，也不保證特定 TOEIC 成績。

See [vocabulary-expansion.md](toeic-coach/references/vocabulary-expansion.md) for the detailed workflow.  
完整擴充機制請見 [vocabulary-expansion.md](toeic-coach/references/vocabulary-expansion.md)。

## Platform compatibility

**平台相容性**

### ChatGPT

Projects or an integrated Coach; verified private Library/Space files, authorized Drive, or a durable fallback.  
專案或整合教練；使用已驗證的私有 Library／Space 檔案、授權的 Drive 或耐久備援儲存。

### Claude

Projects or an integrated Coach; private native storage only when verified, including Artifacts if the coaching runtime can safely access, update, back up and restore the state.  
專案或整合教練；只有在驗證成功時才使用私有原生儲存，包括教練能安全存取、更新、備份及還原狀態的 Artifacts。

### Gemini

Gems may share reusable instructions; verify native private persistence or use authorized Drive or a durable fallback.  
Gems 可提供共用指令；先驗證原生私有持久化能力，或使用已授權的 Drive 或耐久備援儲存。

### Other AI agents / CLI

A supported workspace or integrated Coach with verified native, connected or durable local JSON storage.  
其他 AI 助理／命令列工具可使用支援的工作空間或整合教練，並採用已驗證的原生、連接或耐久本地 JSON 儲存。

These are capability-dependent candidates, not guaranteed integrations for every account, plan or device.  
上述皆為依實際能力而定的候選方案，不保證每個帳號、方案或裝置都有相應工具。

Chat memory, temporary files, Gems and project knowledge are not automatically reliable writable databases.  
聊天記憶、暫存檔案、Gems 與專案知識並不等同於可靠且可寫入的資料庫。

No external account is necessary when a qualifying private native store is available.  
若平台內建私有儲存符合要求，就不必額外連接外部帳號。

Without verified persistence, formal activation remains disabled; without verified scheduling, use manual study mode.  
若持久化儲存尚未驗證，系統不會正式啟用；若排程尚未驗證，則採用手動學習模式。

## Repository structure

**檔案結構**

- [SKILL.md](toeic-coach/SKILL.md) — main entry point.  
  Skill 主入口與核心指令。

- [onboarding.md](toeic-coach/references/onboarding.md) — interactive form, defaults and fallback.  
  初始化表單、預設值及選項式備援。

- [platform-adapters.md](toeic-coach/references/platform-adapters.md) — verified storage and conversation routing.  
  平台儲存能力驗證與對話自動分流。

- [launch-prompts.md](toeic-coach/references/launch-prompts.md) — separate English and Chinese prompts.  
  個別的英文與中文啟動提示詞。

- [vocabulary-expansion.md](toeic-coach/references/vocabulary-expansion.md) — opt-in vocabulary packs, private custom import and deduplication.  
  選用單字擴充包、私人自訂匯入及去重規範。

- [Optional catalogs](toeic-coach/assets/optional_catalogs/) — licensed BSL and NAWL data, disabled by default.  
  預設不啟用的公開授權 BSL 與 NAWL 字庫資料。

- [catalog_packs.py](toeic-coach/scripts/catalog_packs.py) — deterministic pack validation, custom import and candidate selection.  
  字庫驗證、私人自訂匯入及候選單字選取工具。

- [References](toeic-coach/references/) — deployment, coaching, data contract, roles and automation.  
  系統建置、教學、資料契約、角色與自動化規範。

- [Assets](toeic-coach/assets/) — database template, schema, vocabulary catalog and icon.  
  資料庫模板、資料結構、單字庫與圖示。

- [Scripts](toeic-coach/scripts/) — Python standard-library local storage and spaced-repetition helpers.  
  使用 Python 標準函式庫的本地儲存與間隔複習工具。

- [Agents](toeic-coach/agents/) — skill interface metadata.  
  Skill 介面設定。

## Validation and privacy

**測試與隱私**

- **Validated locally:** skill format and links, 13-table schema, vocabulary catalog, guarded writes, stale-version rejection, duplicate prevention, typed activation gates, spaced repetition and isolated backup/restore.  
  **已完成本機驗證：** Skill 格式及連結、13 張表格結構、單字庫、受保護寫入、過期版本拒絕、重複防護、具型別的啟用閘門、間隔複習與隔離備份還原。

- **Vocabulary packs validated locally:** pinned official source reproduction, deduplicated counts, private CSV validation, repeated-import protection and unchanged core records.  
  **已完成字庫本機驗證：** 固定官方來源重現、去重筆數、私人 CSV 驗證、重複匯入防護及核心紀錄保持不變。

- **Simulated:** native-file-store qualification, interactive/text onboarding, integrated roles, missing-persistence or scheduling scenarios, and optional vocabulary expansion.  
  **已完成情境模擬：** 原生檔案儲存資格驗證、互動／文字初始化、整合角色、缺少持久化儲存或排程的情境，以及選用單字庫擴充。

- **Requires live verification:** end-to-end Library/Space, Claude and Gemini persistence, Google Drive provisioning, actual remote pack activation, voice interface behavior and scheduled runtime access.  
  **仍須實機驗證：** Library／Space、Claude、Gemini 的端對端持久化儲存、Google Drive 建置、雲端擴充字庫啟用、語音介面行為及排程執行環境存取。

- No personal learner records, credentials or private Drive links are included.  
  套件不含個人學習紀錄、帳號憑證或私人 Drive 連結。

- Never upload a live learner database, manifest, report or backup to this public repository.  
  請勿將真實學習資料庫、Manifest、報告或備份上傳至此公開 GitHub 專案。

## Attribution and licensing

**來源與授權**

The core catalog derives from the New General Service List (NGSL) and TOEIC Service List (TSL).  
核心字庫來源為 New General Service List（NGSL）及 TOEIC Service List（TSL）。

The optional catalogs derive from the Business Service List (BSL) and New Academic Word List (NAWL).  
選用字庫來源為 Business Service List（BSL）及 New Academic Word List（NAWL）。

Preserve the CC BY-SA 4.0 notice for vocabulary data; see [catalog-license.md](toeic-coach/references/catalog-license.md).  
請保留單字資料的 CC BY-SA 4.0 授權聲明；詳見 [catalog-license.md](toeic-coach/references/catalog-license.md)。

No official exam questions or recordings are included, and a general license for non-catalog skill files has not yet been selected.  
本套件不含正式考題或錄音，非單字庫 Skill 檔案的一般授權條款尚未選定。

This is an independent project and is not endorsed by ETS.  
本專案為獨立開發，未獲 ETS 背書。
