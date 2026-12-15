# Data dictionary: FRUS Taiwan database, 1949-1951

File: frus_taiwan_1949_1951.sqlite (SQLite; all columns stored as text). The same tables are in csv/.
Built by scripts/build_database.py from the project files. AI coding: Google Gemini (production) and Claude (checks and comparison studies); one human coder for 40 passages.

## documents (7,176 rows)

Every dated document in the 8 core FRUS volumes for 1949-1951 (TEI XML, Office of the Historian).

| column | meaning |
|:--|:--|
| doc_id | FRUS id: volume + document number, e.g. frus1950v06_d177 |
| volume |  |
| doc_no |  |
| date | earliest possible date (ISO) |
| date_max | latest possible date |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14-Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| volume_type |  |
| heading |  |
| doc_kind | automatic: message, memorandum, editorial_note ... |
| author |  |
| recipient |  |
| agency_auto | author agency guessed from the heading |
| taiwan_mentions | count of Formosa/Taiwan in the text (editorial notes excluded) |
| korea_mentions |  |
| fleet_mentions |  |
| words |  |
| url |  |
| taiwan_set | core = 5+ mentions, coded twice; periph = 1-4 mentions, coded once |
| ai_doc_stance | document stance from the AI codes: P protect, D disengage, mixed, none |
| agency_checked | agency checked by hand (core only) |
| has_text | 1 if the full text is in document_text |

## document_text (1,102 rows)

Full text (footnotes removed) of every document that mentions Formosa/Taiwan, and a few others read for the project.

| column | meaning |
|:--|:--|
| doc_id |  |
| text | plain text from the TEI XML |

## stance_codes (1,114 rows)

AI codes (Google Gemini, run through FRUScode, our adaptation of TACIT, the qualitative coding tool from our research lab; framework adapted as described in the article, Section 2.4) of US stance on Taiwan, one row per theme and stance found in a document, with the verbatim quote.

| column | meaning |
|:--|:--|
| taiwan_set |  |
| doc_id |  |
| date |  |
| period |  |
| theme | strategic_value, military_commitment, political_support, korea_link, international_solution |
| stance | P protect / D disengage |
| quote | verbatim evidence, checked against the text |
| coding_method | agreed (two passes agree), adjudicated (third pass decided), single_pass (peripheral) |

## mc_function (426 rows)

Each military-commitment code classed by Claude: A argument on an open question, R restatement/report/execution of adopted policy, E assessment, X miscoded.

| column | meaning |
|:--|:--|
| taiwan_set |  |
| doc_id |  |
| date |  |
| period |  |
| author |  |
| agency |  |
| code | P for / D against a US military commitment |
| quote |  |
| function | Claude label |
| note |  |
| check_gemini_lite |  |
| check_gemma |  |
| check_gemini_flash |  |

## argument_check (137 rows)

Strict re-check of all 137 argument codes: about Taiwan, by a US executive official, an argument (scope T/N); direction OK/WRONG.

| column | meaning |
|:--|:--|
| set |  |
| ref |  |
| doc_id |  |
| date |  |
| period |  |
| code |  |
| item |  |
| batch |  |
| scope | T passes, N fails |
| direction |  |
| reason |  |
| code_used | direction after correction |

## model_checks (276 rows)

Blind re-code of the 253 core documents by Claude, for comparison with stance_codes. Other model checks (gemma, Gemini 3.8 flash, 50 documents) are in release/cross_model_pairs.csv.

| column | meaning |
|:--|:--|
| coder |  |
| doc_id |  |
| theme |  |
| stance |  |
| quote |  |
| coder_doc_stance |  |

## human_review (40 rows)

One human coder judged 40 passages (36 stratified military-commitment codes, 4 controls) with dates masked.

| column | meaning |
|:--|:--|
| item |  |
| doc_id |  |
| period |  |
| sample_role | code = a coded passage; control = a passage without a military-commitment code |
| passage |  |
| gemini_direction |  |
| claude_direction_doc |  |
| reviewer_direction | P / D / N (not a US stance on military means) |
| claude_function |  |
| gemini_lite_function |  |
| reviewer_function | A argument / R restatement / E assessment (blank when N) |
| reviewer_unsure |  |

## indochina_codes (356 rows)

Comparison case: all 354 US documents naming Indochina 3+ times (1949-1951), coded by Claude: P commit / D hold back, by theme.

| column | meaning |
|:--|:--|
| doc_id |  |
| date |  |
| theme |  |
| stance |  |
| quote |  |

## prc_codes (266 rows)

US attitude to the Chinese Communist regime: 300 US-authored documents (25 per quarter), coded by Claude: A accommodate / C confront, by theme.

| column | meaning |
|:--|:--|
| doc_id |  |
| date |  |
| theme |  |
| stance |  |
| quote |  |

## defensibility_codes (654 rows)

Every sentence (Jan 1949-Dec 1950) that names Taiwan and an assessment word, coded by Claude: will Taiwan stay out of Communist control without new US military action?

| column | meaning |
|:--|:--|
| id |  |
| doc_id |  |
| date |  |
| agency |  |
| sentence | dates masked as coded |
| assess | F falls / H holds / U uncertain / N no assessment |
| speaker | US official or OTHER |
| basis | MIL, POL, EXT, MIXED, NONE |
| quote |  |

## aid (15 rows)

US aid obligations to Taiwan and South Korea, FY1946-1960, million constant 2020 USD (USAID Greenbook, prepared Aug 9, 2022).

| column | meaning |
|:--|:--|
| Fiscal Year |  |
| taiwan_economic_musd2020 |  |
| taiwan_military_musd2020 |  |
| korea_economic_musd2020 |  |
| korea_military_musd2020 |  |
| note |  |

## events (25 rows)

Key dated events used in the analysis, with the FRUS document that records them (blank: public event).

| column | meaning |
|:--|:--|
| date |  |
| event |  |
| doc_id |  |

## codebooks (4 rows)

The coding rules given to the AI coders.

| column | meaning |
|:--|:--|
| name |  |
| source_file |  |
| text |  |
