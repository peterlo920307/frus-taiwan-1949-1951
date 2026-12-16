# Did the Korean War Save Taiwan? A Coded Database of US Diplomatic Documents, 1949–1951

HSS557 Digital History, KAIST · December 2026

## Abstract

I built a SQLite database of the 7,176 documents printed in the eight volumes of *Foreign Relations of the United States* (FRUS) that cover East Asia, China and Korea for 1949–1951. The database contains the full text of the 1,036 documents that mention Formosa or Taiwan. It also includes AI-assigned stance codes, each supported by a verbatim quotation, checks on those codes, three comparison studies and USAID aid data. I use it to test two proposed dates for the shift in US policy toward Taiwan: the Sino-Soviet Treaty of February 14, 1950, and the outbreak of the Korean War on June 25, 1950. In 1949 the documentary debate over a US military commitment was evenly balanced: before the treaty, 13 documents argued for a commitment and 16 against. After the treaty, one argument against a commitment no longer appears in the documents. The hope that restraint would split Beijing from Moscow, which was Dean Acheson's own rationale in December 1949, appears in 15 of 113 sampled documents dated before February 14, 1950. It appears in none of the 31 from the following four months. The treaty did not, however, change policy. In March and April 1950 Acheson tightened the restrictions on arms for Formosa while requesting military aid for Indochina. A few officials who expected the island to fall drafted the late-May plans to "neutralize" Formosa. The share of military-commitment codes that favor a commitment rose from 30% before the treaty to 84% after June 25. **Most of that increase reflects restatements of the new policy, but arguments also shifted, from 45% to 86% in favor**. Military aid followed in fiscal year 1951. In the printed record, neither a change of authors, nor Pentagon pressure, nor a new belief that Taiwan could be held explains the shift. The service intelligence offices did dissent from the CIA's forecast of March 1950, but chiefly over timing. In the Congressional Record, Formosa received the fewest mentions in the weeks when the plans were being drafted. Earlier studies described the late-May plans; this article adds a count of every printed document in these volumes that names Taiwan, separates restated policy from argument, and publishes each code with its supporting quotation. **My answer to the title question is a qualified yes: within two days of the attack the President adopted a plan held by a few officials who expected the island to fall, and no printed document shows that policy adopted before June 25**. Whether Taiwan would otherwise have fallen is a question about Beijing and Moscow that these US documents cannot settle.

## 1. Introduction

On January 5, 1950, President Truman declared that "the United States Government will not provide military aid or advice to Chinese forces on Formosa" (quoted by Acheson, FRUS 1950 VI, doc. 166). On June 27, 1950, two days after North Korea invaded the South, he announced: "I have ordered the Seventh Fleet to prevent any attack on Formosa" (FRUS 1950 VII, doc. 119). Conventional accounts reduce the relationship between these two statements to a single sentence: the Korean War saved Taiwan.

Historians have proposed two dates for this shift. The standard account places it at the outbreak of the Korean War. Hsiao-ting Lin, whose *Accidental State* traces informal American assistance to the island in the spring of 1950, writes that, as scholars agree, the outbreak of war in Korea "changed everything" (Lin, 2012). A reviewer of Lin's book (Lin, 2016) placed the shift earlier: "What dramatically changed Washington's attitudes was Beijing's pact with Moscow of February 1950 ..." (Winterton, 2016). The "treaty first" view that I test is therefore the reviewer's, not Lin's.

Existing studies of the decision rest on close readings of selected documents. Tucker (1983) traced the recognition debate of 1949–1950. Accinelli (1996) and Finkelstein (2014) describe the plans that Dulles and Rusk drafted in May 1950. Yao (2020) dates a "critical state" of Taiwan policy to May 1950 but concludes that on the eve of the war Washington "had still not fully given up its position of conditional abandonment" (translations mine). I was unable to obtain one Chinese-language book (Chang, 2011) and therefore do not discuss it.

I take a different approach. I had AI models code every document printed in these volumes for 1949–1951 that names Taiwan, retained the quotation supporting each code, and had the codes checked in several ways. The resulting database allows a reader to count, date and read the arguments in one place. My findings can be summarized as follows. In 1949 the debate over a military commitment was evenly balanced: before February 14, 1950, 13 documents argued for it and 16 against (45% in favor). After the treaty, officials no longer argued that restraint might split Beijing from Moscow, which had been one reason for staying out. Policy toward Formosa, however, did not change: in March and April Acheson tightened the restrictions on arms for Formosa. Plans involving the fleet appeared from May 18 onward, drafted by officials who expected the island to fall. None of these plans was adopted before the war; the President approved the fleet order on June 26. After June 25 both the codes and the arguments shifted toward commitment, and military aid followed in fiscal year 1951. My answer to the title question is therefore a qualified yes. **The idea of using the fleet predates the war, but it became US policy only after the war began**. Nothing in the printed record shows Washington adopting it before June 25. The documents can show when and how the United States came to protect Taiwan. They cannot show whether the island would otherwise have fallen.

Like Lin (2012), Accinelli (1996) and Yao (2020), I find that plans to protect the island existed before the war but were adopted only after it began. The article adds five things. First, it examines separately how the documents changed after the treaty and after the outbreak of war, using every document in eight FRUS volumes that names Taiwan rather than selected documents. After the treaty, one reason for staying out no longer appears in the documents, but policy did not change: the strict check finds no argument for a commitment between February 14 and May 28, 1950, and two against. This qualifies the "treaty first" view (Winterton, 2016). Second, it separates restatements of policy from arguments. This shows that the rise after June 25 does not consist only of telegrams restating the new policy: among arguments, the share for a commitment rose from 45% before the treaty to 86% after June 25. Third, it sets Taiwan beside Indochina, in the same FRUS volume and the same months. In the spring of 1950 the United States decided, before the Korean War, to send military aid to Indochina; it took no comparable step for Taiwan. Fourth, it tests four rival explanations with counts: a change of writers, pressure from the Pentagon, a new belief that the island could be held, and pressure from Congress. None of them explains the shift in the printed record, although the late-May plans did come from two officials new to their posts, and Pentagon files could still change the picture. Fifth, it publishes the database. Every code carries the quotation on which it rests, so a reader can check any count against the documents, correct a code, or reuse the data for other questions.

## 2. The database

### 2.1 Sources

The Office of the Historian publishes the FRUS series as public-domain TEI XML. I used eight volumes: 1949 vol. VII (parts 1–2), VIII and IX; 1950 vol. VI and VII; and 1951 vol. VII (parts 1–2). I removed footnotes added by the modern editors, so that every word I count dates from 1949–1951. The Indochina comparison in Section 4.4 also draws on FRUS 1951 vol. VI. For aid data I used USAID's *US Overseas Loans and Grants* (the Greenbook), taken from a public backup made on August 9, 2022, because the official download was withdrawn in January 2025.

Three sources outside FRUS serve to test the rival explanations in Section 5. I used CIA estimates on Taiwan from October 1949 to May 1950 in archive.org copies of the CIA reading-room scans, because cia.gov was not accessible to my scripts; quotations were verified against the page images. I obtained the bound *Congressional Record* for 1950 from GovInfo; a script searched all 239 Senate and House sitting days from January 3 to July 11 in full, and later days only where a GovInfo search for Formosa or Taiwan returned a match. Members' party affiliations were matched through Voteview. For press coverage I used 127,594 US wire stories from 1949–1951 drawn from NewsWire (Silcock et al., 2024). These sources are counted or quoted but not coded for stance.

### 2.2 Tables

All tables are stored in a single file, `frus_taiwan_1949_1951.sqlite`, accompanied by an Excel version, a guide to every column, CSV copies and a data dictionary (Section 8.1).

