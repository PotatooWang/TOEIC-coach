# Vocabulary catalog attribution and license

The vocabulary_catalog.json asset and the VocabularyCatalog worksheet contain normalized candidate rows from:
- New General Service List (NGSL) 1.2, Charles Browne, Brent Culligan and Joseph Phillips. https://www.newgeneralservicelist.com/new-general-service-list
- TOEIC Service List (TSL) 1.2, Charles Browne and Brent Culligan. https://www.newgeneralservicelist.com/toeic-service-list

The project distributes its word lists under Creative Commons; the source catalog records both lists as CC BY-SA 4.0. The adapted catalog data is provided under Creative Commons Attribution-ShareAlike 4.0 International: https://creativecommons.org/licenses/by-sa/4.0/ . Preserve attribution, links and license when redistributing/modifying the catalog; share adapted catalog data under the same license. This notice applies to the vocabulary data, not learner-owned records. No protected test questions, recordings, personal history or paid resources included.

Adaptations: lower-case lemmas; source-specific IDs, original versions/ranks/statistics retained; combined two lists; missing stats are null/blank, not estimates. 2,809 NGSL + 1,250 TSL = 4,059 distinct candidate lemmas/IDs, five TSL rows missing frequency and SFI. Recheck source/license if importing a new version. Supplementary NGSL words not included; verify and deduplicate before importing as separate source. Corpus coverage is not a score guarantee. Candidate words are never learned-word records.

## Optional vocabulary packs (not in the core database)

The bundled optional files are independent, opt-in adaptations of the official 1.2 statistics CSV downloads retrieved 2026-12-28:
- Business Service List (BSL) 1.2 — Charles Browne and Brent Culligan. https://www.newgeneralservicelist.com/business-service-list ; CSV https://www.newgeneralservicelist.com/s/BSL_120_stats.csv . The official page rounds to approximately 1,700 words; the downloaded CSV has 1,744 distinct lemmas.
- New Academic Word List (NAWL) 1.2 — Charles Browne, Brent Culligan and Joseph Phillips. https://www.newgeneralservicelist.com/new-academic-word-list ; CSV https://www.newgeneralservicelist.com/s/NAWL_12_stats.csv . The downloaded 1.2 file contains 957 distinct lemmas (do not confuse with the older 963-word list).

Both official pages explicitly identify their word lists as Creative Commons Attribution-ShareAlike 4.0 International (https://creativecommons.org/licenses/by-sa/4.0/). The adapted optional BSL/NAWL data carries the same CC BY-SA 4.0 license; attribute the authors, link the original pages/license, identify changes and keep this notice when redistributing. The per-pack metadata preserves source URLs, raw source SHA-256 and normalized rows SHA-256, source version, actual counts and original rank, band, SFI, and U as labeled by the source. Changes: Unicode/case normalization, stable optional-candidate IDs, selected CSV columns and rank-sorted JSON. U remains a source-specific statistic, not an invented per-million frequency. Overlaps are retained in each source pack for provenance and suppressed in the effective candidate view. Combined with both enabled, core plus optional unique candidates = 5,620 (1,561 additional), not 6,760.

Learner-provided custom packs, learning records and private notes are not redistributed under the public pack license. No definitions, official test questions or copyrighted recordings are copied into these packs. Verify license/attribution for any future source/version; do not overwrite pinned 1.2 artifacts with unverified files.
