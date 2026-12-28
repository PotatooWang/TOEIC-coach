# SystemRules and data contract

## Authority and tables
Use the approved manifest to locate current docs/database. Profile owns preferences, State owns mutable state, evidence tables own observed data. Docs describe strategy but do not override current known progress/scores. Exact headers and seeds are in assets/schema.json. Retain all 13 logical tables and row-1 headers; append compatible fields only after versioned migration. Dashboard derived, not write source. Read exact tab names and bounded ranges, paginate; never load entire personal history. Use header/key-derived lookups, not hardcoded offsets. Stable Profile/State key order: append keys, do not sort.

| Table | Key | Purpose |
|---|---|---|
| Dashboard | derived | progress and skills; no evidence entry |
| Profile | key | mutable learner preferences and account boundaries |
| State | key | current targets, streak, date, version, gates |
| DailyPlan | plan_id | planned task, local date, target minutes, status, session link |
| StudyLog | session_id | actual duration minutes or null, topic, counts, first correct/total, summary, partial/completed |
| Vocabulary | word_id | personal lemma+POS, meaning/definition/example/collocation, provenance, SRS |
| ReviewLog | review_id | one review per word/session, rating, correctness, previous/new interval |
| ErrorLog | error_id | real item/answer, error type, explanation, open/resolved, next review |
| SkillTree | skill_id SK1..SK8 | level 0–10 or pending, valid evidence count, correct rate 0..1/null, updated date, notes |
| Assessment | assessment_id | diagnostic/practice/mock/official, source, scores only where valid, actual evidence in notes |
| Resources | resource_id | lawful source provenance/status/URL |
| SystemLog | event_id | maintenance, audit, tests, started/verified/failed/uncertain, details |
| VocabularyCatalog | word_id | public candidate lemma/source/version/rank/frequency/SFI; no learned words |

Catalog IDs NGSL/TSL are distinct from personal vocabulary IDs. VocabularyCatalog remains exactly the original 4,059 core candidate rows (core schema 1.0.0). Optional BSL/NAWL/custom packs live in separately versioned private files/records registered in the manifest; read vocabulary-expansion.md for the deduplicated view, IDs and provenance. Do not add optional rows to the core table, change core count checks, or bulk copy candidate rows into Vocabulary or ReviewLog. Normalize lemma lower-case + unambiguous part of speech. Preserve provenance. Dates local YYYY-MM-DD; native spreadsheet date columns must store actual date values/serials displayed yyyy-mm-dd (especially Vocabulary.next_review), not lexical text; JSON stores ISO dates. Timestamps ISO 8601 with actual timezone. Blank numeric means unknown not zero. Use numeric counts/percent and typed booleans, not strings. Fail closed if typed gates cannot be verified. Avoid spreadsheet formula injection: user responses are literal values, never formulas.

## IDs and write protocol
Session ID = UUID/date + unique suffix; resume same ID. Plan ID uses instance/date/topic/task slot. Review ID ties session + normalized word; error ID ties session + original item; assessment ID stable. Prefix INITIAL-ASSESSMENT- on initial diagnostic sessions for exclusion from formal metrics. SystemLog IDs stable by task/period. Summary/notes: actual item ID, primary skill, preselected difficulty, first response, score, source, actual timing/audio when known, independent/unaided vs coached.

1. Read exact headers, current key and values before write. Batch where supported. Never blind append. Retry same ID: compare existing records, safely update partial or skip verified result. Duplicates/conflicts: stop and preserve; merge only demonstrably nonconflicting fields.
2. One writer per instance at a time for each mutation batch. Use provider revision/conditional replacement or verified exclusive serialized writes; local hash alone is not a cloud write guard. Sheets and file-backed stores are not automatically transactional; do not claim distributed locking. Where exclusivity cannot be established, stop on uncertainty and save pending records. Ambiguous result: re-read by ID, no blind resend.
3. Save partial checkpoints with only observed evidence; complete after actual completion. Write affected tables/State, read back IDs/values/status, then say saved.
4. On failure provide copyable pending record with same IDs, evidence and what failed; retry idempotently only after reading existing data. No assumption another chat sees unsynced context.

## Metrics
DailyPlan planned/partial/completed/skipped. StudyLog partial/completed; initial diagnostic IDs excluded from ordinary formal metrics. Vocabulary learning/review/mastered; ErrorLog open/resolved. SystemLog started/verified/failed/uncertain with details. Formal completion day: at least one actually completed ordinary task with matching evidence, once per local date. Initial diagnosis, scheduling, admin/test never count. Derive streak/longest from actual dates; today still in progress is not automatically missed. Unknown is not failure.

Dashboard shows latest known official score/target (blank if missing), target gap if both known, personal vocab counts/mastered, due as of local date, open errors, known formal minutes, first attempt accuracy excluding initial diagnosis, current/longest streak, eight skill levels/evidence. Never treat skill level as formal TOEIC/CEFR. Extend formula bounds as data grows; check timezone/recalc. Reports disclose unknown time, actual period cutoff, distinguish zero and missing, official vs practice.

## Access and recovery
Only approved account. Before email verify exact sender and approved recipient. No sharing change/irreversible deletion without permission. Private backup separate ID. Restore approval required; preserve current copy, verify data/version, gates false after restore, re-verify and reactivate only with permission. Tests isolated; no fabricated live evidence. Version changes logged.
