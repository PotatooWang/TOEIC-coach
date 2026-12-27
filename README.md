# TOEIC-coach | 多益個人化學習教練

A reusable AI skill for building and operating a personalized TOEIC Listening & Reading study system. This project is independent and is not endorsed by ETS.

一套可重複使用的 AI Skill，協助學習者快速建置、使用及維護自己的多益個人化學習系統。

## 功能 | Features

- 快速建置：13 張工作表的空白資料庫模板、系統規範、角色指令與本地 JSON 備用儲存方案。
- Adaptive coaching: default 15 minutes/day, a flexible initial diagnostic, evidence-based plans and progress tracking.
- Vocabulary: 4,059 distinct candidate words from NGSL and TSL, separate from each learner's personal records, plus a deterministic spaced-repetition script.
- 七個教學與管理角色，自動依需求分流；依平台能力使用獨立對話或整合式教練。
- Listening and speaking with explicit audio/text handoffs; wait for confirmation before presenting the next modality-specific task.
- Optional daily scheduling, reports, backup, restore and strict opt-in activation gates.

## 使用方式 | Getting started

1. Download the entire [`toeic-coach/`](toeic-coach/) folder, including its references, scripts and assets, not only SKILL.md.
2. Import/install the folder using your AI platform's supported skill mechanism. Where skill import is unavailable, provide the complete folder to the agent and ask it to follow SKILL.md, subject to platform capability.
3. Start one setup conversation (optionally in a TOEIC project) and ask: **「使用 toeic-coach Skill，幫我建立專屬的多益學習系統。」** / “Use the toeic-coach skill to set up my personalized TOEIC study system.”
4. Confirm the onboarding form, authorized storage and initial diagnostic. Activate only after verification and your explicit approval.

For existing learners, resume the verified instance instead of creating another one. Never import another learner's progress.

## Repository structure

- [`toeic-coach/SKILL.md`](toeic-coach/SKILL.md): entry point.
- [`toeic-coach/references/`](toeic-coach/references/): deployment, coaching, data contract, roles, scheduling and attribution.
- [`toeic-coach/assets/`](toeic-coach/assets/): blank 13-tab database template, portable schema, publicly licensed candidate catalog and icon.
- [`toeic-coach/scripts/`](toeic-coach/scripts/): local database and vocabulary review helpers using Python 3 standard library.

## Compatibility and privacy

Google Drive is preferred when authorized native Docs/Sheets tools are available; a durable local JSON fallback is provided. Separate chat creation, voice, email, scheduling and native spreadsheet import depend on platform capabilities and authorization. The bundled spreadsheet formulas, local storage, spaced repetition, activation guards and isolated backup/restore were tested. Live Google Drive provisioning, voice interface behavior and schedule execution require platform-specific verification.

No personal learner records, credentials or private Drive links are included. New instances start with disabled activation gates and blank personal data. Never commit a live learner database, manifest, reports or backups to this public repository.

## Attribution and licensing

The bundled vocabulary data derives from the New General Service List (NGSL) and TOEIC Service List (TSL). Preserve the attribution and CC BY-SA 4.0 notice for the vocabulary data: [catalog-license.md](toeic-coach/references/catalog-license.md). No official exam questions or recordings are included. A separate general license for the non-catalog skill files has not yet been selected.
