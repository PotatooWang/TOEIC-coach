# TOEIC-coach | 多益個人化學習教練

A reusable AI skill for setting up and operating a personalized TOEIC Listening & Reading study system. This independent project is not endorsed by ETS.

一套可重複使用的 AI Skill：讓 AI 自動建立、使用及維護你的個人化 TOEIC 學習系統，而不必自行設計資料庫、教學流程或管理大量對話。

**[下載完整 Skill｜Download ZIP](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip)** · [SKILL.md](toeic-coach/SKILL.md)

## 功能 | Features

- 人性化初始化：優先使用平台支援的可填寫表單、選項與送出按鈕；不支援時提供一組簡短編號選項。預填合理預設，僅詢問必要偏好與儲存授權。
- 私有持久化儲存：優先驗證平台內建能力；尊重使用者選擇的 Google Drive 或其他已授權儲存，並提供耐久本地 JSON 備援。
- Quick setup: a blank 13-table database template, reusable rules, role prompts, and portable schema.
- Adaptive coaching: default 15 minutes/day, flexible baseline assessment, evidence-based plans and progress tracking.
- Vocabulary: 4,059 distinct NGSL/TSL candidate words, separate from the learner's personal records; deterministic spaced repetition.
- 七種教學與管理角色。支援且驗證完成時自動建立角色對話；否則在原始建置對話進行整合式教練服務，使用者不需手動切換角色。
- Listening and speaking with explicit voice/text handoffs; pause before the next task and wait for confirmation.
- Optional scheduling, reports, verified backup/restore, guarded updates, and strict opt-in activation.

## 快速開始 | Getting started

1. **下載完整套件 / Download the complete package:** [ZIP](https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip). 保留 `toeic-coach/` 內的 SKILL.md、references、scripts、assets 與 agents。
2. 若平台支援 Skills，匯入完整資料夾；否則請 AI 讀取完整套件並依 SKILL.md 執行。若 AI 無法自行下載或解壓，使用平台支援的上傳功能。 / Import the whole skill if supported; otherwise provide the complete package to the agent and ask it to follow SKILL.md.
3. 開始一個對話，直接複製下方符合你平台的提示詞。如果想建立 TOEIC 專案，可使用支援的平台功能；不必自行建立每個角色對話。 / Start one chat and paste the matching prompt below. A project is optional; manual role-chat creation is not required.
4. 填寫一次初始化表單（目標約 1–3 分鐘，不含診斷與必要帳號授權），確認儲存位置，完成初始能力診斷。AI 應自動建置並驗證；只有你明確同意後才正式啟用。 / Confirm one compact form, storage authorization, initial diagnostic and explicit activation after verification.

已經使用本系統的學習者應繼續原本的已驗證實例，勿重複建立或匯入他人的學習紀錄。 / Existing learners should resume their verified instance instead of creating another one.

## 平台相容性 | Platform compatibility

| 平台 / Platform | 對話模式 / Workspace | 儲存候選 / Storage candidates |
|---|---|---|
| ChatGPT | Project or integrated Coach | Private Library/Space files when supported and verified; authorized Drive / durable local fallback |
| Claude | Project or integrated Coach | Qualifying private native storage; Artifacts only if the intended runtime can safely read/write/export/restore it; otherwise authorized connected or durable local storage |
| Gemini | Gem for reusable instructions / integrated Coach | Verify any native private persistent store; authorized Google Drive or durable local fallback |
| Other AI agents / CLI | Supported workspace or integrated Coach | Verified native, connected, or durable local JSON store |

上述功能是**能力偵測與實際驗證的候選方案**，並非保證每個帳號、方案或裝置皆有對應工具。Gems、Project Knowledge、聊天記憶、暫存檔案，以及僅在 Artifact 內可用的資料，不應直接視為可靠的跨對話學習資料庫。若無可靠持久化儲存，系統維持未正式啟用，可提供診斷或待同步摘要；若排程未驗證，則採用手動學習模式。

These are capability-dependent candidates, not guaranteed integrations. No external account is required when an eligible private native store works. Unsupported features fall back honestly; no formal activation without verified persistence.