- `documents` (7,176 rows): every dated document in the eight volumes, with volume, number, date range, heading, author, recipient, agency, keyword counts and a link to history.state.gov. A field `taiwan_set` classifies 253 documents as `core` and 783 as `periph`.
- `document_text` (1,102 rows): the full text of the 1,036 Taiwan documents and 66 other documents I consulted, such as Dulles's memorandum of May 18, 1950 (FRUS 1950 I, doc. 94).
- `stance_codes` (1,114 rows): one row per theme and stance identified in a document, with the supporting quotation and the coding method.
- `mc_function` (426 rows): each military-commitment code classified as argument, restatement, assessment or miscoded.
- `argument_check` (137 rows): a strict second check of every code classified as an argument.
- `model_checks` (276 rows): Claude's re-coding of the 253 core documents, performed without access to the other labels and with the date lines removed.
- `human_coding` (40 rows): passages coded by one human coder.
- `indochina_codes` (356 rows), `prc_codes` (266 rows) and `defensibility_codes` (654 rows): three comparison studies, described in Sections 4 and 5. In the first two tables each row is a single code with its quotation, not a document.
- `aid` (15 rows): obligations to Taiwan and South Korea, FY1946–1960, in constant 2020 dollars.
- `events` (25 rows): dated events, each with the FRUS document that records it, from NSC 37/5 (March 1, 1949) to Acheson's letter to Lovett of December 7, 1951.
- `codebooks` (4 rows): the coding rules supplied to the AI coders.

### 2.3 Selecting documents

A document is included in the Taiwan set if its text, excluding footnotes, mentions Formosa or Taiwan. The 253 core documents mention the island five or more times. The 783 peripheral documents mention it one to four times. Editorial notes are excluded from both sets (three would otherwise have qualified as core). FRUS assigns undated documents a date range, so `documents` stores both endpoints. Monthly analyses count a document only when both endpoints fall in the same month.

The number of mentions does not measure a document's importance. NSC 48/2, which the President approved on December 30, 1949, mentions Formosa only three times and therefore falls in the peripheral set (FRUS 1949 VII, part 2, doc. 387). Truman's statement of June 27 mentions it four times. Both were nevertheless coded, though only once.

A keyword can also miss documents that refer to the island only through its leader or its capital. US officials often wrote "the Generalissimo" or "the Gimo", so I also counted, by keyword, the documents in the monthly counts that name Chiang but not Formosa or Taiwan. Before February 14, 1950, there are 307 such documents. Most concern the civil war on the mainland: 185 come from the 1949 chapter on the political and military situation in China. Only 4 come from the editors' chapter on Formosa. In the treaty window there are 2, and after June 25, 1950, there are 27. In these two later periods, most documents that name Chiang also name the island (8 of 10 and 79 of 106). Claude read the Chiang sentences of all 29 later documents, and the full text where the sentences were unclear. Six of them concern the island's defense or the US military program there, one of them ambiguously. They report how policy was carried out; none argues for or against a commitment. In one, Robert Strong reported from Taipei on June 27, 1950, that the Generalissimo had asked Foreign Minister Yeh for "his interpretation of request cease Operations" (FRUS 1950 VII, doc. 116). Four others are reports from Taipei in 1951 by Karl Rankin and the naval attaché, on the advisory group, conscription and the aid budget. The ambiguous one is a memorandum of June 30, 1950, that mentions "the reply to Chiang regarding defense of the Channel Islands" (FRUS 1950 VII, doc. 175). The other 23 treat Chiang as an ally offering troops ("any proffer of troops made by Generalissimo Chiang Kai Shek should be declined at present", FRUS 1950 VII, doc. 184), as a political liability, or as a claimant to China.

Documents that name only the capital are fewer, but more of them concern the island itself. Before the treaty, 204 documents name Taipei but not Formosa or Taiwan (in 33 of them, only in the place line). In the treaty window there is 1 such document, and after June 25 there are 30. In the editors' 1949 chapter on Formosa, 27 of 203 documents escape the keyword, and 22 of these name Taipei and 4 name Chiang. One example is Merchant's telegram from Taipei of March 6, 1949: "Crux present situation is governorship" (FRUS 1949 IX, doc. 324). Both gaps are concentrated in 1949, but adding them back does not change the pattern. In FRUS 1950 VI, adding the documents that name only Chiang changes the Taiwan shares of Section 4.3 from 22.8% to 27.2% before the treaty, from 15.8% to 16.7% in the treaty window, and from 34.2% to 35.2% after June 25. Adding the documents that name only Taipei gives 25.0%, 15.8% and 36.6%. In each case the share falls in the treaty window and rises after the war. Because these documents never name the island, they could not enter the core or peripheral sets, and none was coded for stance.

US planners also treated the leader and the island as separate questions. When they separated the two, they named the island. At Blair House, Acheson proposed protecting Formosa while saying "that the United States should not tie up with the Generalissimo" (Section 4.6). At the Truman–Attlee meeting of December 5, 1950, he said that "only naval and air force could keep them out" of Formosa, and then "wondered whether the suggestion had been to leave Chiang on the island as a local leader or to take him off" (FRUS 1950 VII, doc. 977). Adding "Chiang" to the selection rule would therefore bring in a different question: US support for the Nationalist regime on the mainland, at the UN and as an ally. That question is not the defense of the island. I did not read the 307 pre-treaty documents or the Taipei-only documents one by one, and I did not systematically count how often officials separated Chiang from Formosa. The passages quoted here are illustrations.

### 2.4 Coding

The coding framework is adapted from TACIT (Theory-Anchored Coding with Interpretive Transparency), a qualitative coding tool developed in my research lab and released on GitHub under the MIT license (Chang, 2026). I retained its structure, rewrote its content, and call the adapted version FRUScode. From TACIT I retained four components: a codebook of themes crossed with two poles; for each theme, a definition, indicators for each pole and exclusion rules; a rule that every code must quote the sentence behind it, with each quote matched back to the document; and coding in fixed-length windows of text. I changed four elements to fit my research question. The themes: TACIT's built-in framework codes responsible innovation in four dimensions; I wrote five themes concerning US policy. The poles: Positive and Negative became Protect and Disengage. The rules: I wrote new exclusion rules for hard cases and revised them after two pilot rounds of 14 and 26 documents. The descriptors: each document is also tagged with its period, volume type and agency. Google Gemini models performed the coding through FRUScode.

The codebook has two poles. Protect denotes a passage that favors or reports US action to keep Taiwan out of Communist hands. Disengage denotes a passage that favors staying out or accepting the island's fall. Five themes identify the type of argument a passage makes: strategic value, military commitment, political support for the Nationalists, a link to Korea, and international solutions. Nine rules resolve hard cases. Only statements by US executive-branch officials count; those of senators do not. A warning about risk is never coded as Protect. Restraining Nationalist raids on the mainland is not coded as Disengage.

Every code had to quote the sentence on which it rested. Each core document was coded twice by gemini-3.5-flash-lite, once with 3,000-character windows and once with 8,000-character windows. When the two passes disagreed on a document's stance, gemini-3.5-flash adjudicated. The two passes agreed on 203 of 253 documents. Peripheral documents were coded once, using the 3,000-character window.

All production coding was performed by Google Gemini models through FRUScode, and these models saw the documents with their dates. The two additional models used for the checks in Section 3.1, gemma-4-31b-it and gemini-3.8-flash, likewise ran through FRUScode and saw the dates. Claude (Anthropic) re-coded the core documents with the date lines removed: years and days were deleted from the first 400 characters of each document, but month names were retained. The human coding and the three comparison studies also masked dates. The strict argument check and the function coding of peripheral codes displayed each passage's date to the coder, so I do not describe them as date-blind.

All 2,310 quotations produced by the production models were located in the source texts. Of these, 2,279 match word for word after normalizing spacing and quotation marks; 31 contain minor omissions or altered punctuation.

### 2.5 Querying

A reader can reproduce my main table with a single query.

```sql
SELECT period, stance, COUNT(DISTINCT doc_id) AS docs
FROM stance_codes
WHERE theme = 'military_commitment' AND taiwan_set = 'core'
GROUP BY period, stance;
```

The query returns 16 documents for a commitment and 37 against before February 14, 1950; 5 and 2, respectively, in the treaty window; and 76 and 15 after June 25. A second query breaks these codes down by function:

