import hashlib
import os

TEXT = """Lavender Hour: an original inspired-by Libre kitchen perfume, one 10.00 g bottle.
Weigh fragrance oils on a 0.01 g scale:
Top: lavender 0.40 g, mandarin 0.20 g, blackcurrant accord 0.10 g, petitgrain 0.10 g.
Heart: orange blossom 0.30 g, jasmine 0.20 g (lavender bridges top to heart).
Base: white musk 0.30 g, vanilla 0.20 g, cedarwood 0.10 g, ambergris accord 0.10 g.
Carrier: perfumer's alcohol 8.00 g. Total 10.00 g.
Mix: put base, heart, then top oils in a clean 10 ml spray bottle, add alcohol, cap, shake 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily the first week; spray from day 15.
Safety: patch-test one dab inside the elbow, wait 24 hours, and do not use it if skin itches or reddens.
"""

EXPECTED_BYTES = 715
EXPECTED_SHA256 = "da57015c9a92420141a045af12c2995ba8cfc5a56f1724a96fe5f726a654f9de"

data = TEXT.encode("utf-8")
assert len(data) == EXPECTED_BYTES, len(data)
assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
assert 1 <= len(TEXT) <= 800

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
