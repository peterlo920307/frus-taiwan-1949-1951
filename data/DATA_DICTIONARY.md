# Data dictionary: FRUS Taiwan database, 1949–1951

File: frus_taiwan_1949_1951.sqlite (SQLite; all columns stored as text). The same tables are in csv/.
AI coding: Google Gemini through FRUScode, our adaptation of TACIT (production codes), and Claude (checks and comparison studies); one human coder for 40 passages.

## Codes used across tables

| code | meaning |
|:--|:--|
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| P / D (stance_codes, mc_function) | P protect: keep Taiwan out of Communist hands. D disengage: stay out, or accept its fall. |
| A / R / E / X (mc_function, human_coding) | A argument on an open question; R restatement, report or execution of adopted policy; E assessment; X miscoded. |
| T / N, OK / WRONG (argument_check) | T passes the strict check, N fails; OK direction right, WRONG reversed. |
| F / H / U / N (defensibility_codes) | Taiwan falls / holds / uncertain / no assessment. |
| A / C (prc_codes) | accommodate / confront the Chinese Communist regime. |
| agency codes | state_dept State Department in Washington; us_mission embassy, consulate or legation abroad; military Defense, JCS, services, commanders; nsc_cia NSC or CIA; white_house President and staff; eca Economic Cooperation Administration; foreign non-US author; multilateral UN or joint; other |
| core / periph | core = documents naming Taiwan 5+ times (253, coded twice); periph = 1–4 times (783, coded once). |

## documents (7,176 rows)

Every dated document in the 8 core FRUS volumes for 1949–1951 (TEI XML, Office of the Historian). One row per document.

| column | meaning |
|:--|:--|
| doc_id | FRUS id: volume + document number, e.g. frus1950v06_d177 |
| volume | FRUS volume id, e.g. frus1950v06 = 1950, vol. VI |
| doc_no | document number in the volume |
| date | earliest possible date (YYYY-MM-DD) |
| date_max | latest possible date (same as date when the day is known) |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| volume_type | subject of the volume: china, east_asia, korea, korea_china |
| heading | the FRUS heading (author to recipient) |
| doc_kind | kind of document read from the heading: message, Memorandum, Memorandum of Conversation, editorial_note ... |
| author | author, from the heading |
| recipient | recipient, from the heading |
| agency_auto | author's agency guessed from the heading: state_dept State Department in Washington; us_mission embassy, consulate or legation abroad; military Defense, JCS, services, commanders; nsc_cia NSC or CIA; white_house President and staff; eca Economic Cooperation Administration; foreign non-US author; multilateral UN or joint; other |
| taiwan_mentions | number of times Formosa or Taiwan appears in the text |
| korea_mentions | number of times Korea appears |
| fleet_mentions | number of times "Seventh Fleet" or "neutraliz-" appears |
| words | length of the document in words |
| url | the document on history.state.gov |
| taiwan_set | core = 5+ Taiwan mentions, coded twice; periph = 1–4 mentions, coded once; blank = not coded |
| ai_doc_stance | document stance from the AI codes: P protect, D disengage, mixed, none (coded but no stance) |
| agency_checked | author's agency checked by hand (core documents only) |
| has_text | 1 if the full text is in document_text |

## document_text (1,102 rows)

Full text (footnotes removed) of every document that mentions Formosa/Taiwan, and a few others read for the project.

| column | meaning |
|:--|:--|
| doc_id | FRUS id (see documents) |
| text | plain text from the TEI XML |

## stance_codes (1,114 rows)

The main AI codes: Google Gemini run through FRUScode, our adaptation of TACIT. One row per theme and stance found in a document, with the verbatim quotation.

| column | meaning |
|:--|:--|
| taiwan_set | core or periph (see documents) |
| doc_id | FRUS id |
| date | document date |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| theme | strategic_value, military_commitment, political_support (for the Nationalist government), korea_link, international_solution |
| stance | P protect (keep Taiwan out of Communist hands) / D disengage (stay out or accept its fall) |
| quote | verbatim quotation, checked against the text |
| coding_method | agreed (two passes agree), adjudicated (a third pass decided), single_pass (peripheral documents) |

## mc_function (426 rows)

Each military-commitment code classed by Claude: A argument on an open question, R restatement, report or execution of adopted policy, E assessment, X miscoded.

| column | meaning |
|:--|:--|
| taiwan_set | core or periph |
| doc_id | FRUS id |
| date | document date |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| author | author (core only) |
| agency | author's agency checked by hand (core only): state_dept State Department in Washington; us_mission embassy, consulate or legation abroad; military Defense, JCS, services, commanders; nsc_cia NSC or CIA; white_house President and staff; eca Economic Cooperation Administration; foreign non-US author; multilateral UN or joint; other |
| code | P for / D against a US military commitment |
| quote | the quotation behind the code (core only) |
| function | Claude label: A argument, R restatement/report/execution, E assessment, X miscoded |
| note | Claude's one-line reason |
| check_gemini_lite | second label by gemini-3.5-flash-lite, coded independently (core only) |
| check_gemma | second label by gemma (core only) |
| check_gemini_flash | second label by gemini-3.8-flash (core only; stopped after 44) |

## argument_check (137 rows)