## 各平台啟動提示詞 | Copy-ready launch prompts

選擇你的平台，複製其中一個語言版本到 AI 對話即可。每段已包含公開下載連結。若平台不能直接取得套件，請先下載、上傳完整套件再送出提示詞。

Choose your platform and copy one language version into a chat. Each prompt includes the public download URL. Upload the full package manually only if the agent cannot obtain it.

### ChatGPT

```text
請使用 TOEIC-coach Skill 幫我建立或繼續個人化 TOEIC 學習系統。
公開專案：https://github.com/PotatooWang/TOEIC-coach
完整下載：https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
若已安裝，直接載入 Skill；否則下載或請我上傳完整套件並依 SKILL.md 執行。先尋找既有授權實例，不要重複建立。使用目前對話作為 Building；有支援且可驗證時使用 TOEIC 專案及自動建立角色對話，否則建置後由這裡統一擔任 Coach。優先使用經驗證的私有 Library／Space 持久化儲存，或我授權的 Google Drive／其他備援方式。用一份可點選及送出的表單完成必要設定，能自動決定的設定不要問我。保留語音／文字切換提醒。建置、診斷、驗證後徵求我正式啟用的同意；沒有實際支援的功能請明確說明，不要假裝完成。
```

```text
Use TOEIC-coach to set up or continue my personal TOEIC system.
Repository: https://github.com/PotatooWang/TOEIC-coach
Full download: https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
Use the installed skill or obtain the complete package and follow SKILL.md; ask me to upload it only if needed. Resume any verified authorized instance instead of duplicating it. Use this chat as Building, then automatically provision project role chats only if verified; otherwise keep this as integrated Coach. Prefer verified private Library/Space storage or my authorized Drive/other fallback. Use a single submit-ready onboarding form where supported and automate technical decisions. Enforce voice/text handoffs. Verify storage, roles and diagnostics, then ask for explicit activation; disclose unsupported functions.
```

### Claude

```text
請使用 TOEIC-coach Skill 建立或繼續我的 TOEIC 學習系統。
公開專案：https://github.com/PotatooWang/TOEIC-coach
完整下載：https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
若支援 Skills，載入完整套件；否則讀取完整套件的 SKILL.md、references、assets、scripts，必要時請我上傳。先確認有無既有實例。若可驗證，使用 Claude Project 與自動角色對話；否則直接讓目前對話從 Building 轉為整合 Coach。偵測私有持久化儲存；Project Knowledge 或 Artifact 不一定能供教練跨對話更新，須實測，無法安全使用就改用已授權的連接儲存或本地 JSON。用可送出的互動表單（不支援就一次簡短選項）取得必要偏好，其餘自動安排。保留語音／文字切換規則。完成建置、診斷與驗證後才請我確認正式啟用。
```

```text
Use TOEIC-coach to set up or continue my TOEIC learning system.
Repository: https://github.com/PotatooWang/TOEIC-coach
Full download: https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
Load the complete skill or follow SKILL.md with its references, assets and scripts; request upload if necessary. Reuse any verified instance. Use a Claude Project and independent role chats only if actual capabilities are verified; otherwise this Building chat becomes integrated Coach. Qualify private persistent storage; Project Knowledge or Artifacts are not necessarily writable from normal chats. Use an authorized connected or durable local JSON fallback if needed. Present one interactive submit-ready form or concise choices; automate technical setup. Enforce voice/text transitions; verify setup and diagnostics, then ask for explicit activation.
```

### Gemini

```text
請使用 TOEIC-coach 建立或繼續我的個人化 TOEIC 學習系統。
公開專案：https://github.com/PotatooWang/TOEIC-coach
完整下載：https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
先取得完整套件並讀取 SKILL.md 和所需 references、assets、scripts；如無法下載或解壓，請我上傳完整套件。先確認既有授權實例。若可用 Gem，可用它保存共用指令，但不要假設能自動建立角色對話或更新 Gem 知識資料。以目前對話建置，必要時轉為單一對話多角色 Coach。優先實測私有原生持久化儲存；若不符合契約，選擇我授權的 Google Drive 或其他耐久儲存，沒有就如實提供手動備援。使用可點選送出的表單；不支援時一次提供簡短選項。保留語音／文字切換規則。完成驗證、初始診斷後才向我取得正式啟用同意。
```

