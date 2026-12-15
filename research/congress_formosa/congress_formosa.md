# Formosa/Taiwan in the Congressional Record, 1949–1950

**Question.** Did congressional pressure about Formosa rise between the Sino-Soviet treaty (14 Feb 1950) and the Korean War (25 Jun 1950), especially before State's late-May plans to neutralize Formosa (Dulles memo 18 May, Rusk 30 May)?

**Short answer: No.** Formosa mentions in Congress peaked in **January 1950**, the month of the debate over Truman's and Acheson's "hands-off" statements. There was a second burst on **7–9 Feb 1950**, during the Korea–Formosa aid bill. After that the topic fell to a low level from mid-February to June. It was **lowest in the Dulles/Rusk window (18 May–24 Jun)**, at about 1/20 to 1/30 of the January rate in the Senate. It jumped back only after 25 June. This matches the wire-news pattern in `results/newswire_formosa.md`: a January peak and a March–May trough. Congress did **not** push harder on Formosa in the weeks just before State's neutralization planning. In spring 1950 the issue was carried by a small, mostly Republican group led by Senator Knowland (R-CA).

---

## 1. Source and method

- **Source:** the bound Congressional Record (GovInfo collection CRECB), vol. 95 (1949) and vol. 96 (1950). GovInfo splits each volume into one PDF per sitting day per chamber, and each PDF has an OCR text layer.
  - Package metadata (no API key needed): `https://www.govinfo.gov/metadata/pkg/GPO-CRECB-{year}-pt{n}/mods.xml`
  - PDFs: `https://www.govinfo.gov/content/pkg/GPO-CRECB-{year}-pt{n}/pdf/{granuleId}.pdf`
- **Sitting days:** 734 day-chamber PDFs cover every Senate and House sitting day from 3 Jan 1949 to 2 Jan 1951. The list and printed page ranges are in `granules.csv`.
- **Finding which days to read:** one GovInfo full-text search (`collection:CRECB AND (Formosa OR Formosan OR Taiwan)`, 1949–1950 volumes) returned 431 results, 177 of them day-chamber proceedings PDFs. The saved result is `raw/search/formosa_taiwan.json`.
- **What was read:**
  - All 239 Senate and House day PDFs from **3 Jan to 11 Jul 1950** (vol. 96 parts 1–7), whether or not search flagged them.
  - Every other search-flagged day PDF in 1949–50.
  - Together: 335 PDFs. Text was extracted with `pdftotext`, and the PDFs were then deleted. The extracted text (205 MB) is not included in this repository; scripts 01–04 rebuild it from GovInfo.
- **Check on the search shortcut:** in the 239 days I read in full, the search had flagged 177 of the 179 days with a real mention. It missed two, each with a single mention (1 Mar House, 24 Apr Senate). So months outside Jan–Jul 1950 may be undercounted by roughly 1%.
- **Search terms:** a regex for `Formosa*`, `Formosan*`, `Taiwan*`, plus common OCR misreadings (`Forrnosa`, `Fonnosa`…). Words split by a line-break hyphen were rejoined first.
- **What each column counts:**
  - *Pages with mention*: printed pages with at least one match.
  - *Mentions*: individual word matches.
  - *Speaker turns*: separate floor statements containing a mention. A statement runs from one speaker tag ("Mr. KNOWLAND.") to the next.
  - *Distinct members*: how many members had at least one such statement in the month.
  - *Member-days R/D*: one member mentioning Formosa on one day counts once.
  - *Pages per 100*: pages with mention divided by the total printed pages of all sitting days that month, taken from the GovInfo page ranges. This adjusts for how much business Congress did.
- **Party:** speaker surnames (and state, where given as "Mr. SMITH of New Jersey") were matched to Voteview's 81st Congress member lists (`raw/voteview/`). OCR-damaged names were matched to the closest surname at similarity ≥0.8. 92% of mentions got a party. The rest sit under a chair tag (e.g., PRESIDING OFFICER), an OCR-garbled name, or a non-member heading (e.g., an inserted Arthur Krock column).
- **Appendix (Extensions of Remarks):** I also parsed the separately paged Appendix, parts 13–16. These cover remarks dated 3 Jan to 3 Aug 1950, in 6,202 items. Each item header gives the member, state, chamber and date, and I counted items mentioning Formosa/Taiwan. The 1949 Appendix and the 1950 Appendix after early August were **not** parsed.
- **Congressional Record Index (tried and dropped):** I downloaded and checked the 1949 and 1950 indexes. "Formosa" is not indexed consistently: most references sit under "China" sub-entries or article titles, and the OCR mixes the columns. So I did not use the index for counting.

