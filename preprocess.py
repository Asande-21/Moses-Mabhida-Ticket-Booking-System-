import json, math, re, xml.etree.ElementTree as ET
import numpy as np
SVGNS = "http://www.w3.org/2000/svg"; XL = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVGNS); ET.register_namespace("xlink", XL)
fr = json.load(open("frames.json"))
n = np.array(fr["n"]); e = np.array(fr["e"])

def stand_of(t):
    t %= 360
    if t >= 325 or t < 35: return "NORTH"
    if t < 145: return "EAST"
    if t < 215: return "SOUTH"
    return "WEST"

# angle and geometry for every interactive element, keyed by its idx path inside SEATING
items = []
def add(ring, lst, numbered):
    P = np.array([[x["cx"], x["cy"]] for x in lst]); ctr = P.mean(0)
    for j, x in enumerate(sorted(lst, key=lambda z: z.get("num", z["t"]))):
        r = np.array([x["cx"], x["cy"]]) - ctr; L = np.linalg.norm(r) or 1
        rh = r / L; tg = np.array([-rh[1], rh[0]])
        bw, bh = x["w"], x["h"]
        thick = (abs(bw * rh[0]) + abs(bh * rh[1])) * 0.8
        width = (abs(bw * tg[0]) + abs(bh * tg[1])) * 0.8
        items.append(dict(idx=x["idx"], ring=ring, num=x.get("num"), t=round(x["t"], 2), stand=stand_of(x["t"]),
                          cx=round(x["cx"], 1), cy=round(x["cy"], 1), rx=round(rh[0], 3), ry=round(rh[1], 3),
                          thick=round(thick, 1), width=round(width, 1)))
add("low", fr["teal"], True); add("up", fr["orange"], True)
add("s3", fr["green"], False); add("s5", fr["red"], False)
# number green/red by order only for aria labels
for ring in ("s3", "s5"):
    for k, it in enumerate(sorted([i for i in items if i["ring"] == ring], key=lambda z: z["t"])): it["ord"] = k + 1

root = ET.parse("clean.svg").getroot()
def tag(el): return el.tag.split("}")[1]
HIDDEN = {"Layer_2", "MAP", "REFS", "ground", "Ground_Patterns", "trees", "FLAGS", "levels"}
for g in list(root):
    if tag(g) == "g" and g.get("id") in HIDDEN: root.remove(g)
seating = [g for g in root if g.get("id") == "SEATING"][0]
byidx = {}
for it in items:
    node = seating
    for k in it["idx"].split("."): node = list(node)[int(k)]
    it["k"] = "%s-%s" % (it["ring"], it["num"] if it["num"] else it["ord"])
    node.set("class", "blk"); node.set("data-k", it["k"]); node.set("tabindex", "0"); node.set("role", "button")
    for a in ("display", "style"): pass
for g in root:
    if tag(g) == "g" and g.get("id") in ("NUMBERS_x5F_view_x5F_1", "ARCH", "TEXT", "Inner_shadow", "STADIUM"):
        g.set("class", "inert")
# drop unreferenced defs
txt = ET.tostring(root, encoding="unicode")
refs = set(re.findall(r'url\(#([^)]+)\)', txt)) | set(re.findall(r'(?:xlink:)?href="#([^"]+)"', txt))
for d in root.iter("{%s}defs" % SVGNS):
    for ch in list(d):
        if ch.get("id") not in refs: d.remove(ch)
root.set("viewBox", "0 0 488.195 444")
for a in ("x", "y", "width", "height", "enable-background", "version", "{http://www.w3.org/XML/1998/namespace}space"): root.attrib.pop(a, None)
root.set("role", "group")
out = ET.tostring(root, encoding="unicode")
out = re.sub(r"\s+\n\s*", " ", out); out = re.sub(r">\s+<", "><", out); out = re.sub(r"\s{2,}", " ", out)
out = out.replace(' xmlns:xlink="http://www.w3.org/1999/xlink"', "") if "xlink:" not in out else out
open("map_vis.svg", "w", encoding="utf-8").write(out)
slim = [{k: v for k, v in it.items() if k != "idx"} for it in items]
json.dump(slim, open("mapdata.json", "w"), separators=(",", ":"))
import collections
print("svg bytes", len(out), "interactive", len(items), collections.Counter(i["ring"] for i in items))
print("stands low:", collections.Counter(i["stand"] for i in items if i["ring"] == "low"))
print("stands s5:", collections.Counter(i["stand"] for i in items if i["ring"] == "s5"), "s3:", collections.Counter(i["stand"] for i in items if i["ring"] == "s3"))
print("images left:", out.count("<image"), "defs:", out.count("<defs"), "text els:", out.count("<text"))
