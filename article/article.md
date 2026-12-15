# Did the Korean War Save Taiwan? A Coded Database of US Diplomatic Documents, 1949–1951

HSS557 Digital History, KAIST · December 2026

## Abstract

We built a SQLite database of the 7,176 documents printed in eight volumes of *Foreign Relations of the United States* (FRUS) for East Asia, China and Korea, 1949–1951. It holds the full text of the 1,036 documents that name Formosa or Taiwan. It adds AI stance codes with a verbatim quote for each code, checks of those codes, three comparison studies and USAID aid data. We use it to test two dates for the turn in US policy toward Taiwan: the Sino-Soviet treaty of February 14, 1950, and the Korean War of June 25, 1950. In 1949 the written argument over a US military commitment was even: 13 documents argued for and 16 against before the treaty. The treaty removed one argument against. The hope of splitting Beijing from Moscow by restraint, Dean Acheson's own reason in December 1949, appears in 15 of 113 sampled documents before February 14, 1950. It appears in none of 31 in the next four months. It did not turn policy. In March and April 1950 Acheson tightened the limits on arms for Formosa while he asked for military aid to Indochina. The plans of late May to "neutralize" Formosa were written by a few officials who expected the island to fall. The share of military-commitment codes that favour a commitment rose from 30% before the treaty to 84% after June 25. Most of that rise is the new policy being restated, but arguments also turned, from 45% to 86% for. Military aid followed in fiscal year 1951. A change of writers, Pentagon pressure and a new belief that Taiwan could be held do not explain the turn in the printed record. Service intelligence offices did dissent from the CIA's forecast of March 1950, but mostly about timing. In the Congressional Record, Formosa was mentioned least in the weeks when the plans were written.

## 1. Introduction

On January 5, 1950, President Truman said that "the United States Government will not provide military aid or advice to Chinese forces on Formosa" (quoted by Acheson, FRUS 1950 VI, doc. 166). On June 27, 1950, two days after North Korea invaded the South, he said: "I have ordered the Seventh Fleet to prevent any attack on Formosa" (FRUS 1950 VII, doc. 119). The usual story joins these two statements in one sentence: the Korean War saved Taiwan.

Historians give two dates for the turn. The standard account dates it to the war. Hsiao-ting Lin, whose *Accidental State* traces informal American help to the island in the spring of 1950, writes that, as scholars agree, the outbreak of war in Korea "changed everything" (Lin, 2012). A reviewer of Lin's book (Lin, 2016) moved the date earlier: "What dramatically changed Washington's attitudes was Beijing's pact with Moscow of February 1950 ..." (Winterton, 2016). The "treaty first" view we test is therefore the reviewer's, not Lin's.

Studies of the decision rest on close reading of selected papers. Tucker (1983) followed the recognition debate of 1949–1950. Accinelli (1996) and Finkelstein (2014) describe the plans that Dulles and Rusk drafted in May 1950. Yao (2020) dates a "critical state" of Taiwan policy to May 1950 but concludes that on the eve of the war Washington "had still not fully given up its position of conditional abandonment" (translations ours). We could not obtain one Chinese-language book (Chang, 2011), so we do not discuss it.

We take a different route. We had AI models code every printed document of 1949–1951 in these volumes that names Taiwan, kept the quote behind every code, and checked the codes in several ways. With the database a reader can count the arguments, date them and read them in one place. In short, we find the following. In 1949 the argument over a military commitment was even, at 13 documents for and 16 against before February 14, 1950 (45% for). The treaty removed one reason to stay out, the hope of a split between Beijing and Moscow. It did not change policy: in March and April Acheson tightened the restrictions on arms for Formosa. Plans for the fleet appeared from May 18, drafted by officials who expected the island to fall. The war turned those plans into orders. After June 25 the codes and the arguments both moved toward commitment, and military aid followed in fiscal year 1951.

## 2. The database

### 2.1 Sources

The FRUS series is published by the Office of the Historian as public-domain TEI XML. We used eight volumes: 1949 vol. VII (parts 1–2), VIII and IX; 1950 vol. VI and VII; and 1951 vol. VII (parts 1–2). We removed footnotes written by the modern editors, so every word we count was written in 1949–1951. The Indochina comparison in Section 4.4 also draws on FRUS 1951 vol. VI. For aid we used USAID's *US Overseas Loans and Grants* (the Greenbook), in a public backup prepared on August 9, 2022, because the official download was removed in January 2025.

Three sources outside FRUS test the rivals in Section 5. CIA estimates on Taiwan, October 1949 to May 1950, were read in archive.org copies of the CIA reading-room scans, because cia.gov did not open to our scripts; quotations were checked against the page images. The bound *Congressional Record* for 1950 came from GovInfo: we read all 239 Senate and House sitting days from January 3 to July 11 in full, and later days only where a GovInfo search for Formosa or Taiwan found a hit. Party was matched through Voteview. For the press we used 127,594 US wire stories of 1949–1951 from NewsWire (Silcock et al., 2024). These sources are counted or quoted, not coded for stance.

### 2.2 Tables

All tables sit in one file, `frus_taiwan_1949_1951.sqlite`, with CSV copies and a data dictionary.

