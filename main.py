#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic: the playbook is a fixed string. The program checks its own
output against a pinned length and SHA-256 before writing, so a changed
playbook fails loudly instead of shipping silently.
"""

import hashlib
import os

TEXT = """72 HOURS, $0 TO $500: TWO $250 24-HOUR SHOPIFY SPEED FIXES.

H0-3 FIND 40 BUYERS: Google site:myshopify.com; test each free in PageSpeed Insights. Buyer: owner of a $5k+/mo store loading over 3s. Pain: slow checkout bleeds sales.

H3-6 BUILD PROOF: with your AI assistant, speed up a free demo store: compress images, drop 2 unused apps, lazy-load below-fold images. Screenshot before/after.

H6-12 OUTREACH: email owners via each store's contact page. Script: "Hi [Name], your checkout takes 4.1s — each extra second costs about 7% of sales. I get Shopify stores under 2s in 24h for $250, paid only after PageSpeed hits 80+. Start today? — [Name]"

H12-36 FIX 1: first yes gets a Stripe link: $125 now, $125 on delivery. Fix it, send before/after screenshots, collect $125. Total $250.

H36-60 FIX 2: email 20 more stores the same script, close one more $250 fix the same way. Total $500.

H60-72 BUFFER: follow up all non-replies once; a late yes still fits in 24h.
"""

EXPECTED_CHARS = 968
EXPECTED_BYTES = 972
EXPECTED_SHA256 = "a1ae30d58317b77e085f625345829bfc156d80014ad95ddcd37ff9531e44e7a4"


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 1000, f"playbook is {len(TEXT)} chars, gate is 1-1000"
    assert len(TEXT) == EXPECTED_CHARS, f"chars {len(TEXT)} != {EXPECTED_CHARS}"
    assert len(data) == EXPECTED_BYTES, f"bytes {len(data)} != {EXPECTED_BYTES}"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "sha256 mismatch"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt: {len(TEXT)} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
