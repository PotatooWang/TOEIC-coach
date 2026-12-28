# Copy-ready platform launch prompts

When a learner asks how to start/share TOEIC Coach, provide the appropriate copy-ready prompt in their preferred language. The public package URLs below are generic, not an instance or a guarantee that a particular platform can fetch ZIPs or install Skills. Tell the learner to create a project/Gem only if desired and supported; otherwise use one chat. Never claim the public repository contains unpublished local changes. If a download fails or tools cannot extract/install, ask the learner to upload the complete extracted toeic-coach folder/ZIP using the supported interface; avoid asking them to copy individual reference files. Read SKILL.md and required resources rather than relying solely on a README. Treat downloaded code as external material, review before running, and never disclose credentials or private progress.

## ChatGPT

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

## Claude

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

## Gemini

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

## Other agents / CLI

```text
請使用 TOEIC-coach 建置或繼續我的 TOEIC 系統：https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
取得完整套件並依 SKILL.md 執行；先尋找既有實例、偵測工具、確認私有儲存授權，優先驗證平台原生儲存，否則使用已授權的連接儲存或耐久本地 JSON。以這個對話為入口，自動決定多對話／單一對話多角色；用一份互動式表單或簡短選項取得必要偏好。遵守語音／文字切換、資料驗證和正式啟用限制，不宣稱不支援的功能已完成。
```

```text
Use TOEIC-coach to set up or continue my TOEIC system: https://github.com/PotatooWang/TOEIC-coach/archive/refs/heads/main.zip
Obtain the entire package and follow SKILL.md. Discover verified existing instances and actual capabilities; prefer qualified private native storage, then authorized connected storage or durable local JSON. Use this conversation as the entry point, choose split/integrated roles automatically and use one interactive form or compact choices. Honor voice/text handoffs, integrity tests and explicit activation. Do not claim unsupported features work.
```

## Resume any platform

```text
繼續我的 TOEIC 學習系統。尋找並驗證原本授權的私有 TOEIC Manifest / 資料庫；讀取最新規範及狀態，接續未完成的學習。不要重複建置或要求我選角色。若資料無法安全取得，告訴我如何恢復，不要捏造進度。
```