- `documents` (7,176 rows): every dated document in the eight volumes, with volume, number, date range, heading, author, recipient, agency, keyword counts and a link to history.state.gov. A field `taiwan_set` marks 253 documents as `core` and 783 as `periph`.
- `document_text` (1,102 rows): the full text of the 1,036 Taiwan documents and a few others we read, such as Dulles's memorandum of May 18, 1950 (FRUS 1950 I, doc. 94).
- `stance_codes` (1,114 rows): one row per theme and stance found in a document, with the quote and the coding method.
- `mc_function` (426 rows): each military-commitment code classed as argument, restatement, assessment or miscoded.
- `argument_check` (137 rows): a strict second look at every code classed as an argument.
- `model_checks` (276 rows): Claude's re-code of the 253 core documents, made without the other labels and with the date lines removed.
- `human_review` (40 rows): passages coded by one human coder.
- `indochina_codes` (356 rows), `prc_codes` (266 rows) and `defensibility_codes` (654 rows): three comparison studies, described in Sections 4 and 5. In the first two tables a row is one code with its quote, not one document.
- `aid` (15 rows): obligations to Taiwan and South Korea, FY1946–1960, in constant 2020 dollars.
- `events` (25 rows): dated events with the FRUS document that records them, from NSC 37/5 (March 1, 1949) to Acheson's letter to Lovett of December 7, 1951.
- `codebooks` (4 rows): the rules given to the AI coders.

### 2.3 Selecting documents

A document enters the Taiwan set if its text, without footnotes, names Formosa or Taiwan. The 253 core documents name it five times or more. The 783 peripheral documents name it one to four times. Editorial notes are left out of both sets (three would otherwise have been core). FRUS gives undated documents a date range, so `documents` stores both ends. Analyses by month count a document only when both ends fall in the same month.

A count of mentions does not measure weight. NSC 48/2, which the President approved on December 30, 1949, names Formosa only three times, so it sits in the peripheral set (FRUS 1949 VII, part 2, doc. 387). Truman's statement of June 27 names it four times. Both were coded, but only once.

### 2.4 Coding

The coding framework is borrowed from TACIT (Theory-Anchored Coding with Interpretive Transparency), a qualitative coding tool built in our research lab and released on GitHub under the MIT licence (Chang, 2026). We kept its structure and rewrote its content, and we call the adapted version FRUScode. From TACIT we kept four parts: a codebook of themes crossed with two poles; for each theme, a definition, indicators for each pole and exclusion rules; a rule that every code must quote the sentence behind it, with each quote matched back to the document; and coding in fixed-length windows of text. We changed four things for this question. The themes: TACIT's built-in framework codes responsible innovation in four dimensions; we wrote five themes of US policy. The poles: Positive and Negative became Protect and Disengage. The rules: we wrote new exclusion rules for hard cases and revised them after two pilot rounds of 14 and 26 documents. The descriptors: each document also carries its period, volume type and agency. Google Gemini models did the coding through FRUScode.

The codebook has two poles. Protect means the passage favours or reports US action to keep Taiwan out of Communist hands. Disengage means it favours staying out or accepting the island's fall. Five themes say what kind of argument a passage makes: strategic value, military commitment, political support for the Nationalists, a link to Korea, and international solutions. Nine rules settle hard cases. Only US executive-branch officials count; senators do not. A warning about risk is never Protect. Restraining Nationalist raids on the mainland is not Disengage.

Every code had to quote the sentence behind it. Each core document was coded twice by gemini-3.5-flash-lite, once reading the text in 3,000-character windows and once in 8,000-character windows. When the two passes disagreed on the document's stance, gemini-3.5-flash decided. The two passes agreed on 203 of 253 documents. The peripheral documents were coded once, with the 3,000-character window.

All production coding was done by Google Gemini models through FRUScode, and these models saw the documents with their dates. The two other models used for checks in Section 3.1, gemma-4-31b-it and gemini-3.8-flash, also ran through FRUScode and also saw the dates. Claude (Anthropic) re-coded the core documents with the date lines removed: years and days were deleted from the first 400 characters of each document, but month names were left in. The human coding and the three comparison studies also masked dates. The strict argument check and the function coding of peripheral codes showed the coder each passage's date, so we do not describe them as date-blind.

All 2,310 quotes the production models gave were located in the source texts. Of these, 2,279 match word for word after normalising spaces and quotation marks; 31 contain small omissions or changed punctuation.

### 2.5 Querying

A reader can rebuild our main table with one query.

```sql
SELECT period, stance, COUNT(DISTINCT doc_id) AS docs
FROM stance_codes
WHERE theme = 'military_commitment' AND taiwan_set = 'core'
GROUP BY period, stance;
```

It returns 16 documents for and 37 against before February 14, 1950, 5 and 2 in the treaty window, and 76 and 15 after June 25. A second query splits those codes by function:

```sql
SELECT period, function, code, COUNT(*) AS codes
FROM mc_function
WHERE taiwan_set = 'core' AND function IN ('A', 'R')
GROUP BY period, function, code;
```

It shows 21 restatements against a commitment before the treaty and 39 restatements for it after the war. A third query lists every code for a commitment in the treaty window, with its heading and quote:

```sql
SELECT d.date, d.heading, s.quote
FROM stance_codes AS s
JOIN documents AS d ON d.doc_id = s.doc_id
WHERE s.theme = 'military_commitment' AND s.stance = 'P'
  AND s.date BETWEEN '1950-02-14' AND '1950-06-24'
ORDER BY d.date;
```

The third query returns nine rows. The first two, from a memorandum by Philip Sprouse of February 16, 1950, concern Nationalist bombing of the mainland and mines in the Yangtze, not the defence of Taiwan. A reader sees the error at once because the quote is in the row. That is the point of keeping quotes.