```sql
SELECT period, function, code, COUNT(*) AS codes
FROM mc_function
WHERE taiwan_set = 'core' AND function IN ('A', 'R')
GROUP BY period, function, code;
```

It shows 21 restatements against a commitment before the treaty and 39 restatements in favor of one after the outbreak of war. A third query lists every code favoring a commitment in the treaty window, together with the document heading and quotation:

```sql
SELECT d.date, d.heading, s.quote
FROM stance_codes AS s
JOIN documents AS d ON d.doc_id = s.doc_id
WHERE s.theme = 'military_commitment' AND s.stance = 'P'
  AND s.date BETWEEN '1950-02-14' AND '1950-06-24'
ORDER BY d.date;
```

This query returns nine rows. The first two, from a memorandum by Philip Sprouse of February 16, 1950, concern Nationalist bombing of the mainland and mines in the Yangtze, not the defense of Taiwan. A reader can identify the error immediately because the quotation appears in the row. This is precisely why I retain quotations.

### 2.6 What the database cannot do

FRUS is a selective record. The editors printed about 289 documents per month in these volumes from January 1949 to February 13, 1950, but only 54 per month in the treaty window. In those months they cited unprinted papers more often: 0.63 per printed document, compared with 0.20 before and 0.29 after. The rules printed in each volume's preface also permitted editors to omit opinions expressed in despatches on which the Department did not act. Arguments that did not prevail are therefore the most likely to be missing. FRUS is also a State Department series. State Department officials or missions wrote 206 of the 253 core documents. The Department of Defense and the Joint Chiefs appear mainly when their papers were forwarded to State.

The codes are AI-generated. They record how a model read a passage under my rules. The checks in Section 3 show where they agree with other models and with one human coder, and where they do not.

## 3. Validating the codes

### 3.1 Agreement across models

I measured agreement with Krippendorff's alpha, the standard reliability coefficient in content analysis (Hayes & Krippendorff, 2007). I also report Gwet's AC1, which is less sensitive to the prevalence of a dominant category (Gwet, 2008; Feinstein & Cicchetti, 1990). No other agreement statistic is reported. Confidence intervals are 95% bootstrap intervals resampled over documents.

The two production passes agreed on 80% of core documents (alpha 0.68, AC1 0.75). After June 25 they agreed on 82%, but alpha fell to 0.50 while AC1 remained at 0.79, because most post-war documents fall under Protect. Three models not used in production re-coded a random sample of 50 core documents (Claude with date lines removed; the other two with date lines intact). On document stance, agreement with the final labels was 78% for Claude (alpha 0.66), 68% for gemma-4-31b-it (alpha 0.51) and 86% for gemini-3.8-flash (alpha 0.78). Claude then re-coded all 253 core documents in 14 batches, without access to the other labels and with the date lines removed. It matched the final stance on 74% of documents (alpha 0.57 [0.48, 0.65], AC1 0.67). All 276 of its quotes were located verbatim in the sources. A second Claude run on 50 documents agreed with the first on 92% (alpha 0.87).

Agreement is higher on the theme on which my result rests. For codes in favor of a military commitment, Claude's alpha against the final labels was 0.67 on all 253 documents; for codes against, 0.71. The rise in the share of codes for a commitment appears under both the production labels and Claude's labels. Under the production labels, the share of military-commitment documents coded for a commitment rises from 30% before the treaty to 84% after June 25. Under Claude's labels it rises from 24% (9 for, 28 against) to 93% (51 for, 4 against).

In a further check, Claude assessed whether each of the 446 production codes in the core documents was supported by its quote, read with approximately 800 characters of context on either side. It judged 241 (54%) supported, 121 (27%) not supported and 84 (19%) unclear. By the same test, 85% of Claude's own codes were supported. The weak codes are concentrated among those assigned by Gemini alone: 23% of these 189 codes were supported. With the unsupported codes removed, the military-commitment split stands at 12 for and 28 against before the treaty and 57 for and 7 against after June 25, a rise from 30% to 89%. At the level of individual codes, then, the production pipeline frequently mislabels the theme, but the result by period does not depend on the doubtful codes.

All of these figures measure agreement between models. Models can share errors, particularly models from the same provider (Kim et al., 2025).

### 3.2 A single human coder

In December 2026, a human coder coded 40 passages. Thirty-six were military-commitment codes drawn at random within each period and direction. Four were control sentences from core documents that carried no such code. Dates were masked and the passages presented in random order.

The human coder agreed with Gemini's direction on 33 of 40 passages (82%; alpha 0.72 [0.52, 0.88], AC1 0.75). Agreement with Claude's document-level direction was lower: 27 of 40 (68%; alpha 0.51 [0.27, 0.71], AC1 0.52). Six of the seven disagreements concerned scope: Gemini coded a direction where the human coder judged that the passage expressed no US stance on military means. Claude also labeled all six "none". One example is a Dulles conversation of October 27, 1950, about Nationalist attacks on the mainland (FRUS 1950 VI, doc. 331); under the codebook, such restraint does not count as Disengage. Only one disagreement involved a reversal of direction. Livingston Merchant's memorandum of May 24, 1949, describes a "second course" of bolder action and warns that "it would implicitly commit United States Armed Forces to defend the Island if it came under assault" (FRUS 1949 IX, doc. 384). Gemini coded it for a commitment; the human coder read it as a warning against one.

On whether a passage argues an open question, the human coder agreed with Claude, and separately with gemini-3.5-flash-lite, on 29 of the 30 passages to which the human coder assigned a direction (97%; alpha 0.93, AC1 0.93 in both comparisons). Because the sample over-represents rare cells, such as codes for a commitment before the treaty, it tests agreement rather than population shares.

### 3.3 Limitations

Document stance is the weakest measure. Against the final labels, alpha ranges from 0.51 (gemma, 50 documents) to 0.78 (gemini-3.8-flash, 50 documents), and stands at 0.57 for Claude on all 253. Most disagreements fall at a single boundary: whether a passage that reports US action constitutes a stance or a background restatement. The function coding in Section 4 addresses that boundary directly.

The function labels for the peripheral documents are less reliable. When I mixed 25 core codes, unmarked, into the peripheral batches, the new labels matched the core labels on 16 of 25 (alpha 0.43). I therefore rely on the strict argument check, which re-examined all 137 argument codes under a single rule.

Date masking conceals the date line but not the content. Given 50 masked packets, Claude assigned all 50 to the correct period (before the treaty, treaty window, after the war) using clues such as "Nanking still capital" or the Seventh Fleet. A model that knows of the 1950 turn could therefore code toward it. The models nevertheless found 13 documents arguing for a commitment before the treaty, a finding that runs counter to the textbook account. This is a weak defense, since the strict argument check itself had access to the dates.

## 4. Findings in chronological order

**Box 1. Three ways of counting the balance of opinion**

This article reports the balance on a US military commitment in three ways. They count different things, so they give different numbers for the same months.

| Count | What is counted | Before the treaty | After June 25 |
| :-- | :-- | :-- | :-- |
| A. All codes | Core documents with at least one military-commitment code for, or against, a commitment (a document can appear on both sides) | 16 for, 37 against (30% for) | 76 for, 15 against (84%) |
| B. Arguments only | Core military-commitment codes that Claude classed as arguments on an open question; restatements of adopted policy, assessments and miscodes are left out | 13 for, 10 against (57%) | 25 for, 8 against (76%) |
| C. Arguments that pass the strict check | Documents, core and peripheral, whose argument codes passed a second check: about Taiwan, by a US executive official, and an argument | 13 for, 16 against (45%) | 44 for, 7 against (86%) |

Count A includes the many telegrams that repeat the policy of the day: before the treaty, 21 of the 22 restatements opposed a commitment. Counts B and C exclude those restatements and count only arguments on an open question. Count C is the main measure in this article, because every code in it was checked again and it includes the peripheral documents. All three counts show the same direction: the share for a commitment is higher after June 25 than before the treaty, and after June 25 it is above three quarters in every count.

### 4.1 1949: an evenly divided debate

