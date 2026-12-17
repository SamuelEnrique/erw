"""Chain 925 (session 24103): the text of an SEC filing and the sentences in it that name data-center or large load
with a figure in MW or GW. Shared by sec_fetch.py (on the data machine) and the reader (large_load_rows.py); no request.
"""
import html
import re

# a block's end is a sentence's end: a table cell, row, paragraph or line break never runs into the next
_BLOCK = re.compile(r"</(?:p|div|tr|li|h[1-6]|table)\s*>|<br\s*/?>", re.I)
_CELL = re.compile(r"</t[dh]\s*>", re.I)  # a table's cells stay on their row's line, apart
_TAG = re.compile(r"<[^>]+>")
KEY = re.compile(r"data[- ]?cent(?:er|re)s?|hyperscal\w*|large[- ]loads?|high[- ]density loads?|load requests?|"
                 r"load interconnection|(?:electric|energy) service agreements?|\bESAs?\b|load (?:growth )?pipeline|"
                 r"LC&I|large commercial and industrial|"
                 # session 24114: Kentucky Power's "1 GW of contracted demand", MDU's "430 MWs of HPC load", AEP's "load additions"
                 r"\bHPC\b|high[- ]performance computing|crypto\w*|bitcoin|contracted (?:peak )?(?:demand|load)|"
                 r"load additions?|new load|incremental load|load growth|large customers?|Batch Zero|"
                 # chain 940 (session 26023), mend 125: WEC's deck of 6 February 2026, "Adding 500 MW of new customer demand";
                 # only after a figure's unit, so that a heading ("Regulatory Programs and New Customer Demand", NiSource's
                 # slide of 7 November 2022) or a pay metric ("to meet new customer demand", Sempra's 10-K) is not named
                 r"(?:MWs?|GWs?|megawatts?|gigawatts?) of new customer demand|"
                 # mend 126 (C940-276), each only after a figure's unit too: CMS's "105 MW of new or expanding load" (2022), Oncor's
                 # "137 gigawatts of potential load" (Sempra, 2025), AEP's "20 gigawatts of new power demand" and "180 gigawatts of
                 # energy demand looking to connect" (2025); "datacenter" written as one word (WEC's decks of 2025)
                 r"(?:MWs?|GWs?|megawatts?|gigawatts?) of (?:new or expanding load|potential load|new (?:power|electric(?:ity)?) demand|energy demand)", re.I)
WORDNUM = {w: i + 1 for i, w in enumerate("one two three four five six seven eight nine ten eleven twelve".split())}
# session 24113: "approximately two gigawatts" (CenterPoint's 10-Q) is a figure too, a number word up to twelve
FIG = re.compile(r"(?<![\w.$])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?|(?:" + "|".join(WORDNUM) + r")(?=\s))\s*(\+)?\s*"
                 r"(MWs?|GWs?|megawatts?|gigawatts?)\b", re.I)


def text_of(raw):
    """The words of an HTML (or inline XBRL) document, one block a line."""
    s = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw
    s = re.sub(r"(?s)<script.*?</script>|<style.*?</style>|<ix:header>.*?</ix:header>", " ", s, flags=re.I)
    s = re.sub(r"[\r\n]+", " ", s)  # the source's own line breaks are not the document's
    s = _CELL.sub(" | ", s)
    s = _BLOCK.sub("\n", s)
    s = html.unescape(_TAG.sub(" ", s))
    s = s.translate({0x2019: "'", 0x2018: "'", 0x201C: '"', 0x201D: '"', 0xA0: " ", 0x2013: "-"})
    s = s.replace(chr(0x2014), " - ")  # the repository holds no em dash; a filing's is a spaced hyphen
    lines = [re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in s.split("\n")]
    return "\n".join(ln for ln in lines if ln)


def sentences(text, cap=1200):
    """Sentences: a line split after . ! or ? followed by a space and a capital, an opening bracket or a quote. A
    sentence over cap characters (a table flattened by its source) is cut into pieces of cap characters."""
    out = []
    for ln in text.split("\n"):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\"'])", ln):
            s = s.strip()
            while len(s) > cap:
                cut = s.rfind(" ", 0, cap)
                cut = cut if cut > cap // 2 else cap
                out.append(s[:cut].strip())
                s = s[cut:].strip()
            if s:
                out.append(s)
    return out


def large_load_sentences(text, back=2):
    """([{sentence, context}], named): every sentence with a MW or GW figure that names data-center or large load, or
    whose paragraph names it in one of the `back` sentences before it (Avista's 10-Q names the "data center developer"
    one sentence before its "125 MW starting in 2029"); context is those sentences. named counts the sentences that name
    it at all, figure or not."""
    out, named = [], 0
    for ln in text.split("\n"):
        ss = sentences(ln)
        for i, s in enumerate(ss):
            k = bool(KEY.search(s))
            named += k
            if not FIG.search(s):
                continue
            ctx = ss[max(0, i - back):i]
            if k or any(KEY.search(c) for c in ctx):
                out.append(dict(sentence=s, context=" ".join(ctx)))
    return out, named