### 2.6 What the database cannot do

FRUS is a selection. The editors printed about 289 documents a month in these volumes from January 1949 to February 13, 1950, but only 54 a month in the treaty window. They cited unprinted papers more often in those months: 0.63 per printed document, against 0.20 before and 0.29 after. The rules printed in each volume's preface also let editors leave out opinions in despatches that the Department did not act on. Arguments that lost are therefore the most likely to be missing. FRUS is also a State Department series. State officials or missions wrote 206 of the 253 core documents. Defense and the Joint Chiefs appear mostly when their papers were sent to State.

The codes are AI codes. They record what a model read in a passage under our rules. The checks in Section 3 show where they agree with other models and with one human coder, and where they do not.

## 3. Checking the codes

### 3.1 Other models

We measured agreement with Krippendorff's alpha, the standard for content analysis (Hayes & Krippendorff, 2007). We also report Gwet's AC1, which is less affected when one category dominates (Gwet, 2008; Feinstein & Cicchetti, 1990). We use no other agreement statistic. Intervals are 95% bootstrap intervals over documents.

The two production passes agreed on 80% of core documents (alpha 0.68, AC1 0.75). After June 25 they agreed on 82%, but alpha fell to 0.50 while AC1 stayed at 0.79, because most post-war documents are Protect. A random sample of 50 core documents was re-coded by three models not used in production (Claude with date lines removed; the two others with dates). On document stance, Claude agreed with the final labels on 78% (alpha 0.66), gemma-4-31b-it on 68% (alpha 0.51) and gemini-3.8-flash on 86% (alpha 0.78). Claude then re-coded all 253 core documents in 14 batches, without access to the other labels and with the date lines removed. It agreed with the final stance on 74% of documents (alpha 0.57 [0.48, 0.65], AC1 0.67). All 276 of its quotes were found verbatim. A second Claude run on 50 documents agreed with the first on 92% (alpha 0.87).

Agreement on the theme that carries our result is higher. For codes in favour of a military commitment, Claude's alpha against the final labels was 0.67 on all 253 documents; for codes against, 0.71. The conclusion holds under each coder. With the production labels, the share of military-commitment documents coded for a commitment rises from 30% before the treaty to 84% after June 25. With Claude's labels it rises from 24% (9 for, 28 against) to 93% (51 for, 4 against).

A further check asked Claude whether each of the 446 production codes in the core documents was supported by its quote, read with about 800 characters of context on each side. It judged 241 (54%) supported, 121 (27%) not supported and 84 (19%) unclear. The same check passed 85% of Claude's own codes. The weak codes are mostly those only Gemini assigned: 23% of these 189 codes were supported. Removing the unsupported codes leaves the military-commitment split at 12 for and 28 against before the treaty and 57 for and 7 against after June 25, 30% to 89%. Code by code, then, the production pipeline is often wrong about the theme, but the result by period does not depend on the doubtful codes.

These are agreements between models. Models can share errors, especially models from one provider (Kim et al., 2025).

### 3.2 One human coder

One of us coded 40 passages in December 2026. Thirty-six were military-commitment codes drawn at random within each period and direction. Four were control sentences from core documents with no such code. Dates were masked and the order shuffled.

The human coder agreed with Gemini's direction on 33 of 40 passages (82%; alpha 0.72 [0.52, 0.88], AC1 0.75). Agreement with Claude's document-level direction was lower, 27 of 40 (68%; alpha 0.51 [0.27, 0.71], AC1 0.52). Six of the seven disagreements were about scope: Gemini coded a direction and the human coder judged that the passage held no US stance on military means. Claude also called all six "none". One example is a Dulles conversation of October 27, 1950, about Nationalist attacks on the mainland (FRUS 1950 VI, doc. 331); the codebook says such restraint is not Disengage. Only one disagreement was a direction flip. Livingston Merchant's memorandum of May 24, 1949 describes a "second course" of bolder action and warns that "it would implicitly commit United States Armed Forces to defend the Island if it came under assault" (FRUS 1949 IX, doc. 384). Gemini coded it for a commitment; the human coder read it as a warning against.

On whether a passage argues an open question, the human coder agreed with Claude, and separately with gemini-3.5-flash-lite, on 29 of the 30 passages the human coder gave a direction (97%; alpha 0.93, AC1 0.93 in both comparisons). The sample over-represents rare cells, such as codes for a commitment before the treaty, so it tests agreement, not population shares.

### 3.3 Weak spots

Document stance is the weakest measure. Against the final labels, alpha runs from 0.51 (gemma, 50 documents) to 0.78 (gemini-3.8-flash, 50 documents), and is 0.57 for Claude on all 253. Most disagreements sit at one boundary: whether a passage that reports US action is a stance or a background restatement. The function coding in Section 4 addresses that boundary directly.

The function labels for the peripheral documents are weaker. When 25 core codes were mixed unmarked into the peripheral batches, the new labels matched the core labels on 16 of 25 (alpha 0.43). We therefore lean on the strict argument check, which re-read all 137 argument codes under one rule.

Date masking hides the date line, not the content. Given 50 masked packets, Claude placed all 50 in the right period (before the treaty, treaty window, after the war) from clues such as "Nanking still capital" or the Seventh Fleet. A model that knows the 1950 turn could code toward it. The coders still found 13 documents arguing for a commitment before the treaty, which runs against the textbook story. This is a weak defence, since the strict argument check itself saw the dates.

## 4. Findings in time order

### 4.1 1949: an even argument

