# Taiwan in FRUS, 1949–1951

A database of the US diplomatic record on Taiwan from January 1949 to December 1951, built for the course HSS557 Digital History (KAIST). It covers every dated document in the eight core volumes of *Foreign Relations of the United States* (FRUS) for those years, with AI-coded US stances on Taiwan, the verbatim passage behind each code, and the checks made on the codes.

- **Browse it:** open `docs/index.html` through any local web server (for example `python -m http.server` in `docs/`). Once the repository is public, GitHub Pages will serve it at https://peterlo920307.github.io/frus-taiwan-1949-1951/
- **Query it:** `data/frus_taiwan_1949_1951.sqlite` (SQLite), or the same tables as CSV in `data/csv/`
- **Column definitions:** `data/DATA_DICTIONARY.md`

## What is in it

| table | rows | one row is |
|:--|--:|:--|
| documents | 7,176 | a FRUS document: date, volume, heading, author agency, Taiwan mentions |
| document_text | 1,102 | the full text of a document that mentions Formosa/Taiwan (and a few others) |
| stance_codes | 1,114 | an AI code: theme, protect or disengage, verbatim quote |
| mc_function | 426 | a military-commitment code classed as argument, restatement or assessment |
| argument_check | 137 | a strict re-check of one argument code |
| model_checks | 276 | a code from a re-code of the 253 core documents by a second model (dates masked) |
| human_coding | 40 | a passage coded by a human coder |
| indochina_codes | 356 | a code in the Indochina comparison set (354 documents) |
| prc_codes | 266 | a code on the US attitude to the Chinese Communist regime (300 documents) |
| defensibility_codes | 654 | a sentence on whether Taiwan could hold, with its code |
| aid | 15 | US aid to Taiwan and South Korea in one fiscal year, 1946–1960 |
| events | 25 | a dated event and the document that records it |
| codebooks | 4 | the coding rules given to the AI coders |

## Also in this repository

- `article/article.md`: the article written from this database, "Did the Korean War Save Taiwan? A Coded Database of US Diplomatic Documents, 1949–1951".
- `research/cia_estimates/`: CIA estimates on Taiwan, October 1949 to May 1950 (ORE 76-49, ORE 7-50 with the Army, Navy and Air Force dissents, the April 1950 reappraisal, Intelligence Memorandum 292), with verbatim passages checked against the scans on archive.org.
- `research/congress_formosa/`: how often Formosa or Taiwan came up on the floor of Congress, 1949–1950, from the bound *Congressional Record* on GovInfo, by day, week, month and period, with party from Voteview, and the scripts that made the counts.
- `research/newswire_formosa.md`: Formosa in 127,594 US wire stories, 1949–1951 (NewsWire dataset).

## Example query

```sql
-- Military-commitment codes for (P) and against (D), by period, in the 253 core documents
SELECT period, stance, COUNT(DISTINCT doc_id) AS documents
FROM stance_codes
WHERE taiwan_set = 'core' AND theme = 'military_commitment'
GROUP BY period, stance;
```

Result: before the Sino-Soviet treaty (to Feb 13, 1950) 16 for and 37 against; from the treaty to the Korean War 5 and 2; after June 25, 1950, 76 and 15.

## How it was made

- **Sources.** FRUS TEI XML from the Office of the Historian ([HistoryAtState/frus](https://github.com/HistoryAtState/frus)): 1949 VII (parts 1 and 2), 1949 VIII, 1949 IX, 1950 VI, 1950 VII, 1951 VII (parts 1 and 2). Footnotes and editorial notes are left out of all counts. Aid figures: USAID Greenbook (US Overseas Loans and Grants), prepared August 9, 2022, constant 2020 US dollars.
- **Selection.** A document is on Taiwan if its text names Formosa or Taiwan: 1,036 documents. The 253 that do so five or more times were coded twice; the 783 that do so one to four times were coded once.
- **Coding.** Google Gemini coded the documents through FRUScode, our adaptation of TACIT, a qualitative coding tool built in our research lab and released on GitHub under the MIT licence (github.com/NYCU-FUN-TECH-LAB/TACIT; Chang, 2026, doi.org/10.5281/zenodo.23224161). We borrowed TACIT's framework (themes crossed with two poles, indicators and exclusion rules for each theme, a verbatim quote for every code) and rewrote the themes, poles and rules for this question; the codebook is in `codebooks`.  these production passes saw the full documents, dates included. Each code had to quote the text, and every quote was matched against the document. Claude (Anthropic) re-coded the core documents without seeing the first codes and with the date lines removed (the content still shows the period), classed the military-commitment codes, and coded the comparison sets.
- **Checks.** One human coder judged 40 stratified passages and agreed with Gemini on direction in 82% (Krippendorff's alpha 0.72) and with Claude on argument versus restatement in 97% (alpha 0.93). Every model used shows the same shift from before the treaty to after the war.

## Limits

- FRUS is a selection made by historians, not the full archive. Some papers named in FRUS are not printed there.
- The codes are AI judgments. Agreement between models on the overall stance of whole documents is modest (alpha 0.51–0.78). Read the passage before relying on any single code.
- Only US government sources are included.

## Files not included

The raw FRUS XML (about 860 MB) is available from the Office of the Historian's repository linked above. `scripts/build_database.py` rebuilds the database from the project's working files, and `scripts/build_browser_data.py` rebuilds the website data from the database.

## Licence

FRUS texts are US government works in the public domain. See `LICENSE` for the terms of the codes, documentation and scripts added here.