```text
Use TOEIC-coach to set up or continue my personal TOEIC system.
Repository: https://github.com/PotatooWang/TOEIC-coach
Full download: https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
Obtain the complete package and follow SKILL.md, references, assets and scripts; ask me to upload if necessary. Find any existing verified instance first. Use a Gem for shared instructions if supported, but do not assume it can manage chats or update knowledge as a database. Use this chat as Building, then integrated Coach unless independent roles are verified. Qualify private native storage first; otherwise use authorized Drive or other durable storage, or clearly labeled manual fallback. Use an interactive submit-ready form or one compact set of choices. Preserve voice/text pauses and wait for explicit activation after verification and diagnosis.
```

### Other agents / CLI

```text
請使用 TOEIC-coach 建置或繼續我的 TOEIC 系統：https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
取得完整套件並依 SKILL.md 執行；先尋找既有實例、偵測工具、確認私有儲存授權，優先驗證平台原生儲存，否則使用已授權的連接儲存或耐久本地 JSON。以這個對話為入口，自動決定多對話／單一對話多角色；用一份互動式表單或簡短選項取得必要偏好。遵守語音／文字切換、資料驗證和正式啟用限制，不宣稱不支援的功能已完成。
```

```text
Use TOEIC-coach to set up or continue my TOEIC system: https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
Obtain the entire package and follow SKILL.md. Discover verified existing instances and actual capabilities; prefer qualified private native storage, then authorized connected storage or durable local JSON. Use this conversation as the entry point, choose split/integrated roles automatically and use one interactive form or compact choices. Honor voice/text handoffs, integrity tests and explicit activation. Do not claim unsupported features work.
```

### Resume any platform

```text
繼續我的 TOEIC 學習系統。尋找並驗證原本授權的私有 TOEIC Manifest / 資料庫；讀取最新規範及狀態，接續未完成的學習。不要重複建置或要求我選角色。若資料無法安全取得，告訴我如何恢復，不要捏造進度。
```

## 檔案結構 | Repository structure

- [`toeic-coach/SKILL.md`](toeic-coach/SKILL.md): entry point.
- [`references/onboarding.md`](toeic-coach/references/onboarding.md): native form, defaults, minimal-input fallback.
- [`references/platform-adapters.md`](toeic-coach/references/platform-adapters.md): storage qualification, platform adaptation, guarded writes and conversation routing.
- [`references/launch-prompts.md`](toeic-coach/references/launch-prompts.md): reusable bilingual launch prompts.
- [Other references](toeic-coach/references/): deployment, coaching, data contract, roles, scheduling and attribution.
- [Assets](toeic-coach/assets/): blank 13-table template, portable schema, licensed vocabulary catalog and icon.
- [Scripts](toeic-coach/scripts/): local JSON and SRS helpers using the Python 3 standard library.

## 測試與隱私 | Validation and privacy

- Validated: skill format and internal links, bundled database schema and catalog, guarded local writes, stale-version rejection, idempotent retry, typed activation gates, spaced repetition, and isolated local backup/restore.
- Simulated: native-file-store qualification, interactive/text onboarding, no-cross-chat integrated operation, and safe behavior when persistence or scheduling is unavailable.
- Requires real platform verification: end-to-end Library/Space, Claude and Gemini persistence, live Google Drive provisioning, voice interface behavior, and scheduled runtime access.

No personal learner records, credentials or private Drive links are included. New instances start with disabled activation gates and blank personal learning data. Never commit a live learner database, manifest, reports or backups to this public repository. 不得將個人資料上傳到公開 GitHub。

## Attribution and licensing

The bundled vocabulary data derives from the New General Service List (NGSL) and TOEIC Service List (TSL). Preserve the attribution and CC BY-SA 4.0 notice for the vocabulary data: [catalog-license.md](toeic-coach/references/catalog-license.md). No official exam questions or recordings are included. A separate general license for the non-catalog skill files has not yet been selected.