In 1949 the case for military help to Taiwan was made inside the government and lost. The strict argument check counts 13 documents arguing for a commitment and 16 against before February 14, 1950 (45% for). By half-year the split was 4 for and 6 against in January–June 1949, and 9 for and 10 against from July 1949 to February 13, 1950.

The Joint Chiefs moved during the year. In February 1949 they judged that "some form of military support should be made available now" (FRUS 1949 IX, doc. 314). In March they wrote that "any overt military commitment in Formosa would be unwise at this time" (doc. 320). In December they recommended "A modest, well-directed, and closely-supervised program of military aid to the anti-communist government in Taiwan" (doc. 488). They never asked for US forces. At a meeting on December 29, Acheson recorded that "there was no intention to send combat troops into Formosa" (doc. 490).

The consulate in Taipei argued for small, practical help. On November 9, 1949, Consul General Macdonald reported that the service attachés agreed "nothing resembling JUSMAG is needed here" and proposed instead "A few carefully selected advisers" (doc. 452). In December the consul doubted that anything short of "outside force" could move the Generalissimo (doc. 483).

The State Department argued against, mostly in documents that name Taiwan fewer than five times. Charlton Ogburn wrote on November 2 that "We should not seek to detach Formosa from the Communist-controlled mainland either by the application of force" (FRUS 1949 IX, doc. 176). Livingston Merchant's memorandum of December 1 was titled "If Formosa Falls" (doc. 464). On December 28 Walton Butterworth warned that "U.S. prestige, if not U.S. military forces, would be nailed firmly to the mast of a discredited regime" (doc. 489). Acheson gave his own reason on December 29. The friction between Beijing and Moscow was "our one important asset in China" (doc. 490). Staying out of Formosa protected it.

NSC 48/2, approved on December 30, settled the question for State. It kept to denying Formosa "through diplomatic and economic means" and cited the Joint Chiefs' view that "the strategic importance of Formosa does not justify overt military action" (FRUS 1949 VII, part 2, doc. 387).

### 4.2 January 5, 1950

The President made the decision public on January 5, 1950. That day Acheson told Senators Knowland and Smith that "anything further than that by way of increased military assistance or military advice is regarded as unnecessary on our part" (FRUS 1950 VI, doc. 127). A week later, in his Press Club speech, he drew a defence perimeter that left out both Korea and Taiwan (Matray, 2002).

Telegrams then repeated the line, and the function coding records them as restatements. Of the 53 core military-commitment codes before February 14, 1950, 22 restate the policy of the day and 21 of these are against a commitment. On October 28, 1949, for example, the consul was told to inform Chiang that "The US Govt does not intend to commit any of its armed forces to the defense of the Island" (FRUS 1949 IX, doc. 438). Only 23 of the 53 codes argue an open question, 13 for and 10 against. (These are core codes before the strict check; the 13 for and 16 against in Section 4.1 are documents that passed the check, core and peripheral together.)

### 4.3 The treaty and the wedge

The Sino-Soviet treaty was signed on February 14, 1950. Attention to Taiwan did not rise after it. In FRUS 1950 vol. VI, Taiwan appears in 21 of 92 documents from January 1 to February 13 (22.8%), in 35 of 221 in the treaty window (15.8%) and in 166 of 486 after June 25 (34.2%).