Scripts are in `scripts/`, numbered 01–08 in the order they run.

## 2. Monthly table (proceedings; Appendix for Jan–Jul 1950)

S = Senate, H = House. **Pg/100** = pages with a mention per 100 printed pages. **Mem** = distinct members who mentioned it. **R/D** = member-days by party. **App** = Appendix items mentioning Formosa / all Appendix items.

| Month | Session | S days | S pg w/ mention | S Pg/100 | S mentions | S Mem | S R/D | H days | H pg w/ mention | H Pg/100 | H mentions | H Mem | H R/D | App |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1949-01 | in | 11 | 0 | 0.00 | 0 | 0 | 0/0 | 13 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-02 | in | 10 | 0 | 0.00 | 0 | 0 | 0/0 | 14 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-03 | in | 25 | 1 | 0.08 | 10 | 1 | 0/1 | 22 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-04 | in | 21 | 1 | 0.09 | 1 | 1 | 1/0 | 16 | 3 | 0.41 | 3 | 2 | 1/1 | – |
| 1949-05 | in | 21 | 1 | 0.11 | 2 | 1 | 1/0 | 19 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-06 | in | 21 | 2 | 0.22 | 5 | 1 | 1/0 | 19 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-07 | in | 20 | 6 | 0.62 | 10 | 5 | 3/2 | 18 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-08 | in | 24 | 1 | 0.08 | 1 | 1 | 1/0 | 21 | 2 | 0.22 | 3 | 2 | 1/1 | – |
| 1949-09 | in | 19 | 9 | 1.01 | 25 | 3 | 5/2 | 12 | 0 | 0.00 | 0 | 0 | 0/0 | – |
| 1949-10 | in to Oct 19 | 14 | 4 | 0.44 | 10 | 1 | 1/0 | 11 | 1 | 0.15 | 3 | 1 | 1/0 | – |
| 1949-11 | **recess** | 0 | – | – | – | – | – | 0 | – | – | – | – | – | – |
| 1949-12 | **recess** | 0 | – | – | – | – | – | 0 | – | – | – | – | – | – |
| **1950-01** | in | 19 | **100** | **13.62** | 841 | 26 | 39/17 | 17 | 13 | 2.38 | 73 | 12 | 9/4 | **65/841** |
| 1950-02 | in | 18 | 22 | 2.93 | 152 | 10 | 9/5 | 16 | 23 | 4.11 | 104 | 29 | 25/7 | 27/846 |
| 1950-03 | in | 24 | 23 | 2.05 | 57 | 9 | 12/2 | 22 | 10 | 1.04 | 12 | 6 | 4/3 | 22/1087 |
| 1950-04 | in | 18 | 16 | 1.76 | 33 | 6 | 7/2 | 13 | 2 | 0.35 | 2 | 2 | 0/2 | 19/726 |
| 1950-05 | in | 22 | 7 | **0.67** | 15 | 6 | 5/2 | 21 | 7 | 0.83 | 8 | 4 | 3/1 | 17/1030 |
| 1950-06 | in | 22 | 39 | 3.47 | 257 | 14 | 15/7 | 17 | 13 | 1.96 | 25 | 11 | 9/3 | 22/827 |
| 1950-07 | in | 19 | 47 | 4.06 | 185 | 15 | 25/1 | 16 | 28 | 4.04 | 61 | 16 | 13/5 | 53/742 |
| 1950-08 | in | 22 | 31 | 2.53 | 138 | 19 | 19/7 | 23 | 18 | 1.27 | 42 | 13 | 11/2 | n.p. |
| 1950-09 | in to Sep 23 | 16 | 25 | 1.97 | 104 | 13 | 11/7 | 13 | 9 | 1.86 | 14 | 7 | 6/1 | n.p. |
| 1950-10 | **recess** | 0 | – | – | – | – | – | 0 | – | – | – | – | – | n.p. |
| 1950-11 | from Nov 27 | 4 | 0 | 0.00 | 0 | 0 | 0/0 | 2 | 0 | 0.00 | 0 | 0 | 0/0 | n.p. |
| 1950-12 | in | 18 | 40 | 6.15 | 98 | 15 | 17/6 | 18 | 9 | 2.26 | 21 | 5 | 3/3 | n.p. |

