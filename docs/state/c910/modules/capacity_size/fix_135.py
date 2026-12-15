"""Chain 910 (session 23135): the size card's lead, rewritten (a count of one is singular, a small total keeps a decimal, and plants asked
lead with the plants), in the module and in the block file.

    <python> runs/c910/fix_135.py <file> [<file> ...]
"""
import sys

START = '    kind = "generators" if s["of"] == "generator" else "generators at plants"\n'
END = '    out["subtitle"] = lead\n'
NEW = '''    when = (f"began operating in {meta['added']} and {{v}} still operating in {meta['label']}" if meta.get("added")
            else f"{{v}} operating in {meta['label']}")

    def mw(x):
        return f"{fmt(x, 0 if x >= 10 else 1)} MW" + (f" ({fmt(x / 1000, 1)} GW)" if meta.get("gw") else "")

    def many(k, one, more):
        return f"{fmt(k, 0)} {one if k == 1 else more}"
    all_ = (f"{many(n['all_generators'], meta['word'] + ' generator', meta['word'] + ' generators')} "
            f"{'that began operating in ' + meta['added'] if meta.get('added') else 'listed'}")
    if s["of"] == "generator":
        lead = (f"In {meta['where']}, {many(n['generators'], meta['word'] + ' generator', meta['word'] + ' generators')} {_size_words(s)} "
                f"{when.format(v='was' if n['generators'] == 1 else 'were')}, {mw(n['nameplate_mw'])} of nameplate capacity in all, at "
                f"{many(n['plants'], 'plant', 'plants')} (EIA-860M); of all {all_}, {mw(n['all_nameplate_mw'])}")
    else:
        lead = (f"In {meta['where']}, {many(n['plants'], meta['word'] + ' plant', meta['word'] + ' plants')} {_size_words(s)} "
                f"(each plant's generators read, summed) {when.format(v='was' if n['plants'] == 1 else 'were')}, {mw(n['nameplate_mw'])} of "
                f"nameplate capacity in all, in {many(n['generators'], 'generator', 'generators')} (EIA-860M); of all {all_}, "
                f"{mw(n['all_nameplate_mw'])}")
'''
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8", newline="").read()
    assert text.count(START) == 1 and text.count(END) == 1, path
    a, b = text.index(START), text.index(END)
    open(path, "w", encoding="utf-8", newline="").write(text[:a] + NEW + text[b:])
    print("fixed", path)