What the treaty removed was a reason. We coded US attitudes to the Chinese Communist regime in a separate sample: 25 random US-authored documents per quarter, 300 in all, that name the regime at least twice. Claude coded them with dates masked under a second codebook (accommodate or confront); a second Claude model re-coded 60 of them (alpha 0.82). The argument that restraint might split Beijing from Moscow appears in 15 of 113 documents before the treaty (13%). It appears in none of the 31 documents of the treaty window and in 7 of 156 after June 25 (Fisher's exact test, 15 of 113 against 7 of all 187 later documents, p = 0.005). The last pre-treaty instance is dated February 2, 1950 (FRUS 1950 VI, doc. 152). The seven later cases are mostly from 1951 and speak of splitting the two by pressure, not restraint.

The written dismissal came in June. On June 2, 1950, Charlton Ogburn concluded: "Reports of deviationism among the Chinese Communists on the Titoist model should be discounted. No break between Peiping and Moscow is in the offing" (FRUS 1950 VI, doc. 185).

The wider attitude to Beijing did not turn at the treaty. In the same sample the share of documents that accommodate rather than confront falls from 46% before the treaty to 30% in the window, 36% from June to October 1950 and 23% from November 1950. The best single break is August 1951 (permutation p = 0.022). Neither February nor June 1950 stands out. The treaty took away one argument for staying out of Taiwan. It did not make Washington hostile to Beijing.

### 4.4 Spring 1950: Taiwan tightens while Indochina turns

In March and April Acheson enforced the January line more strictly than the statement required. On March 7 he told Defense Secretary Louis Johnson that the Department was not issuing export licences for 25 Sherman tanks and 25 F-80 jet fighters for Formosa (FRUS 1950 VI, doc. 161). On April 14 he wrote that the President "intended to preclude the further supply" of military goods from US stores beyond the grants already made (doc. 166). On April 26 Rusk passed on new requests from the service attachés "for background", because the January statement "does not contemplate the supplying of military aid to the National Government in Taiwan beyond the scope of present programs" (doc. 172). FRUS prints no memorandum or letter by Acheson himself on Formosa between April 14 and June 24.

In the same weeks the same Secretary moved on Indochina. A State working group wrote on February 1, 1950 that "The United States should furnish military aid in support of the anti-Communist nationalist governments of Indochina" (FRUS 1950 VI, doc. 457). Acheson recommended immediate military assistance to the President on March 9 (doc. 20). The President approved funds from military stocks for Indochina on May 1 (doc. 507).

We coded the Indochina record with a codebook that mirrors the Taiwan one. Claude coded, with dates masked, all 354 US-authored documents of 1949–1951 that name Indochina three times or more (the 1951 documents come from FRUS 1951 vol. VI). A second Claude model re-coded 60 of them (military commitment, alpha 1.00 for codes in favour and 0.87 for codes against). Here we count documents with a military-commitment code, and we leave out the 22 documents coded both for and against. On that count the share for a commitment was 3 of 8 before the treaty (38%), 18 of 23 in the treaty window (78%) and 42 of 49 after June 25 (86%). If the two-way documents are counted on both sides, as in the Taiwan count of Section 2.5, the shares are 4 of 10 (40%), 21 of 29 (72%) and 60 of 85 (71%). Either way the rise comes in the treaty window, not after the war. The best single break falls in March 1950 (month-block permutation p = 0.005, on the first count). For Taiwan, counted the same way, the treaty window up to May 15 holds one coded core document, and it is against (FRUS 1950 VI, doc. 172). Spring 1950 hardened US policy in Southeast Asia without a war. The hardening did not reach Taiwan.

### 4.5 Late May: plans drafted by people who expected the fall

From April the reports from Taiwan grew darker. On April 17 Rusk sent Acheson the CIA's reappraisal: "The fall of Taiwan, before the end of 1950, still seems the most likely course of future developments" (FRUS 1950 VI, doc. 169). Then the Nationalists left the Chusan islands. On May 17 the chargé in Taipei, Robert Strong, cabled his and the attachés' view: "fate of Taiwan sealed, Communist attack can occur between June 15 and end July" (doc. 177).

The next day John Foster Dulles wrote a memorandum on the world position. The Department had announced his appointment as Consultant to the Secretary of State on April 6, 1950, and it took effect on April 19 (editorial note, FRUS 1950 VI, doc. 701). "This series of disasters can probably be prevented if at some doubtful point we quickly take a dramatic and strong stand that shows our confidence and resolution" (FRUS 1950 I, doc. 94). Formosa was his choice of place. "If the United States were to announce that it would neutralize Formosa, not permitting it either to be taken by Communists or to be used as a base of military operations against the mainland, that is a decision which we could certainly maintain, short of open war by the Soviet Union" (ibid.). The memorandum cites no advice from Defense or the Joint Chiefs. Rusk, Assistant Secretary for Far Eastern Affairs since March 28, 1950, used the same text in a draft for Acheson on May 30 (FRUS 1950 VI, doc. 183).

A memorandum by John Howe of May 31 records the plan and its limits (FRUS 1950 VI, doc. 182). Chiang would be told "that (a) the fall of Formosa in the present circumstances was inevitable", that the United States would do nothing to help him prevent it, and that his only course was to ask for a UN trusteeship. The United States would back the trusteeship "and would ready the fleet to prevent any armed attack on Formosa while the move for trusteeship was pending". The circle was small: those at the meeting, "plus Dulles, constitute the only ones who are aware of this move". The work was unfinished, "limited by not having any appraisal of the possible consequences" of using force.

Defense moved on a separate track. In its notes on a State–Defense meeting of May 25, Defense recorded as agreed that "every step should be taken within existing United States policy to provide assistance to the Chinese Nationalist Government on Formosa" (FRUS 1950 VI, doc. 181). That meant export licences, not the fleet.

These plans did not yet bind Acheson. Accinelli, reading unprinted papers, finds that Acheson "was clearly at this point not looking to military action" and that on June 9 Rusk "backed away somewhat from intervention" (Accinelli, 1996). Rusk's memorandum of June 9 is cited in an editors' footnote to Howe's memorandum but not printed.

In the counts, the late-May papers are most of the treaty window. All four core documents that argue for a commitment between February 14 and June 24 date from May 29 or later. Three trace to the Dulles–Rusk circle: Rusk's draft, Howe's record and Dulles's cable of June 22 from Tokyo, sent through the political adviser Sebald, which reports MacArthur's memorandum (FRUS 1950 VI, doc. 194). The fourth is the Defense record of May 29. With the peripheral documents, arguments in the window run 4 for and 3 against. From February 14 to May 28 the check finds 0 for and 2 against.

### 4.6 June 25: Blair House

On the evening of June 25, at Blair House, Acheson put the plan to the President. Jessup's record reads: "He next suggested that the President should order the Seventh Fleet to proceed to Formosa and prevent an attack on Formosa from the mainland. At the same time operations from Formosa against the mainland should be prevented" (FRUS 1950 VII, doc. 86). He added that "the United States should not tie up with the Generalissimo" and that "the future status of Formosa might be determined by the UN" (ibid.). This is the Dulles–Rusk plan without the trusteeship and without Chiang. It is also the first printed sign that Acheson had changed his mind.

Truman's statement of June 27 kept both halves. It ordered the fleet "to prevent any attack on Formosa" and called on "the Chinese Government on Formosa to cease all air and sea operations against the mainland" (FRUS 1950 VII, doc. 119). The new part was the reason: occupation of Formosa "would be a direct threat to the security of the Pacific area and to United States forces performing their lawful and necessary functions in that area" (ibid.). The war supplied that justification.

### 4.7 After the war

After June 25 the codes swing. Among core documents, the share of military-commitment codes in favour rises from 30% before the treaty (16 for, 37 against) to 84% after June 25 (76 for, 15 against).

Most of that swing is restatement. Of the 91 core military-commitment codes after June 25, 44 restate the new policy, and 39 of these are for a commitment. Before the treaty, 21 of 22 restatements had been against. A telegram of August 26, 1950 shows the type: the President's statements and Ambassador Austin's letter to the Security Council "continue to represent our policy. There have been no changes" (FRUS 1950 VI, doc. 266). A restatement counts what Washington had decided, not what officials argued.

The arguments turned too. Under the strict check, documents that argue the question went from 13 for and 16 against before the treaty (45%) to 44 for and 7 against after June 25 (86%; Fisher's exact test, p = 0.0002). From June 25 to November 25, 1950 the count is 16 for and none against. Six of the seven later arguments against concern limits or the form of aid. On January 30, 1951 General Bradley said: "we do not want to commit ground forces to the defense of Formosa" (FRUS 1951 VII, part 2, doc. 16). In March 1951 a State official doubted that even a standard advisory group would suit Formosa (FRUS 1951 VII, part 2, doc. 48). Only one, from Arthur Emmons on November 28, 1950, argued that the fleet should be withdrawn (FRUS 1950 VII, doc. 890), and Emmons wanted it withdrawn so that the Nationalists could act: two sentences later he wrote that they "should forthwith be given a maximum of U.S. military aid". The check's "against" code for this document is doubtful. Officials also warned against widening the war, which the codebook does not count as an argument against. On July 31, 1950 Acheson told Johnson that "If we or the Chinese Nationalists should now precipitate hostilities between Formosa and the mainland", Chinese intervention would grow more likely (FRUS 1950 VI, doc. 231). The debate moved from whether to defend the island to how far.

China's entry into the war did not move the share again. With all 1,036 documents, 80% of military-commitment codes were for a commitment from June 25 to November 25, 1950 (74 for, 19 against), and 79% after (92 for, 24 against; Fisher's exact test, p = 1.0).

### 4.8 Aid follows in fiscal year 1951

The Greenbook records no US military aid obligations to the Nationalist government in FY1948, FY1949 or FY1950. A US fiscal year then ran from July to June. Military obligations of $80.9 million in current dollars appear in FY1951, the year that began on July 1, 1950. In the `aid` table, which uses constant 2020 dollars, this is $675.9 million. Military obligations then rose each year, to $385.1 million in FY1955 (current dollars). Aid is reported by year, so it cannot separate June 1950 from any other month of FY1950. It can show that money did not move before the war. Jacoby (1966) remains the standard study of what the aid did, and Gray (2014) compares it with aid to South Korea and South Vietnam.

## 5. Rival explanations

### 5.1 A change of writers

The mix of writers did change. Mission reports fell from 42% of core documents before the treaty to 27% after June 25. The military wrote no core document before the treaty in the raw agency field, and 8 after the war. If new offices simply brought new views, the swing would be a change of writers.

It is not. We split the change in the share for a commitment into a part within each agency and a part due to the agency mix. Within-agency change accounts for 95% to 113% of the rise, in every version we tried: core and all documents, all codes and arguments only, and two agency groupings. Adding agency fixed effects to the clustered logistic regression barely moves the odds ratio for the post-war period (core: 11.7 without, 11.9 to 12.8 with). Inside the State Department, military-commitment codes went from 8 for and 24 against before the treaty to 42 for and 8 against after June 25 (p < 0.001).

One part of the story is about people. The late-May turn inside State came from two officials in new posts, Rusk and Dulles. Inside an agency count, both are simply "State". What changed in late May was who was working on the Far East file, not the view of the Department as a whole. After June 25 the arguments for a commitment came from many writers. Of the 25 core argument codes in favour, 13 came from State, 4 from missions, 3 from the military, 2 from the NSC or CIA and 3 from the White House.

### 5.2 Pentagon and MacArthur pressure

A second rival holds that the military pushed State into the May plans. The printed record does not support it. Military pressure existed and some came first. The Joint Chiefs recommended aid and a survey in December 1949. The service attachés in Hong Kong and Taipei asked for supplies in April 1950. Defense's notes on the State–Defense meeting of May 25 record agreement on "every step ... within existing United States policy". None of these papers asked for the fleet or for neutralization.

Some military voices pointed the other way. On April 24, 1950 Admiral Forrest Sherman, the Chief of Naval Operations, said "that Formosa could probably be written off during the next six months" (FRUS 1950 VI, doc. 708). On May 6 Johnson reserved his position "Pending a review of the United States military position with regard to Formosa" (doc. 175). The Dulles memorandum of May 18 never uses the words Defense, Joint Chiefs, JCS, MacArthur or Pentagon. Howe wrote on May 31 that Rusk's papers lacked any appraisal of the military and political consequences of using force. MacArthur gave copies of his memorandum of June 14 to Johnson and Dulles in Tokyo; the first printed report of it to State is Dulles's cable of June 22 (doc. 194), after both State plans. General Bradley read it at Blair House on June 25 (FRUS 1950 VII, doc. 86).

The gaps are real. FRUS does not print the Joint Chiefs' reaffirmation of their survey recommendation on May 4, 1950, known only from MacArthur's memorandum. It does not print MacArthur's estimate sent to the Joint Chiefs on May 29 or Johnson's letter to Acheson of February 14. The Defense review announced on May 6 is missing too. The dissents of Army, Navy and Air Force intelligence from the CIA estimate of March 1950 are not in FRUS either. We found them in the CIA's own release (Section 5.3). They argue about the odds and timing of an invasion, and none asks for US action. The printed record shows parallel tracks: military requests for aid, and a State plan for the fleet made on State's own reasons. Pentagon files could change this.

### 5.3 A new belief that Taiwan could be held

A third rival holds that Washington protected Taiwan because, after the Nationalists left Hainan and the Chusans, it judged the island defensible. We took every sentence in 886 Taiwan documents of 1949–1950 that names the island and an assessment word: 654 sentences. Claude coded each, with dates masked, as "falls", "holds", "uncertain" or no assessment. A second Claude model re-coded 60 and agreed on 58 (alpha 0.84).

The assessments grew darker, not brighter. From April 16 to June 24, 1950, US officials' assessments, counted by document, run 6 "falls", 2 "uncertain" and 1 "holds". On April 26 Rusk reported the attachés' view that "the chances for a successful defense of Taiwan by the Nationalist Government are very slight" (FRUS 1950 VI, doc. 172). The plans of late May were drafted by people who expected the fall within weeks. After June 25 the balance changed to 8 "falls", 13 "uncertain" and 12 "holds", mostly on military grounds. The assessments brightened after the fleet was sent, not before. The cells are small, so this is a qualitative check backed by counts, not a test with statistical power.

The CIA's estimates show that not every office shared this gloom. In October 1949 the intelligence offices of State, the Army, the Navy and the Air Force all concurred in ORE 76-49, which forecast that Taiwan "probably will be under Chinese Communist control by the end of 1950" (CIA, ORE 76-49, October 19, 1949). By March 1950 they had split. ORE 7-50 of March 20 judged that the Communists could seize Taiwan "during 1950, and will probably do so during the period of June-December" (p. 1). State concurred; the three services each dissented in writing. Army intelligence held that the estimate "overemphasizes and misrepresents the extent of internal disaffection and subversion in Taiwan" (Enclosure A, p. 11). The Office of Naval Intelligence found that "the Chinese Nationalist capabilities to resist an invasion of Taiwan are underestimated" (Enclosure B, p. 13). Air Force intelligence expected that "the lack of naval and air power will delay the Communist assault against Taiwan until late 1950 or early 1951" (Enclosure C, p. 15). FRUS records that Defense dissented but does not print the dissents (FRUS 1950 VI, doc. 169). The CIA's informal reappraisal of April 10 allowed that "a somewhat longer survival" of the regime "should not be excluded" (para. 8). Intelligence Memorandum 292 of May 11, written after Hainan, dropped that hedge and called the Nationalist improvement "more apparent than real" (para. 2).

So Washington was not of one mind: in spring 1950 the service intelligence offices were less gloomy than the CIA and State. But they argued mostly about timing. No dissent says Taiwan could hold indefinitely without US help or asks for US action, and on April 24 the Chief of Naval Operations said Formosa "could probably be written off during the next six months" (doc. 708). We found no paper in which a policymaker acted on the dissents. They qualify the claim that all of Washington expected an early fall; they do not support the rival.

### 5.4 Pressure from Congress and the press

A fourth rival holds that domestic pressure, led by the China bloc in Congress, pushed the administration toward Formosa. If so, pressure should have risen before the late-May plans. Table 1 gives the pages of floor proceedings that name Formosa per 100 printed pages, and the number of members who named it.

Table 1. Formosa in the *Congressional Record*, 1950 (floor proceedings)

| Period | Senate pages per 100 | Senate members | House pages per 100 | House members |
|---|---|---|---|---|
| Jan 3–Feb 14 (to the treaty) | 10.6 | 29 | 4.7 | 34 |
| Feb 15–May 17 (to the Dulles memorandum) | 1.7 | 14 | 0.6 | 10 |
| May 18–Jun 24 (Dulles and Rusk plans) | 0.5 | 5 | 0.8 | 3 |
| Jun 25–Jul 31 (war, Seventh Fleet) | 5.8 | 24 | 4.2 | 24 |

Floor attention peaked in January 1950, in the debate over the President's statement of January 5, and was lowest while Dulles and Rusk wrote their plans: between May 22 and June 24 the Senate named Formosa on four sitting days. In the spring a few Republicans, led by Senator William Knowland, kept the subject alive. From February 15 to June 24 Republican senators account for 31 member-days (one member naming Formosa on one day) and Democrats for 7. On March 10 Knowland asked: "Is it in the best interests of the free world to permit Formosa and Hainan Islands to go down the drain?" (*Congressional Record*, vol. 96, p. 3184). On June 22 Representative Fred Crawford (R-MI) was reacting to the executive, not pushing it: "if we can believe the press reports of yesterday the defense arms of Government are now coming to the conclusion at a very late hour that Formosa is an extremely important piece of land" (p. 9091).

The wire news follows the same course. Formosa appears in 50.5 of every 1,000 wire stories in January 1950 and in 13.7 to 17.5 in March, April and May. Among wire stories that name Formosa, the share that also mention Congress or senators falls from 22.6% before the treaty to 4.6% between the treaty and the war.

Congressional and press attention to Formosa did not rise before the late-May plans. If Congress mattered, it was through the January fight, which these counts cannot weigh. The text is OCR, committee hearings are not in the Record, and a count shows how often Formosa came up, not how hard members pressed. After July 11 unread days count as pages without a mention, so late-July rates may be slightly low; on the fully read days of June 25 to July 11 the Senate rate was 10.5 and the House rate 4.0.

## 6. Discussion

### 6.1 The treaty removed a reason; the war supplied the occasion

Both dates matter, for different things. The treaty took away a reason to stay out. Acheson's case against a commitment in December 1949 rested on the hope of a split between Beijing and Moscow, and that hope leaves the coded sample at the treaty. But removing a reason is not making a decision. For four months after the treaty, Acheson's own letters held the January line more tightly than before. When the plan for the fleet appeared, it came from two officials in new posts, it was known to a handful of people, and it assumed the island would fall. The war supplied the occasion. On June 25 Acheson adopted the plan within hours; on June 27 the President announced it; in FY1951 the money followed.

This is close to Lin's account, in which informal American help reached the island in the spring of 1950 and the war was the decisive change (Lin, 2012). It also fits Chen Jian's evidence from the other side. Chinese Communist military planners believed that the United States would need at least five years to be ready for major operations in the Far East, a view that Acheson's public exclusion of Taiwan and South Korea in January 1950 strengthened (Chen, 1992, p. 23). After June 25 the leadership "quickly decided to postpone the PLA's Taiwan campaign plan to focus on Korea" (Chen, 1992, p. 26). The war changed Beijing's calendar as well as Washington's policy. Our counts measure only the second.

### 6.2 What a document count can show

A count of codes mixes two things: deliberation and implementation. Before a decision, officials argue. After it, they restate and carry it out. The raw swing from 30% to 84% mostly measures implementation: 39 of 44 post-war restatements were for a commitment. The argument counts measure deliberation, and they turned too, from 45% to 86% for. Without the function coding, a reader would mistake a new policy for a change of mind. Without the argument check, a reader would miss that the debate itself became one-sided.

The counts cannot say why individuals changed. Acheson's change is visible only as a gap between April 14 and June 25. Nor can counts weigh a short decisive paper against a long report. NSC 48/2 is one peripheral document. The counts give the timing and the balance. Close reading of the few documents that decided, such as NSC 48/2, the Dulles memorandum and the Blair House record, gives the reasons.

### 6.3 Indochina as a comparison

Indochina shows that spring 1950 could harden US policy without a war. The same Secretary, in the same months and the same FRUS volume, asked for military aid to Indochina in March and saw it approved on May 1. The coded break falls in March 1950. For Taiwan the same months bring tighter restrictions. Taiwan therefore had reasons of its own against a commitment: Chiang, the January statement and the wedge toward Beijing. One more difference we did not test is that aid to Indochina went through France, a NATO ally. The comparison makes the claim narrower. The war did not overcome a general reluctance to commit in Asia; it overcame objections specific to Taiwan.

## 7. Limits and further work

Our checks are agreements among models and one human coder. The next step is more human coding: two readers, without dates, coding the same stratified sample, with agreement reported as alpha and AC1. The function labels need this most, since two Claude runs agreed on only 16 of 25 test passages.

The Defense side is thin. The missing papers listed in Section 5.2 are in Defense and Joint Chiefs files, not in FRUS. Until they are read, the Pentagon rival is not supported in print, but it is not ruled out.

The Nationalist side is absent. FRUS shows what Chinese officials said to Americans, and our rules exclude it from coding. Nationalist government archives and the papers of its diplomats would show what Taipei asked for and when.

Congress enters the coded database only through the executive; the codebook excludes senators by design. Section 5.4 counts floor mentions but does not code what members argued. Coding the floor debate, and reading the Foreign Relations Committee's executive sessions, would measure the domestic debate that Christensen (1996) places at the centre of Truman's China policy. The papers behind the service intelligence dissents of March 1950 were not found.

Our window is 1949–1951 and eight volumes. Thirty-five documents outside these volumes name Taiwan five times or more. Coded once, they leave the stance shares almost unchanged, but they were not double-coded.

## 8. Data, code and AI use

### 8.1 Data and code availability

This repository holds the database (`data/frus_taiwan_1949_1951.sqlite`, the same tables in `data/csv/`, and `data/DATA_DICTIONARY.md`), the browser in `docs/`, and the build scripts in `scripts/`. Notes, counts and scripts for the CIA estimates and the Congressional Record are in `research/cia_estimates/` and `research/congress_formosa/`; the wire-news counts are in `research/newswire_formosa.md`. FRUS TEI XML is public domain and available from the Office of the Historian. The Greenbook backup is public. The scanned CIA documents are on archive.org at the addresses in the references.

### 8.2 AI-use statement

AI did the coding. Google Gemini models (gemini-3.5-flash-lite and gemini-3.5-flash), run through FRUScode, made the production stance codes; they saw the documents with their dates. Claude (Anthropic) re-coded the core documents with the date lines removed, classed each military-commitment code by function, ran the strict argument check, and coded the Indochina, Beijing-attitude and defensibility studies. Other Google models (gemma-4-31b-it, gemini-3.8-flash), also run through FRUScode with dates, re-coded a 50-document sample. One human coder judged 40 passages. No other coding in this article is human coding. Agreement is reported only as Krippendorff's alpha and Gwet's AC1. Claude also helped write the code, run the analyses and draft this text, including the scripts that counted Formosa in the Congressional Record and the wire stories; those counts are keyword matches, not stance codes. Every number was taken from the project's output files, and every quotation from FRUS was checked by script against the document text in `document_text`. Quotations from CIA documents were checked against the page images of the scans, and those from the Congressional Record against the OCR text.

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
