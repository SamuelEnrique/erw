"""Chain 940 (session 26023): the hand settlement of kept rows two eye reads judged differently, on table131
(runs/c940/settle_verdicts.py imports HAND). Each group gives one verdict and its reason, by the Known limits list and the
open questions of docs/reviews/review-2026-12-17-large-load.md as they stand at C940-297.
"""
GROUPS = [
    ("not sure", "Q4 is open: NorthWestern's development agreements read under agreement (earlier reads, before Q4 was raised, said right)",
     "c46f11852f8a828a 0ccda00ba64636fd 88c0eabb66e630e1 c60a86fa91c1b62f 6891c526972fdb23 ec2b21392c9441fc d3ffd0f851a59063 "
     "37d26d964bcdf242 51be7fc19f9f0b46 0e1abceef420dc94 4ebdf7e95c712f94 598cc43caccb17fb 2da893f7b8f7064d 1c8dbee76c17b2c4 "
     "0e6101760b6da2ab dccae3bfbf9d36f9 b75d4629ca58c44b 6ec899da31accfc9 c05a473eb9d3d4fc 5e1b03dcf751576f 387fd48660a51d6a "
     "e6fbbd170ceab320 13f971882cf9aa32 089e485fe4c30257 e1547e266e439326 2c5a47c8abeec348 "
     # rows every read called right, all before Q4 was raised
     "52645c5832062f81 c4ecd8e20d537995 962e0806a0cdf0a8 e5b9f129351fa8a1 f23b343f507cf4e2 dd71ad1b1b0070b0 197adde3f55214db "
     "ad82d2dfb2e11440 c68a7e799e9fd077 f3ed1a5e995b9b59 95b240e4184d4348 b9e0dde7dad9ff9b d5760416d8900ede e0e4ca9156de4221 "
     "376e1c2e40569f17"),
    ("not sure", "Q6 is open: AES's 310 MW (earlier reads, before Q6 was raised, said right)", "aa82285eab035df0 3a8ccd88571c5b1f 10edf1e4c43ceb90"),
    ("not sure", "Q5 is open: NextEra's 16.5 GW", "b95f35869f67adb3"),
    ("known limits", "listed: a place named only by its city, or a slide naming no state, gives no state (WEC's Port Washington and I-94 copies)",
     "cf737b8673b881e5 4f56664e592513cb 63bf604b4c0ed497 e2c10734d1891564 2193db32e7c413d3 52d45fa460ee384e 306d1f2561ca7086 "
     "d22cfd6cafb7595b af3736c8adb46426 51da5f3b49efb148 b88fd445144ea358"),
    ("known limits", "listed: a place named only by its city, or a slide naming no state, gives no state (NorthWestern's slides of announced customers)",
     "cd7d33558cc26036 08943f5500b648ec 4500a5972f6cb5fd b7b79290d268903b de716dd18ddcb361 d00f8604b3d2868b"),
    ("known limits", "listed: a place named only by its city gives no state (CenterPoint's decks naming only Houston; Alliant's 'QTS Madison site')",
     "31ec9a59a25c436b f46a56b5a237ecaa 09e2fe4b43b18d54 a4d3c561a9a6aa57 c38ace06bf67cae4"),
    ("known limits", "listed: a slide naming no state gives no state (the merger deck's FPL 8 GW and Dominion VA's 51 GW)",
     "a3155b4e6b76dd93 92fff75e8f4cf644"),
    ("known limits", "listed: a data-center company named without 'data center' (WEC's footnotes naming Microsoft and Oracle, WEC's Microsoft 500 MW)",
     "c93cfec2e64c4914 a323b6dd9fd365da 50298c1c2edae985 5f4f0e4b4c694811"),
    ("known limits", "listed: ERCOT's Batch Zero classes are read by the words nearest each figure (base load and studied load read asked)",
     "51f28cb907cb442e d36410c80e4f7fcf 689f5a13880c171a a491675d393746b4 08315d66248ced86 19ce3c03e20c36fb"),
    ("known limits", "listed: a chart of cumulative energization by year (CenterPoint's ~13 GW of 28 July 2026)", "83ac84fbb24b2f52"),
    ("known limits", "listed: a chart's values with no label in the text are read by the words nearest them (CMS's pipeline and new-load charts)",
     "1fa4d4b24071626e 2d6e758ed5b921bc ed1b292daada57fe 915f3203b5c3df5f 421996eb4e6a12e1 fbb93210e8b36599 "
     "01c607a4766476ef 4838de7a6f89377d 8549a14bae1df509 618240a76382e99f"),
    ("known limits", "listed: two items of one chart with the same value (CMS's two '100 MW signed YTD')", "10160fa8a8ef6122"),
    ("known limits", "listed: Oncor's request chart of 3 March 2025, labels set apart from values", "a9e50cfe2d073608 410807efaf450ba5"),
    ("known limits", "listed: slides whose text runs together (Oncor's slides of 2 April and 6 August 2024; the 5 GW of 5 November 2026 takes the next label's 'Potential')",
     "8775dcfd2d9fa2cd 673e79cb737ae032 6a3c912b0c7e0ff0"),
    ("right", "C940-316: the 4 GW of DTE's '3-4 GW' reads its own 'opportunities' (decks of 5 December 2025 and 17 February 2026), as the "
     "deck of 7 November 2025 settled right does; the listed limit is of the rows whose 4 GW reads 'discussions' from the bullet before (until C940-316 "
     "settled here as that limit)", "1177fa7f3ab54ae6 adfe9fd87a8aec2c"),
    ("known limits", "listed: a figure's kind can come from the next bullet (FirstEnergy's +17,500MW)", "532cb8f5a27a2b8d"),
    ("known limits", "listed: between two figures, the words up to the last comma go to the earlier one (FirstEnergy's ~4 GW, C940-280)", "4e70c6c6650f942b"),
    ("known limits", "listed: a sentence whose company is named only before it (PPL's 2,000 MW of 28 February 2025)", "e0362dff6c1d474a"),
    ("known limits", "listed: a slide's state named anywhere on the slide (Black Hills's 3 GW+ takes WY from 'Ready Wyoming')", "3f0f8f49d15903f0"),
    ("known limits", "listed since C940-297: a figure after a legend of two stage labels is not stated (FirstEnergy's 14,365 MW, C940-72; the deck's bars say pipeline)",
     "5a95dfbc2a3978d2"),
    ("known limits", "listed (C940-153, C940-188; C940-454): Black Hills's 3 GW pipeline of 4 February 2026 takes WY from the tariff its "
     "600 MW is served under (the release's 'through our innovative tariff in Wyoming', the slides' footnote 'Large Power Contract "
     "Service (LPCS) tariff in Wyoming'), as the copy of 5 November 2025 takes it from 'Ready Wyoming': neither says the pipeline is "
     "in Wyoming; reads before C940-454 called both right", "4fdaeaf4c6b74d9a 9679ae354683e1c9"),
    ("right", "the method's rule, not a limit: a range keeps its upper figure and says so (DTE's 5-6 GW); eye reads 93 and 96 called it a Known limit, which the list does not hold",
     "1ad54a986f4bbaf5 5fab78783f76a641"),
    ("right", "not stated by the method (mend 52, C940-72): Oncor's 5.2 GW of medium load forecast data; eye reads 76, 90 and 96 called it a listed Known limit, which the list does not hold",
     "061335308c48a9f6"),
    ("right", "not stated, as the release's 'expecting' gives (mend 52, mend 106); TX from the filer", "49673432cd109f4f"),
    ("right", "Wisconsin Electric's copy takes WI as the filer; eye read 93's 'no state' does not fit the row", "cc4557e862fe9c14"),
    ("right", "the merger slide's 132 GW and 21 GW read another body's, asked, since mend 116; the slide's template text runs through it, "
     "but eye reads 56, 57, 75 and 76 called that a Known limit, which the list does not hold (C940-299)", "84074f33c0dd38bf dd91eda334db438f"),
    ("known limits", "the blind second read (eye read 100, C940-301) found a listed Known limit the one earlier read had called right: WEC's Microsoft 500 MW, "
     "DTE's 3-4 GW, WEC Energy Group's Port Washington copy with no state, CenterPoint's deck naming no state", "8146ac1a28064dbd 3a059894b872af7c 82e1b66d4856273b c70ab2788f2a3d78"),
    ("known limits", "listed (C940-229, C940-315): CenterPoint's figures of Houston whose words, or the text read before them, name only Houston, so no state; "
     "the same sentence's 3.5 GW and the same chart's 60 GW were already settled so, and eye reads before C940-315 called these right", "7f6cdd77aa129f87 238fcf0eb13eb412 d95f081d3a5aaf02"),
    ("known limits", "listed (C940-316): ERCOT's Batch Zero classes are read by the words nearest each figure, and Oncor's 'base load' figures read "
     "asked; the other copy of each figure (27 GW of 6 August 2026, 24 GW of 5 November 2026) and the slide's 14 GW were already settled so",
     "7a400d07db283ebf 0135840eb8d18ca2 9b8e89a6173dc62f"),
    ("known limits", "listed (C940-316): a data-center company named without 'data center' (WEC's footnote 'Microsoft/SE WI 3,200 MW' of 6 November 2026, "
     "the same footnote whose copy of 4 December 2026 was settled so)", "86c49e22f6ed0613"),
    ("known limits", "listed (C940-326): CMS's 'New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion Global EV Battery Manufacturer' "
     "(27 October 2022) reads not data centers from the next entry's label, a slide whose text runs together (C940-202 listed it among CMS's chart "
     "columns; reads 82 and 100 judged its status only)",
     "e0824b74f4f00119"),
    ("known limits", "listed (C940-323): WEC's 'Demand Update Based on Microsoft's new update in January 2026: ... bringing forecasted demand in I-94 "
     "corridor to 2.6 GW' (decks of 6 February, 2 March and 1 April 2026), large load with data centers not named, as the 500 MW of the same "
     "sentence is settled (C940-288 counted the 500 MW only); reads before C940-323 called it right",
     "ec85228fb344a21e 27afc3bd13e4c35b 510c98b8e2478bca"),
    ("known limits", "listed (C940-318): Evergy's 'letter of intent signed with Digital Realty for a 1.4 gigawatt expansion' (5 November 2026), "
     "large load with data centers not named, named in the list's two entries on data-center companies (C940-170, C940-288); reads before C940-318 called it right",
     "fa79d60566023f46"),
    ("known limits", "listed (C940-318): FirstEnergy's '~95GWs in large load studies Cumulative Data Center Demand' (30 July 2025), data centers "
     "from the next item on the slide (C940-163), as its +17,500MW is settled; reads before C940-318 called it right", "b2d117115e748df2"),
    ("known limits", "listed (C940-318): Black Hills's 2022 option to expand to 75 MW, under agreement from the agreement that holds it, the list's "
     "own entry (C940-191); reads before C940-318 called it right", "e3953af2d1e8c75c"),
    ("known limits", "listed (C940-317): AES Indiana's generation 'sufficient to provide 390 MW of new load', kept as load not stated, what the "
     "generation would serve (the list's own entry, three filings; read as a Known limit in C940-96's reading of the list); reads before C940-317 called it right",
     "306ed9b80afd70eb d16c72079121aac1 9e3f9d1afeb1d0fb"),
    ("known limits", "listed: a sub-bullet whose lead-in the extract did not keep has no stage (AES's 10-Q of 1 August 2024, its 1.2 GW, not stated); "
     "eye reads 56 and 61 called it right (C940-315)", "750d846f538f4b1b"),
    ("known limits", "listed (C940-423): ERCOT's Batch Zero classes are read by the words nearest each figure (base load read asked): "
     "CenterPoint's 'Eligible as Base Load(2) ~10GWs' of 28 July 2026, the same figure as the 10-Q's '10 gigawatts of its previously "
     "submitted base load demand' and the slide of 27 October 2026, both settled so since C940-297; C940-316 paired copies by their "
     "fields, and this one's state and stage words differ; reads before C940-423 called it right", "41a549f2fbebc447"),
]
HAND = {}
for verdict, reason, ids in GROUPS:
    for i in ids.split():
        k = "c925:" + i
        assert k not in HAND, k
        HAND[k] = (verdict, reason)