n.p. = Appendix not parsed. Full columns, including page totals and speaker turns, are in `congress_formosa_monthly.csv`.

**Note on June:** almost all of June's mentions come after the war began. 225 of the 257 Senate mentions fall on 26–30 June, and 28 of the remaining 32 are a single 13 June insertion by Knowland. Before 25 June, June was quiet (see §3).

## 3. Periods around the key dates (proceedings + Appendix)

| Period | S Pg/100 | S members | S member-days R/D | H Pg/100 | H members | H member-days R/D | Appendix items w/ mention (% of all items) |
|---|---|---|---|---|---|---|---|
| 1949 session (Jan 3–Oct 19) | 0.27 | 8 | 13/5 | 0.10 | 5 | 3/2 | – |
| **P1** Jan 3–Feb 14, 1950 | **10.59** | 29 | 45/21 | **4.71** | 34 | 34/11 | 81 (6.6%) |
| **P2** Feb 15–May 17 (treaty → Dulles memo) | 1.68 | 14 | 26/7 | 0.58 | 10 | 6/5 | 65 (2.2%) |
| **P3** May 18–Jun 24 (Dulles/Rusk → war) | **0.47** | 5 | 5/0 | 0.83 | 3 | 3/1 | 16 (1.7%) |
| P4 Jun 25–Jul 31 (war, Seventh Fleet) | 5.82 | 24 | 36/8 | 4.20 | 24 | 20/8 | 63 (6.4%) |

By party, Appendix items mentioning Formosa were R 51 / D 20 in P1, R 45 / D 12 in P2, R 10 / D 5 in P3, and R 43 / D 13 in P4.

Weekly counts are in `data/weekly.csv`. In the 18 weeks from 13 Feb to 19 Jun 1950, no single week had more than 14 pages with a mention (both chambers together) or more than 9 members mentioning Formosa. The small bumps were:
- **27–31 Mar:** Bridges and Morse question the State Department, Yates attacks the "Formosa isolationists", McCarthy's Lattimore speeches.
- **26 Apr:** Eastland and Knowland after Hainan fell.
- **13 Jun:** Knowland inserts Richard Stokes's "Desertion of Formosa" articles.

From 22 May to 24 Jun the Senate mentioned Formosa on only 4 sitting days (2, 13, 19 and 22 Jun), and had **zero** mentions in the weeks of 22 May and 5 Jun.

In P2, the member most often mentioning Formosa in the proceedings was Knowland (14 member-days). After him came Malone, McCarthy, Morse, Bridges, Jenner and Angell (R), and Humphrey and Kefauver (D), who were often rebutting. In the Appendix the leader was Walter Judd (R-MN, 12 items).

## 4. Examples, spring 1950 (verbatim OCR text with only obvious OCR damage fixed, such as broken hyphens and stray characters; page = printed page in the bound Record)

1. **10 Mar 1950, Senate, Sen. William Knowland (R-CA), p. 3184** (during an exchange with Brewster on the Hong Kong planes case):
   > "But what we must now look to is the future: Is it in the best interests of the free world to permit Formosa and Hainan Islands to go down the drain? If they do go down the drain, what is the strategic situation at Okinawa and Japan? If we abandon those people, who now are fighting to defend their liberty, what assurance have we that the people of Indochina or the people of Burma or the people of Siam will make half as good a fight…"
2. **27 Mar 1950, House, Rep. Sidney Yates (D-IL), p. 4177** (a Democrat pushing back):
   > "Moreover, Mr. Speaker, I noticed yesterday's newspaper carried the story that the Formosa isolationists—the people who would deprive all the world except Formosa of our aid, are beginning a campaign to oust Secretary Acheson."
3. **26 Apr 1950, Senate, Sen. James Eastland (D-MS), p. 5763** (debating Myers after Hainan fell):
   > "Mr. EASTLAND. But the great anti-Communist army, the strongest anticommunist army in Asia, is lined up in Formosa, and we should give that army equipment."
4. **15 May 1950, Senate, remarks entered by Sen. Styles Bridges (R-NH), p. 7024:**
   > "From its China base, the Soviet reaches for Indochina, plans a drive into Tibet, infiltrates Thailand, has already conquered the island of Hainan, looks toward a drive on Formosa, the last island stronghold of the legitimate Government of China."
5. **2 Jun 1950, Senate, Sen. Ralph Flanders (R-VT), p. 7984:**
   > "All the informal channels of communication between ourselves and the island of Taiwan or, as it is more familiarly called, Formosa, are to the same effect so far as I have been able to discover. The information is that at long last the Nationalist Government under the personal leadership of Chiang Kai-shek is identifying the interests of the government and the army with the interests of the civilian population of the island."
