"""pre-registered random sample for the cost estimate (seed fixed before any sampled run): prints 'm class' lines"""
import json, random
R = random.Random(20261206)
c13 = json.load(open("classes_m13.json"))["classes"]
c18 = json.load(open("classes_m18.json"))["classes"]
s13 = sorted(R.sample(range(len(c13)), 6))
pool18 = [i for i, c in enumerate(c18) if 5 <= c["line_hist"].get("5", 0) <= 8 and i not in (262, 198, 3, 14, 117, 121)]
s18 = sorted(R.sample(pool18, 6))
for i in s13: print(13, i)
for i in s18: print(18, i, c18[i]["line_hist"].get("5", 0))