In 1949, some officials argued within the government for military assistance to Taiwan, but the policy adopted in December rejected it. The strict argument check counts 13 documents arguing for a commitment and 16 against before February 14, 1950 (45% for). By half-year, the split was 4 for and 6 against in January–June 1949, and 9 for and 10 against from July 1949 to February 13, 1950.

The Joint Chiefs shifted their position over the course of the year. In February 1949 they judged that "some form of military support should be made available now" (FRUS 1949 IX, doc. 314). In March they wrote that "any overt military commitment in Formosa would be unwise at this time" (doc. 320). In December they recommended "A modest, well-directed, and closely-supervised program of military aid to the anti-communist government in Taiwan" (doc. 488). At no point did they request US forces. At a meeting on December 29, Acheson recorded that "there was no intention to send combat troops into Formosa" (doc. 490).

The consulate in Taipei argued for limited, practical assistance. On November 9, 1949, Consul General Macdonald reported that the service attachés agreed "nothing resembling JUSMAG is needed here" and proposed instead "A few carefully selected advisers" (doc. 452). In December the consul doubted that anything short of "outside force" could sway the Generalissimo (doc. 483).

The State Department argued against a commitment, mostly in documents that mention Taiwan fewer than five times. Charlton Ogburn wrote on November 2 that "We should not seek to detach Formosa from the Communist-controlled mainland either by the application of force" (FRUS 1949 IX, doc. 176). Livingston Merchant's memorandum of December 1 was titled "If Formosa Falls" (doc. 464). On December 28, Walton Butterworth warned that "U.S. prestige, if not U.S. military forces, would be nailed firmly to the mast of a discredited regime" (doc. 489). Acheson gave his own reason on December 29: the friction between Beijing and Moscow was "our one important asset in China" (doc. 490), and staying out of Formosa protected it.

NSC 48/2, approved on December 30, made opposition to overt military action official policy. It held to denying Formosa "through diplomatic and economic means" and cited the Joint Chiefs' view that "the strategic importance of Formosa does not justify overt military action" (FRUS 1949 VII, part 2, doc. 387).

### 4.2 January 5, 1950

The President made the decision public on January 5, 1950. On the same day, Acheson told Senators Knowland and Smith that "anything further than that by way of increased military assistance or military advice is regarded as unnecessary on our part" (FRUS 1950 VI, doc. 127). A week later, in his Press Club speech, he drew a defense perimeter that excluded both Korea and Taiwan (Matray, 2002).

Subsequent telegrams repeated this line, and the function coding classifies them as restatements. Of the 53 core military-commitment codes before February 14, 1950, 22 restate the policy of the day, and 21 of these oppose a commitment. On October 28, 1949, for example, the consul was instructed to inform Chiang that "The US Govt does not intend to commit any of its armed forces to the defense of the Island" (FRUS 1949 IX, doc. 438). Only 23 of the 53 codes argue an open question, 13 for and 10 against. (These are core codes before the strict check, count B in Box 1; the 13 for and 16 against in Section 4.1 are count C.)

### 4.3 The treaty and the argument for splitting Beijing from Moscow

The Sino-Soviet Treaty was signed on February 14, 1950. Attention to Taiwan did not increase in its wake. In FRUS 1950 vol. VI, Taiwan appears in 21 of 92 documents from January 1 to February 13 (22.8%), in 35 of 221 in the treaty window (15.8%) and in 166 of 486 after June 25 (34.2%).

