# Human-friendly onboarding

## Interaction contract
Discover capabilities and existing instance first; resume existing verified installations without asking the full form again. For new users, aim for one short form (~1–3 minutes, excluding the initial diagnostic and any sign-in); no technical questionnaire.

Prefer the platform's actual interactive form/question tool with radio buttons, dropdowns, date/time pickers and optional input fields, a single Submit/Confirm action, and clear recommended defaults. On a platform without a safe native interactive form, use one compact numbered-choice table with defaults and a single short reply (e.g. "1B, 2C, 3A; otherwise defaults"). A fillable UI must really return the learner's selections to the conversation; never show decorative or inert buttons, require JSON, or claim a platform supports a form just because it can generate HTML. Do not publish an external form/site or collect passwords; only use approved native UI. If voice is active, ask to switch to text and confirm before rendering a form; offer spoken/numbered answers if accessibility requires.

Prefill only reliably known information scoped to this learner. Let the learner correct it, skip optional items and select "not sure". Do not block on optional questions. For invalid or missing essential values ask only for the affected field(s), retaining submitted answers; users can cancel and resume the same installation. If native UI cannot submit all fields together, group them into the smallest supported set rather than simulating a submission.

## Form specification
Present labels in the learner's language, with optional fields collapsed when possible. Use the supplied defaults (not the author's personal history).

| Field | Controls and defaults |
|---|---|
| Latest official TOEIC L&R result | Never taken / unknown / enter total; optional L/R scores and exam date only if known. Historical score optional. |
| Goal | Common targets 550 / 650 / 750 / 850 / 900 / custom / recommend a target. Do not set an unconfirmed goal; suggest after diagnosis when unsure. |
| Exam / deadline | Optional date or no exam planned / unsure; optional stretch target. |
| Daily learning time | 10 / 15 (default) / 30 / 60 min / custom positive minutes; default daily, optional flexible frequency. |
| Learning focus | AI diagnoses and adapts (default) / listening / reading / balanced / custom. Focus is preference, not measured skill. |
| Reminders | Daily if supported (recommended) / none; time and timezone shown only when needed. Prefill reliable timezone; otherwise allow selection/confirmation. No active schedule yet. |
| Private storage | Recommended verified-capable platform-native option with plain-language summary of where data will be saved; show authorized Google Drive / other eligible store / durable local / manual export alternatives only as applicable. Let learner choose or accept recommendation. Explicitly ask authorization to create/read/update in the named destination; no credentials or IDs to type if tools supply them. If identity ambiguous, ask only which account. |
| Optional reporting | Chat by default. Email off unless separately requested and authorized; defer recipient/sender details until enabled. |

Apply semantic validation: integer reported official total 10–990, section scores 5–495 when reported, increments of 5 and consistent sum if both provided; ask correction rather than fabricate. Target can be any valid TOEIC-scale score; never convert uncertain self-assessment into a score. Check dates/timezone/time, positive duration and destination authorization; remind that a past exam date may be historical, not next exam. If no goal chosen, leave pending and prompt for an explicit learner decision after diagnosis. Store optional unknowns as null; do not set gates from questionnaire answers.

Do not ask every new learner to choose additional vocabulary packs. Default core only; if an advanced learner explicitly requests breadth or additional sources, offer BSL, NAWL, both, or a private custom pack in a compact optional choice (see vocabulary-expansion.md). Bundled optional files need no download; do not import them on default initialization.

Ask no learner choice for role layout, prompts, difficulty, number of new words, database schema, file/folder structure, API, sync, backup frequency or scheduling implementation. The tutor decides these within existing defaults, authorization and verified capabilities. Keep no gamification, free-first resources, evidence-based adaptive difficulty, chat reports and at most one daily task.

## Submission and confirmation
Show only a compact summary and validation issues. A submitted form approves only clearly disclosed destination operations and preferences; it is **not** formal activation. Keep activation gates false. Checkpoint only actual submitted settings using an authorized private store; before authorization keep draft in current conversation without promising persistence. After provisioning and short diagnostic, present one concise final activation confirmation including pending abilities, verified backend/mode, limitations and actual scheduled effects. Wait for explicit confirmation. Do not require repetitive approval of individual ordinary writes inside the already authorized scope.

When the user asks "start", route by intent to the current verified instance, not another setup questionnaire. If setup was interrupted, offer to resume where it stopped, not initialize a second instance.