Strict re-check by Claude of all 137 argument codes: is it about Taiwan, by a US executive official, and an argument (scope T/N)? Is the direction right (OK/WRONG)?

| column | meaning |
|:--|:--|
| set | core or periph |
| ref | row number of the code in the list of argument codes |
| doc_id | FRUS id |
| date | document date |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| code | P for / D against a commitment, as first coded |
| item | item number in the check |
| batch | batch in which the item was checked (s01–s03) |
| scope | T passes (about Taiwan, by a US executive official, an argument) / N fails |
| direction | OK direction right / WRONG direction reversed / NAN not judged because scope is N |
| reason | the checker's one-line reason |
| code_used | direction used in the analysis after the check |

## model_checks (276 rows)

Re-code of the 253 core documents by Claude with dates removed, for comparison with stance_codes. The checks by gemma and Gemini 3.8 flash (50 documents each) are summarized in the article, Section 3.1.

| column | meaning |
|:--|:--|
| coder | the model that made the check codes |
| doc_id | FRUS id |
| theme | strategic_value, military_commitment, political_support (for the Nationalist government), korea_link, international_solution |
| stance | P protect / D disengage |
| quote | quotation given by the model |
| coder_doc_stance | the model's stance for the whole document: P, D or mixed |

## human_coding (40 rows)

One human coder coded 40 passages (36 military-commitment codes drawn at random within each period and direction, 4 control passages) with dates masked.

| column | meaning |
|:--|:--|
| item | item number (passages were shown in random order) |
| doc_id | FRUS id |
| period | p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14 – Jun 24, 1950) / p3_after_war (from Jun 25, 1950) |
| sample_role | code = a passage with a military-commitment code; control = a passage without one |
| passage | the passage shown to the coder (dates masked) |
| gemini_direction | Gemini's military-commitment code: P for / D against / N none |
| claude_direction_doc | Claude's code for the same document: (same passage) = from this passage, (other passage) = from elsewhere in the document; N none |
| coder_direction | the human coder's direction: P / D / N (no US stance on military means) |
| claude_function | Claude's function label: A, R, E or X |
| gemini_lite_function | gemini-3.5-flash-lite's function label |
| coder_function | the human coder's function label: A argument / R restatement / E assessment (blank when N) |
| coder_unsure | marked if the coder was unsure (none were) |

## indochina_codes (356 rows)

Comparison case: all 354 US documents naming Indochina 3+ times (1949–1951), coded by Claude: P commit / D hold back, by theme.

| column | meaning |
|:--|:--|
| doc_id | FRUS id |
| date | document date |
| theme | strategic_value, military_commitment, political_support, international_solution |
| stance | P commit / D hold back |
| quote | quotation given by the model |

## prc_codes (266 rows)

US attitude to the Chinese Communist regime: 300 US-authored documents (25 per quarter), coded by Claude: A accommodate / C confront, by theme. Only documents with at least one code appear.

| column | meaning |
|:--|:--|
| doc_id | FRUS id |
| date | document date |
| theme | security, economic, recognition_un, soviet_link |
| stance | A accommodate / C confront |
| quote | quotation given by the model |

## defensibility_codes (654 rows)

Every sentence (Jan 1949 – Dec 1950) that names Taiwan and an assessment word, coded by Claude: will Taiwan stay out of Communist control without new US military action?

| column | meaning |
|:--|:--|
| id | sentence id |
| doc_id | FRUS id |
| date | document date |
| agency | author's agency: state_dept State Department in Washington; us_mission embassy, consulate or legation abroad; military Defense, JCS, services, commanders; nsc_cia NSC or CIA; white_house President and staff; eca Economic Cooperation Administration; foreign non-US author; multilateral UN or joint; other |
| sentence | the sentence as coded (dates masked) |
| assess | F Taiwan falls / H holds / U uncertain / N no assessment |
| speaker | US = a US official's own judgment; OTHER = someone else's, reported; NA = no assessment |
| basis | grounds given: MIL military, POL political, EXT outside help, MIXED, NONE; NA = no assessment |
| quote | the words that carry the assessment |

## aid (15 rows)

US aid obligations to Taiwan and South Korea, FY1946–1960, million constant 2020 US dollars (USAID Greenbook, prepared Aug 9, 2022).

| column | meaning |
|:--|:--|
| Fiscal Year | US fiscal year (July of the previous year to June) |
| taiwan_economic_musd2020 | economic aid to 'China (Taiwan)', million 2020 USD |
| taiwan_military_musd2020 | military aid to 'China (Taiwan)', million 2020 USD |
| korea_economic_musd2020 | economic aid to South Korea, million 2020 USD |
| korea_military_musd2020 | military aid to South Korea, million 2020 USD |
| note | Greenbook note; before FY1950 China aid went to the Nationalist government on the mainland |

## events (25 rows)

Key dated events used in the analysis, with the FRUS document that records them (blank: public event).

| column | meaning |
|:--|:--|
| date | date of the event |
| event | what happened |
| doc_id | FRUS document that records it (blank: public event) |

## codebooks (4 rows)

The coding rules given to the AI coders, in full.

| column | meaning |
|:--|:--|
| name | which coding study |
| source_file | name of the codebook file in the project |
| text | the full codebook |
