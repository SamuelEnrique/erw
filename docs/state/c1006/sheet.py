from PIL import Image
import sys
P = r"C:\Users\lossa\Documents\erw-c1006\docs\research\motion\posts\c920\stills\\"
n = "spr_run rbill_bars tx_sun_run gbill_bars outage_map coal_bars cabatt_run ie_bars easter_bars bigload_bars burden_bars quake_bars aeo_bars oilres_run huse_run ie_run".split()
for k in range(2):
    s = Image.new("RGB", (4 * 520, 2 * 520), "white")
    for i, x in enumerate(n[k * 8:k * 8 + 8]):
        s.paste(Image.open(P + x + "_sq.png").convert("RGB").resize((515, 515)), ((i % 4) * 520, (i // 4) * 520))
    s.save(rf"C:\Users\lossa\Documents\erw\runs\c1006\sheet{k}.png")