After the treaty, one argument for staying out disappears from the documents, while policy toward Formosa did not change. I drew a separate sample to measure US attitudes toward the Chinese Communist regime: 25 random US-authored documents per quarter, 300 in all, that name the regime at least twice. Claude coded them, with dates masked, under a second codebook (accommodate or confront); a second Claude model re-coded 60 of them (alpha 0.82). The argument that restraint might split Beijing from Moscow appears in 15 of 113 documents before the treaty (13%). It appears in none of the 31 documents of the treaty window and in 7 of 156 after June 25 (Fisher's exact test, 15 of 113 versus 7 of all 187 later documents, p = 0.005). The last pre-treaty instance is dated February 2, 1950 (FRUS 1950 VI, doc. 152). The seven later cases date mostly from 1951 and refer to splitting the two through pressure rather than restraint.

In June 1950, one official explicitly rejected the expectation of a split between Beijing and Moscow. On June 2, 1950, Charlton Ogburn concluded: "Reports of deviationism among the Chinese Communists on the Titoist model should be discounted. No break between Peiping and Moscow is in the offing" (FRUS 1950 VI, doc. 185).

The broader attitude toward Beijing did not shift at the treaty. In the same sample, the share of documents that accommodate rather than confront falls from 46% before the treaty to 30% in the window, 36% from June to October 1950 and 23% from November 1950. The best-fitting single break is August 1951 (permutation p = 0.022). Neither February nor June 1950 stands out. In short, after the treaty officials stopped arguing that restraint over Taiwan might split Beijing from Moscow, but the broader US attitude toward Beijing did not become more hostile at that point.

### 4.4 Spring 1950: tighter arms restrictions for Taiwan, military aid for Indochina

In March and April, Acheson applied the January 5 statement more restrictively than its wording required. On March 7 he informed Defense Secretary Louis Johnson that the Department was not issuing export licenses for 25 Sherman tanks and 25 F-80 jet fighters for Formosa (FRUS 1950 VI, doc. 161). On April 14 he wrote that the President "intended to preclude the further supply" of military goods from US stores beyond the grants already made (doc. 166). On April 26 Rusk forwarded new requests from the service attachés "for background", because the January statement "does not contemplate the supplying of military aid to the National Government in Taiwan beyond the scope of present programs" (doc. 172). FRUS prints no memorandum or letter by Acheson himself on Formosa between April 14 and June 24.

In the same weeks, Acheson supported military aid for Indochina. A State working group wrote on February 1, 1950, that "The United States should furnish military aid in support of the anti-Communist nationalist governments of Indochina" (FRUS 1950 VI, doc. 457). On March 9, Acheson recommended immediate military assistance to the President (doc. 20). The President approved funds from military stocks for Indochina on May 1 (doc. 507).

For the Indochina record I wrote a codebook that mirrors the Taiwan codebook. Claude coded, with dates masked, all 354 US-authored documents of 1949–1951 that name Indochina three times or more (the 1951 documents come from FRUS 1951 vol. VI). A second Claude model re-coded 60 of them (military commitment, alpha 1.00 for codes in favor and 0.87 for codes against). Here I count documents with a military-commitment code, and I exclude the 22 documents coded both for and against. On that count, the share for a commitment was 3 of 8 before the treaty (38%), 18 of 23 in the treaty window (78%) and 42 of 49 after June 25 (86%). If documents coded in both directions are counted on both sides, as in the Taiwan count of Section 2.5, the shares are 4 of 10 (40%), 21 of 29 (72%) and 60 of 85 (71%). Either way, the rise occurs in the treaty window, not after the war began. The best-fitting single break falls in March 1950 (month-block permutation p = 0.005, on the first count). For Taiwan, counted the same way, the treaty window up to May 15 contains one coded core document, and it opposes a commitment (FRUS 1950 VI, doc. 172). In spring 1950, then, the United States committed military aid to Indochina before the Korean War began, but made no comparable commitment to Taiwan.

### 4.5 Late May: fleet plans drafted by officials who expected Taiwan to fall

From April onward, reports from Taiwan grew bleaker. On April 17, Rusk forwarded the CIA's reappraisal to Acheson: "The fall of Taiwan, before the end of 1950, still seems the most likely course of future developments" (FRUS 1950 VI, doc. 169). The Nationalists then withdrew from the Chusan islands. On May 17, Robert Strong, the chargé in Taipei, cabled the view he shared with the attachés: "fate of Taiwan sealed, Communist attack can occur between June 15 and end July" (doc. 177).

The next day, John Foster Dulles drafted a memorandum assessing the world position. The Department had announced his appointment as Consultant to the Secretary of State on April 6, 1950, and the appointment took effect on April 19 (editorial note, FRUS 1950 VI, doc. 701). "This series of disasters can probably be prevented if at some doubtful point we quickly take a dramatic and strong stand that shows our confidence and resolution" (FRUS 1950 I, doc. 94). He chose Formosa as the place to take that stand. "If the United States were to announce that it would neutralize Formosa, not permitting it either to be taken by Communists or to be used as a base of military operations against the mainland, that is a decision which we could certainly maintain, short of open war by the Soviet Union" (ibid.). The memorandum cites no advice from Defense or the Joint Chiefs. Rusk, who had served as Assistant Secretary for Far Eastern Affairs since March 28, 1950, reused the same text in a draft prepared for Acheson on May 30 (FRUS 1950 VI, doc. 183).

John Howe's memorandum of May 31 records both the plan and its limitations (FRUS 1950 VI, doc. 182). Chiang was to be told "that (a) the fall of Formosa in the present circumstances was inevitable", that the United States would do nothing to help him prevent it, and that his only recourse was to request a UN trusteeship. The United States would support the trusteeship "and would ready the fleet to prevent any armed attack on Formosa while the move for trusteeship was pending". The circle of those informed was small: those at the meeting, "plus Dulles, constitute the only ones who are aware of this move". The planning remained incomplete, "limited by not having any appraisal of the possible consequences" of using force.

Defense officials, meanwhile, discussed assistance only within existing policy. In its notes of May 29 on a State–Defense meeting of May 25, Defense recorded agreement that "every step should be taken within existing United States policy to provide assistance to the Chinese Nationalist Government on Formosa" (FRUS 1950 VI, doc. 181). In practice, this meant export licenses, not the fleet.

These plans did not yet commit Acheson. Drawing on unprinted papers, Accinelli finds that Acheson "was clearly at this point not looking to military action" and that on June 9 Rusk "backed away somewhat from intervention" (Accinelli, 1996). Rusk's memorandum of June 9 is cited in an editors' footnote to Howe's memorandum but is not itself printed.

The counts show the same timing. All four core documents that argue for a commitment between February 14 and June 24 date from May 29 or later. Three originate in the Dulles–Rusk circle: Rusk's draft, Howe's record, and Dulles's cable of June 22 from Tokyo, sent through the political adviser Sebald, which reports MacArthur's memorandum (FRUS 1950 VI, doc. 194). The fourth is the Defense record of May 29. When peripheral documents are included, arguments in the window run 4 for and 3 against. From February 14 to May 28, the check records 0 for and 2 against.

### 4.6 June 25: Blair House

On the evening of June 25 at Blair House, Acheson presented the plan to the President. Jessup's record reads: "He next suggested that the President should order the Seventh Fleet to proceed to Formosa and prevent an attack on Formosa from the mainland. At the same time operations from Formosa against the mainland should be prevented" (FRUS 1950 VII, doc. 86). He added that "the United States should not tie up with the Generalissimo" and that "the future status of Formosa might be determined by the UN" (ibid.). This followed the Dulles–Rusk plan in using the fleet in both directions, but left out the proposed UN trusteeship and the plan's provisions concerning Chiang. It is also the first evidence in the printed record that Acheson had changed his position. That evening the President's orders sent the fleet only as far as Japan; the order for Formosa was agreed the next night, when Acheson raised it again and "The President said he agreed" (FRUS 1950 VII, doc. 105).

Truman's statement of June 27 retained both elements. It ordered the fleet "to prevent any attack on Formosa" and called on "the Chinese Government on Formosa to cease all air and sea operations against the mainland" (FRUS 1950 VII, doc. 119). What was new was the rationale: occupation of Formosa "would be a direct threat to the security of the Pacific area and to United States forces performing their lawful and necessary functions in that area" (ibid.). The statement presented this threat as a consequence of the attack on Korea: the occupation of Formosa became a threat "In these circumstances" (ibid.).

### 4.7 After the outbreak of war

After June 25, the codes shift sharply. Among core documents, the share of military-commitment codes in favor rises from 30% before the treaty (16 for, 37 against) to 84% after June 25 (76 for, 15 against).

Most of that shift consists of restatements. Of the 91 core military-commitment codes after June 25, 44 restate the new policy, and 39 of these favor a commitment. Before the treaty, 21 of 22 restatements had been against. A telegram of August 26, 1950 illustrates the type: the President's statements and Ambassador Austin's letter to the Security Council "continue to represent our policy. There have been no changes" (FRUS 1950 VI, doc. 266). A restatement records what Washington had decided, not what officials argued.

The arguments shifted as well. Under the strict check, documents that argue the question moved from 13 for and 16 against before the treaty (45%) to 44 for and 7 against after June 25 (86%; Fisher's exact test, p = 0.0002). From June 25 to November 25, 1950, the count is 16 for and none against. Six of the seven later arguments against concern limits or the form of aid. On January 30, 1951, General Bradley stated: "we do not want to commit ground forces to the defense of Formosa" (FRUS 1951 VII, part 2, doc. 16). In March 1951, a State official questioned whether even a standard advisory group would be appropriate for Formosa (FRUS 1951 VII, part 2, doc. 48). Only one, from Arthur Emmons on November 28, 1950, argued that the fleet should be withdrawn (FRUS 1950 VII, doc. 890), and Emmons sought its withdrawal so that the Nationalists could act: two sentences later he wrote that they "should forthwith be given a maximum of U.S. military aid". The check's "against" code for this document is questionable. Officials also warned against widening the war, which the codebook does not count as an argument against. On July 31, 1950, Acheson told Johnson that "If we or the Chinese Nationalists should now precipitate hostilities between Formosa and the mainland", Chinese intervention would become more likely (FRUS 1950 VI, doc. 231). After June 25, most of the few arguments against concerned the limits and form of US military support, not whether to defend the island.

China's entry into the war did not shift the share further. With all 1,036 documents, 80% of military-commitment codes favored a commitment from June 25 to November 25, 1950 (74 for, 19 against), and 79% did so afterward (92 for, 24 against; Fisher's exact test, p = 1.0).

### 4.8 Aid follows in fiscal year 1951

The Greenbook records no US military aid obligations to the Nationalist government in FY1948, FY1949 or FY1950. At the time, the US fiscal year ran from July to June. Military obligations of $80.9 million in current dollars appear in FY1951, the year that began on July 1, 1950. In the `aid` table, which uses constant 2020 dollars, this amount is $675.9 million. Military obligations then rose every year, reaching $385.1 million in FY1955 (current dollars). Because aid is reported annually, the data cannot distinguish June 1950 from any other month of FY1950. They do show, however, that no military aid obligations to Taiwan are recorded for fiscal years 1948 to 1950. Jacoby (1966) remains the standard study of the aid's effects, and Gray (2014) compares it with aid to South Korea and South Vietnam.

## 5. Rival explanations

### 5.1 A change of writers

The composition of writers did change. Mission reports fell from 42% of core documents before the treaty to 27% after June 25. In the raw agency field, the military wrote no core documents before the treaty and 8 after the outbreak of war. If the shift came from new offices bringing new views, it would reflect a change of writers rather than a change of opinion.

The decomposition below shows that this is not the case. I decomposed the change in the share favoring a commitment into a within-agency component and a component attributable to the agency mix. In plain terms: if each agency had written the same share of documents in every period, the rise would have been about as large, or slightly larger. Within-agency change accounts for 95% to 113% of the rise in every specification I tested (a figure above 100% means that the change in the mix of writers slightly worked against the rise): core and all documents, all codes and arguments only, and two agency groupings. Adding agency fixed effects to the clustered logistic regression changes the odds ratio for the post-war period only slightly (core: 11.7 without, 11.9 to 12.8 with). Within the State Department, military-commitment codes went from 8 for and 24 against before the treaty to 42 for and 8 against after June 25 (p < 0.001).

Individual officials did matter in one respect. The late-May turn within State came from two officials in new posts, Rusk and Dulles. An agency-level count records both of them only as State Department writers. The late-May change therefore reflects a change in the officials handling the Far East file rather than a change in the view of the Department as a whole. After June 25, the arguments for a commitment came from a wide range of writers. Of the 25 core argument codes in favor, 13 came from State, 4 from missions, 3 from the military, 2 from the NSC or CIA, and 3 from the White House.

### 5.2 Pentagon and MacArthur pressure

A second rival explanation holds that the military pressed State into the May plans. The printed record does not support this. Military pressure did exist, and some of it came earlier. The Joint Chiefs recommended aid and a survey in December 1949. The service attachés in Hong Kong and Taipei requested supplies in April 1950. Defense's notes on the State–Defense meeting of May 25 record agreement on "every step ... within existing United States policy". None of these papers called for the fleet or for neutralization.

Some military voices pointed in the opposite direction. On April 24, 1950, Admiral Forrest Sherman, the Chief of Naval Operations, said "that Formosa could probably be written off during the next six months" (FRUS 1950 VI, doc. 708). On May 6, Johnson reserved his position "Pending a review of the United States military position with regard to Formosa" (doc. 175). The Dulles memorandum of May 18 never uses the words Defense, Joint Chiefs, JCS, MacArthur or Pentagon. Howe wrote on May 31 that Rusk's papers lacked any appraisal of the military and political consequences of using force. MacArthur gave copies of his memorandum of June 14 to Johnson and Dulles in Tokyo; the first printed report of it to State is Dulles's cable of June 22 (doc. 194), which postdates both State plans. General Bradley read it at Blair House on June 25 (FRUS 1950 VII, doc. 86).

The printed Defense record is, however, incomplete. FRUS does not print the Joint Chiefs' reaffirmation of their survey recommendation on May 4, 1950, which is known only from MacArthur's memorandum. Nor does it print MacArthur's estimate sent to the Joint Chiefs on May 29 or Johnson's letter to Acheson of February 14. The Defense review announced on May 6 is also missing. The dissents of Army, Navy and Air Force intelligence from the CIA estimate of March 1950 are likewise absent from FRUS. I located them in the CIA's own release (Section 5.3). They dispute the likelihood and timing of an invasion, and none requests US action. The printed record shows two parallel tracks: military requests for aid, and a State plan for the fleet developed on State's own grounds. Pentagon files could alter this picture.

### 5.3 A new belief that Taiwan could be held

A third rival explanation holds that Washington protected Taiwan because, after the Nationalist withdrawals from Hainan and the Chusans, it judged the island defensible. A script extracted every sentence in 886 Taiwan documents of 1949–1950 that names the island together with an assessment word: 654 sentences. Claude coded each, with dates masked, as "falls", "holds", "uncertain" or no assessment. A second Claude model re-coded 60 and agreed with the original coding on 58 (Krippendorff's alpha 0.84).

Between April and June 1950, assessments of whether Taiwan could hold became more pessimistic rather than more optimistic. From April 16 to June 24, 1950, US officials' assessments, counted by document, run 6 "falls", 2 "uncertain" and 1 "holds". The one "holds" document, Strong's report from Taipei of April 27 (FRUS 1950 VI, doc. 174), also predicts the fall; its "holds" sentences say only that an attack was not imminent. On April 26, Rusk reported the attachés' view that "the chances for a successful defense of Taiwan by the Nationalist Government are very slight" (FRUS 1950 VI, doc. 172). The plans of late May were drafted by officials who expected Taiwan to fall within weeks. After June 25, the balance shifted to 8 "falls", 13 "uncertain" and 12 "holds", mostly on military grounds. The shift toward assessments that Taiwan could hold occurred only after the fleet was dispatched. Because the cells are small, this is a qualitative check supported by counts, not a test with statistical power.

The CIA's estimates show that not every office shared this pessimism. In October 1949, the intelligence offices of State, the Army, the Navy and the Air Force all concurred in ORE 76-49, which forecast that Taiwan "probably will be under Chinese Communist control by the end of 1950" (CIA, ORE 76-49, October 19, 1949). By March 1950, they had divided. ORE 7-50 of March 20 judged that the Communists could seize Taiwan "during 1950, and will probably do so during the period of June-December" (p. 1). State concurred; the three services each dissented in writing. Army intelligence held that the estimate "overemphasizes and misrepresents the extent of internal disaffection and subversion in Taiwan" (Enclosure A, p. 11). The Office of Naval Intelligence found that "the Chinese Nationalist capabilities to resist an invasion of Taiwan are underestimated" (Enclosure B, p. 13). Air Force intelligence expected that "the lack of naval and air power will delay the Communist assault against Taiwan until late 1950 or early 1951" (Enclosure C, p. 15). FRUS records that Defense dissented but does not print the dissents (FRUS 1950 VI, doc. 169). The CIA's informal reappraisal of April 10 conceded that "a somewhat longer survival" of the regime "should not be excluded" (para. 8). Intelligence Memorandum 292 of May 11, written after Hainan, abandoned that qualification and called the Nationalist improvement "more apparent than real" (para. 2).

US agencies, then, did not share a single assessment: in spring 1950, the service intelligence offices were less pessimistic than the CIA and State. Their disagreement, however, concerned mainly timing. No dissent claims that Taiwan could hold out indefinitely without US help or calls for US action, and on April 24 the Chief of Naval Operations said Formosa "could probably be written off during the next six months" (doc. 708). I found no paper in which a policymaker acted on the dissents. The dissents show that not every US agency expected an early fall, but they do not show that the United States protected Taiwan because it judged the island defensible.

### 5.4 Pressure from Congress and the press

A fourth rival explanation holds that domestic pressure, led by the China bloc in Congress, pushed the administration toward Formosa. If so, such pressure should have intensified before the late-May plans. Table 1 reports the pages of floor proceedings that name Formosa per 100 printed pages, together with the number of members who named it.

Table 1. Formosa in the *Congressional Record*, 1950 (floor proceedings)

| Period | Senate pages per 100 | Senate members | House pages per 100 | House members |
|---|---|---|---|---|
| Jan 3–Feb 14 (to the treaty) | 10.6 | 29 | 4.7 | 34 |
| Feb 15–May 17 (to the Dulles memorandum) | 1.7 | 14 | 0.6 | 10 |
| May 18–Jun 24 (Dulles and Rusk plans) | 0.5 | 5 | 0.8 | 3 |
| Jun 25–Jul 31 (war, Seventh Fleet) | 5.8 | 24 | 4.2 | 24 |

Floor attention peaked in January 1950, during the debate over the President's statement of January 5, and reached its lowest point while Dulles and Rusk were drafting their plans: between May 22 and June 24, the Senate named Formosa on four sitting days. In the spring, a few Republicans, led by Senator William Knowland, kept the issue alive. From February 15 to June 24, Republican senators account for 31 member-days (one member naming Formosa on one day) and Democrats for 7. On March 10, Knowland asked: "Is it in the best interests of the free world to permit Formosa and Hainan Islands to go down the drain?" (*Congressional Record*, vol. 96, p. 3184). On June 22, Representative Fred Crawford (R-MI) was responding to the executive, not pressing it: "if we can believe the press reports of yesterday the defense arms of Government are now coming to the conclusion at a very late hour that Formosa is an extremely important piece of land" (p. 9091).

Wire news coverage follows the same pattern. Formosa appears in 50.5 of every 1,000 wire stories in January 1950 and in 13.7 to 17.5 in March, April and May. Among wire stories that name Formosa, the share that also mention Congress or senators falls from 22.6% before the treaty to 4.6% between the treaty and the war.

Congressional and press attention to Formosa did not rise before the late-May plans. If Congress mattered, it did so through the January debate, whose effect these counts cannot measure. The text is derived from OCR, committee hearings are not in the Record, and a count shows how often Formosa was raised, not how forcefully members pressed the issue. After July 11, unread days count as pages without a mention, so late-July rates may be slightly understated; on the fully read days of June 25 to July 11, the Senate rate was 10.5 and the House rate 4.0.

## 6. Discussion

### 6.1 What the treaty and the war each changed

Can dating the change in US policy answer the title question? Only in part, because the statement that the war "saved" Taiwan contains two separate claims. The first is that the war caused the United States to protect Taiwan. The documents can test this claim, and they support it: no printed document before June 25 records Acheson or the President adopting the fleet plan. The second claim is that without the order the island would have fallen. That is a question about Beijing and Moscow, and a US record cannot settle it. Even on June 25 the State Department's intelligence office allowed that the invasion of Formosa "may already have been called off as beyond the capabilities of the Chinese Communists", although it judged this the less likely of two readings (FRUS 1950 VII, doc. 82).

The Sino-Soviet Treaty and the outbreak of war explain different parts of the change. **The treaty weakened one argument against a military commitment**. In December 1949 Acheson's case against a commitment rested on the hope of a rift between Beijing and Moscow, and that hope disappears from the coded sample with the treaty. **The loss of that argument, however, did not lead to a decision to commit US forces**. For four months after the treaty, Acheson's own correspondence adhered to the policy of the January 5 statement more firmly than before. When the plan to deploy the fleet emerged, it originated with two officials newly appointed to their posts, was known to only a handful of people, and assumed that the island would fall. The plan was adopted only after the war began. On the evening of June 25 Acheson proposed the plan at Blair House; on June 26 the President approved it (FRUS 1950 VII, doc. 105); on June 27 he announced it; and in FY1951 the funding followed.

On the main question, this interpretation agrees with earlier work. Lin traces informal American assistance to the island in the spring of 1950 and writes that, as scholars agree, the war "changed everything" (Lin, 2012). Accinelli (1996) finds that Acheson was not yet looking to military action, and Yao (2020) concludes that on the eve of the war Washington had not fully given up conditional abandonment. My counts, drawn from all eight volumes, show the same sequence: the plans were drafted before the war, and the decision was taken after it began.

This article adds a more precise account of the months between the treaty and the war. The treaty changed the arguments officials made but not the policy they followed: the wedge argument disappears from the coded sample, yet the strict check records no argument for a commitment from February 14 to May 28, while Acheson tightened the restrictions on arms. Yao (2020) also dates a change of perception to February 1950, but he places it in views of the island's strategic value; the change my sample shows at the treaty is in a political argument about Beijing and Moscow. My sources have a clear limit here: they cannot see the informal channels that Lin describes, which ran largely outside the State Department's files.

Chen Jian's evidence from the Chinese side bears on the second claim, though it cannot settle it. Chinese Communist military planners believed that the United States would need at least five years to prepare for major operations in the Far East, a belief reinforced by Acheson's public exclusion of Taiwan and South Korea in January 1950 (Chen, 1992, p. 23). After June 25 the leadership "quickly decided to postpone the PLA's Taiwan campaign plan to focus on Korea" (Chen, 1992, p. 26). The war altered Beijing's timetable as well as Washington's policy. My counts measure only the latter.

### 6.2 What document counts can show

A count of codes conflates two activities: deliberation and implementation. Before a decision, officials debate. After it, they restate the decision and implement it. The raw shift from 30% to 84% largely reflects implementation: 39 of 44 post-war restatements favored a commitment. The argument counts measure deliberation, and they also shifted, from 45% to 86% in favor. Without the function coding, a reader could take restatements of a policy already adopted as evidence that officials had changed their views. Without the argument check, a reader would miss the fact that the debate itself had become one-sided.

The counts cannot explain why individual officials changed their positions. The counts show only that Acheson's position on June 25 differed from his position on April 14, not when or why it changed in between. Nor can counts weigh a short but decisive paper against a lengthy report. NSC 48/2 counts as a single peripheral document. The counts establish the timing and the balance of opinion. Close reading of the few decisive documents, such as NSC 48/2, the Dulles memorandum and the Blair House record, is needed to explain why officials took their positions.

A further objection is that the counts measure the views of officials rather than those of the President, who made the decisions. In a presidential system the President decides and his officials carry out the decision, so counting officials' papers might seem to miss where policy was made. The FRUS record addresses this objection in two ways. First, the President's decisions on Formosa are printed in the same volumes. Of the 1,036 Taiwan documents in the database, 14 record Truman's own words about the island or his formal approval of a paper or order on it: five before the treaty, none between February 14 and June 24, 1950, and nine from June 25 on. (FRUS does not print the statement of January 5, 1950; an editorial note, which my selection excludes, summarizes it.) In the treaty window the President appears mainly through that statement, which five of the 38 documents of the window cite, most of them as a limit on what officials could do (for example FRUS 1950 VI, doc. 172); one other records State's agreement to ask him to release funds for covert action (doc. 181). None of the papers by Dulles, Rusk and Howe in late May mentions the President.

Second, at each recorded decision Truman chose among options that his advisers had written. In December 1949 the Joint Chiefs proposed a modest program of military aid (FRUS 1949 IX, doc. 488). At the meeting of December 29 Bradley told Acheson that he "recognized that political considerations might override their views" (doc. 490), and on December 30 the President approved NSC 48/2, which kept to diplomatic and economic means (FRUS 1949 VII, part 2, doc. 387). In June 1950 the fleet proposal came from Acheson, and the record of the second Blair House meeting reads: "Mr. Acheson said that the second point he wished to bring up was that orders should be issued to the Seventh Fleet to prevent an attack on Formosa. The President said he agreed" (FRUS 1950 VII, doc. 105). Truman also raised an option of his own. At the same meeting he asked that consideration be given to taking Formosa back as part of Japan under MacArthur's command; Acheson answered that the step should be reserved for later, and the President agreed (ibid.). After the war began, his own interventions concerned limits and control. When MacArthur's message to the Veterans of Foreign Wars departed from the neutralization policy, the President dictated the order: "The President of the United States directs that you withdraw your message for National Encampment of Veterans of Foreign Wars because various features with respect to Formosa are in conflict with the Policy of the U.S. and its position in the UN" (FRUS 1950 VI, doc. 267).

The counts, then, do not measure the President's decision. They measure the debate among his advisers that set out his options, and the repetition of each decision once it was taken. The function coding already separates the two: arguments record the advice, and restatements record the execution that the objection describes. The decisions themselves, NSC 48/2, the statement of January 5 (through the records around it), Blair House and the statement of June 27, are the documents read closely in Sections 4.1, 4.2 and 4.6. The count dates the change in the options put to the President; close reading shows which option he chose.

### 6.3 Indochina as a comparison

The Indochina case shows that the United States could move toward a military commitment in Asia in the spring of 1950, before the Korean War. In the same months, and in the same FRUS volume, the same Secretary requested military aid for Indochina in March and saw it approved on May 1. In the coded Indochina documents, the shift toward a commitment falls in March 1950. For Taiwan, restrictions on arms were tightened in the same months. A commitment to Taiwan faced objections that did not apply to Indochina: Chiang, the January statement and the wedge strategy toward Beijing. A further difference, which I did not test, is that aid to Indochina was channeled through France, a NATO ally. In spring 1950 Washington was not reluctant to make military commitments in Asia in general. **The objections to a commitment were specific to Taiwan, and they were set aside only after the war began**.

To return to the title: **the Korean War saved Taiwan in the sense that it led the United States to commit itself to protecting the island**. Whether it also saved the island from conquest must be answered from Chinese and Soviet records, not American ones.

## 7. Limitations and further research

My checks rest on agreement among models and with one human coder. The next step is additional human coding: two coders, working without dates, should code the same stratified sample, with agreement reported as alpha and AC1. The function labels need this most urgently, since two Claude runs agreed on only 16 of 25 test passages.

The Defense Department record is thin. The missing papers listed in Section 5.2 are held in Defense Department and Joint Chiefs of Staff files, not in FRUS. Until they are examined, the rival Pentagon explanation lacks support in print, but it cannot be ruled out.

The President's own reasoning is also largely outside my sources. FRUS prints what Truman said in meetings that officials recorded, not his private deliberations, and it prints no record of him speaking about Formosa between February 14 and June 24, 1950. Whether the Dulles and Rusk plans reached him before the war cannot be settled from FRUS; the White House files at the Truman Library would be the place to look.

The Nationalist perspective is absent. FRUS records what Chinese officials said to Americans, but my coding rules exclude such statements. The Nationalist government's archives and the papers of its diplomats would reveal what Taipei requested and when.

Congress enters the coded database only through the executive; the codebook excludes senators by design. Section 5.4 counts floor mentions but does not code the positions members took. Coding the floor debate, and reading the Foreign Relations Committee's executive sessions, would measure the domestic debate that Christensen (1996) places at the center of Truman's China policy. I did not locate the papers underlying the service intelligence dissents of March 1950.

My coverage is limited to 1949–1951 and eight volumes. Thirty-five documents outside these volumes mention Taiwan five or more times. Coded in a single pass, they leave the stance shares almost unchanged, but they were not double-coded.

Within the eight volumes, the keyword misses documents that refer to Taiwan only through Chiang ("the Generalissimo") or its capital, Taipei (Section 2.3). These documents fall mostly in 1949 and were not coded. One reader, Claude, classified the 29 Chiang-only documents dated after the treaty, and no second coder checked them.

## 8. Data, code and AI use

### 8.1 Data and code availability

This repository contains the database (`data/frus_taiwan_1949_1951.sqlite`, the same tables in `data/csv/`, and `data/DATA_DICTIONARY.md`), the browser in `docs/`, and the build scripts in `scripts/`. Notes, counts and scripts for the CIA estimates and the Congressional Record are stored in `research/cia_estimates/` and `research/congress_formosa/`; the wire-news counts are in `research/newswire_formosa.md`. The FRUS TEI XML is in the public domain and available from the Office of the Historian. The Greenbook backup is publicly available. The scanned CIA documents are available on archive.org at the addresses given in the references.

### 8.2 AI-use statement

AI performed the coding. Google Gemini models (gemini-3.5-flash-lite and gemini-3.5-flash), run through FRUScode, assigned the production stance codes; they read the documents with their dates. Claude (Anthropic) re-coded the core documents with the date lines removed, classified each military-commitment code by function, ran the strict argument check, coded the Indochina, Beijing-attitude and defensibility studies, and classified the 29 Chiang-only documents dated after the treaty. Other Google models (gemma-4-31b-it, gemini-3.8-flash), also run through FRUScode with dates, re-coded a 50-document sample. One human coder coded 40 passages. No other coding in this article is human coding. Agreement is reported only as Krippendorff's alpha and Gwet's AC1. Claude also assisted in writing the code, running the analyses and drafting this text, including the scripts that counted Formosa in the Congressional Record and the wire stories; those counts are keyword matches, not stance codes. Every number was drawn from the project's output files, and every FRUS quotation was verified by script against the document text in `document_text`. Quotations from CIA documents were verified against the page images of the scans, and those from the Congressional Record against the OCR text.

## References

### Primary sources

Office of the Historian, US Department of State. *Foreign Relations of the United States*: 1949, vol. VII (parts 1–2), vol. VIII and vol. IX; 1950, vol. I (doc. 94), vol. VI and vol. VII; 1951, vol. VI (parts 1–2, Indochina documents only) and vol. VII (parts 1–2). TEI XML edition, github.com/HistoryAtState/frus. Documents cited as "FRUS year, volume, doc. number" and linked at history.state.gov.

USAID. *US Overseas Loans and Grants (Greenbook)*, fiscal years 1946–2020, prepared August 9, 2022. Backup copy: foreignassistance.andrewheiss.com.

Central Intelligence Agency. ORE 76-49, *Survival Potential of Residual Non-Communist Regimes in China*, October 19, 1949. CIA reading room document 0001098226; copy read: archive.org/details/cia-readingroom-document-0001098226.

Central Intelligence Agency. ORE 7-50, *Probable Developments in Taiwan*, March 20, 1950, with Enclosures A–C (dissents of Army, Navy and Air Force intelligence). CIA reading room document 0000258845; copy read: archive.org/details/cia-readingroom-document-0000258845. National Archives copy: archive.org/details/us-china-intel-CI00329.

Central Intelligence Agency. Office of Reports and Estimates, memorandum "ORE 7-50, reappraisal of", April 10, 1950. CIA-RDP78-01617A000900230002-5; copy read: archive.org/details/cia-readingroom-document-cia-rdp78-01617a000900230002-5.

Central Intelligence Agency. Intelligence Memorandum 292, *Reappraisal of ORE 7-50, "Probable Developments in Taiwan"*, May 11, 1950. CIA-RDP78-01617A000900230001-6; copy read: archive.org/details/cia-readingroom-document-cia-rdp78-01617a000900230001-6.

*Congressional Record*, bound edition, vols. 95 (1949) and 96 (1950). US Government Publishing Office, GovInfo collection CRECB. govinfo.gov.

Silcock, E., Arora, A., D'Amico-Wong, L., & Dell, M. (2024). NewsWire [dataset]. CC-BY 4.0. huggingface.co/datasets/dell-research-harvard/newswire.

Voteview. Member lists, 81st Congress. voteview.com.

### Secondary sources

Accinelli, R. (1996). *Crisis and commitment: United States policy toward Taiwan, 1950–1955*. University of North Carolina Press.

Chang, H.-C. (2026). *TACIT: Theory-Anchored Coding with Interpretive Transparency* (Version 1.3.0) [Computer software]. MIT licence. Zenodo. https://doi.org/10.5281/zenodo.23224161. Source code: github.com/NYCU-FUN-TECH-LAB/TACIT.

Chang, S.-Y. [張淑雅] (2011). *Hanzhan jiu Taiwan? Jiedu Meiguo dui Tai zhengce* [韓戰救臺灣？解讀美國對臺政策; Did the Korean War save Taiwan? Interpreting US policy toward Taiwan]. Acropolis (Weicheng). ISBN 978-986-87295-3-7. Not obtained; not discussed in this article.

Chen, J. (1992, June). *The Sino-Soviet alliance and China's entry into the Korean War* (Cold War International History Project Working Paper No. 1). Woodrow Wilson International Center for Scholars. wilsoncenter.org

Christensen, T. J. (1996). *Useful adversaries: Grand strategy, domestic mobilization, and Sino-American conflict, 1947–1958*. Princeton University Press.

Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology, 43*(6), 543–549.

Finkelstein, D. (2014). *Washington's Taiwan dilemma, 1949–1950: From abandonment to salvation*. Naval Institute Press.

Gray, K. (2014). U.S. aid and uneven development in East Asia. *The Annals of the American Academy of Political and Social Science, 656*(1), 41–58. doi:10.1177/0002716214543899

Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology, 61*(1), 29–48. doi:10.1348/000711006X126600

Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89. doi:10.1080/19312450709336664

Jacoby, N. H. (1966). *U.S. aid to Taiwan*. Praeger.

Kim, E. M., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267, 30038–30066. proceedings.mlr.press/v267/kim25e.html

Lin, H.-T. (2012). Taiwan's secret ally. *Hoover Digest*, 2012(2). hoover.org/research/taiwans-secret-ally

Lin, H.-T. (2016). *Accidental state: Chiang Kai-shek, the United States, and the making of Taiwan*. Harvard University Press.

Matray, J. I. (2002). Dean Acheson's Press Club speech reexamined. *Journal of Conflict Studies, 22*(1), 28–55.

Tucker, N. B. (1983). *Patterns in the dust: Chinese-American relations and the recognition controversy, 1949–1950*. Columbia University Press.

Winterton, B. (2016, December 24). Book review: Serendipitous survival. *Taipei Times*. taipeitimes.com

Yao, Y. [姚昱] (2020). Meiguo dui Taiwan junshi ganshe zhengce de xingcheng: Dulumen zhengfu de zhanlüe renzhi ji qi yingxiang (1948–1950) [美国对台湾军事干涉政策的形成：杜鲁门政府的战略认知及其影响; The making of US military intervention policy toward Taiwan]. *Zhonggong dangshi yanjiu*, 2020(1), 64–84.