6. **22 Jun 1950, House, Rep. Fred Crawford (R-MI), p. 9091** (a one-minute speech headed "FORMOSA"):
   > "Mr. Speaker, if we can believe the press reports of yesterday the defense arms of Government are now coming to the conclusion at a very late hour that Formosa is an extremely important piece of land in the world insofar as the defense of the United States is concerned. In my opinion the State Department, the Army, and the Navy had sufficient information as early as last October to know exactly what General MacArthur and his staff thought about that proposition…"

(Also on **13 Jun 1950, Senate, p. 8488**, Knowland had printed in the Record two Richard Stokes articles, one titled "America's Desertion of Friendly Formosa Is Adjudged Act of National Dishonor".)

Two printed page numbers (7984, 8488) match the OCR running head. The others are calculated from GovInfo's page range for that day plus the position of the page in the PDF.

## 5. Interpretation

- **The congressional signal follows the news cycle and does not lead the policy shift.** Formosa talk in Congress rose sharply from almost nothing in 1949 to a peak in January 1950. In the Senate it went from 0.27 to 13.6 pages per 100. It fell about 85% in P2 and reached its spring low in P3. That is exactly when Dulles (18 May) and Rusk (30 May) were drafting neutralization plans. So these plans **cannot be explained as a reaction to rising congressional pressure in those weeks**; congressional attention was at its quietest then. If Congress mattered, it was through the accumulated January–February fight and the general climate around McCarthy and the China lobby. Spring floor activity does not show a new push.
- **Formosa was a partisan, few-voice issue in spring.** In P2–P3, Republican member-days outnumber Democratic ones about 4:1 in the Senate (31 vs 7). Many of the Democratic mentions argue against a Formosa commitment (Humphrey, Yates, Myers). The same handful of Republicans keep reappearing: Knowland, Bridges, Judd, Malone, McCarthy.
- **Crawford's 22 June remark** points the other way. It shows a member reacting to press reports that the *executive* (the defense establishment) was coming round on Formosa. It is not Congress driving the executive.
- **25 June is the clear break.** Within one week, 23 members mentioned Formosa (week of 26 Jun), compared with 0–4 per week in May–June.

## 6. Limits

- **OCR:** the text has errors. I tolerated common misreadings, but heavily garbled words would be missed. Speaker attribution misses about 8% of mentions (chair tags, garbled names). Inserted newspaper articles count as the inserting member's mention, which fits "raising the issue" but is not the member's own speech.
- **Search shortcut outside Jan–Jul 1950:** for those months, only days flagged by GovInfo full-text search were read. Inside the fully read window, search missed 2 of 179 days with mentions, so totals there may be very slightly low. **1949 Jan–Feb zeros** rest entirely on the search returning no proceedings hits.
- **Appendix coverage:** only Jan–3 Aug 1950 was parsed. Item dates come from the item header (the date leave to print was granted). 825 of 6,202 items had no readable date line and took the previous item's date. Party matching failed for some OCR-damaged names.
- **Recesses:** no sittings in Nov–Dec 1949 (sine die adjournment 19 Oct 1949) or from 24 Sep to 26 Nov 1950. Zeros in those months mean no session, not no interest. The Senate's 4 November days and the House's 2 are the lame-duck return on 27–30 Nov.
- **Committee hearings are not included.** For example, the executive-session testimony of the Senate Foreign Relations Committee on Formosa does not appear in the Record. Counting mentions measures how often Formosa came up on the floor, not how strong the pressure was or how good the arguments were.
- **Raw downloads are untrusted data:** `raw/` holds the GovInfo metadata (`mods/`), the search result, the Voteview CSVs and the extracted text.

## 7. Files

- `congress_formosa_monthly.csv`: the main monthly table (both years, both chambers, Appendix for Jan–Jul 1950).
- `data/periods.csv`, `data/weekly.csv`, `data/daily.csv`: tables by period, week and day.
- `data/mentions.csv`: one row per mention, with date, chamber, page, speaker, party and a 500-character snippet.
- `data/appendix_items.csv`: one row per Appendix item.
- `search_days_by_month.csv`: days flagged by GovInfo search, by month and chamber.
- `granules.csv`: all 1949–50 bound-Record PDFs with page ranges.
- `scripts/01_fetch_mods.py` … `08_final_tables.py`.
