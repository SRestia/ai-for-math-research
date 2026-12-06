"""second pre-registered draw (seed fixed before its runs): 3 more m=18 classes from strata 5..8, excluding earlier picks"""
import json, random
R = random.Random(20261207)
c18 = json.load(open("classes_m18.json"))["classes"]
used = {262, 198, 3, 14, 117, 121, 16, 84, 124, 141, 191, 220, 0, 1, 4}
pool = [i for i, c in enumerate(c18) if 5 <= c["line_hist"].get("5", 0) <= 8 and i not in used]
for i in sorted(R.sample(pool, 3)): print(18, i, c18[i]["line_hist"].get("5", 0))
