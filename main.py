#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Two $250 24-hour Shopify speed fixes: find buyers, prove it on a demo
store, outreach with a fixed script, close two fixes, keep a buffer.
Stdlib only, deterministic: the same bytes every run.
"""

import hashlib
import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

PARAGRAPHS = [
    "72 HOURS, $0 TO $500: TWO $250 24-HOUR SHOPIFY SPEED FIXES.",
    "H0-3 FIND 40 BUYERS: Google site:myshopify.com; test each free in "
    "PageSpeed Insights. Buyer: owner of a $5k+/mo store loading over 3s. "
    "Pain: slow checkout bleeds sales.",
    "H3-6 BUILD PROOF: with your AI assistant, speed up a free demo store: "
    "compress images, drop 2 unused apps, lazy-load below-fold images. "
    "Screenshot before/after.",
    "H6-12 OUTREACH: email owners via each store's contact page. Script: "
    '"Hi [Name], your checkout takes 4.1s \u2014 each extra second costs about '
    "7% of sales. I get Shopify stores under 2s in 24h for $250, paid only "
    'after PageSpeed hits 80+. Start today? \u2014 [Name]"',
    "H12-36 FIX 1: first yes gets a Stripe link: $125 now, $125 on "
    "delivery. Fix it, send before/after screenshots, collect $125. "
    "Total $250.",
    "H36-60 FIX 2: email 20 more stores the same script, close one more "
    "$250 fix the same way. Total $500.",
    "H60-72 BUFFER: follow up all non-replies once; a late yes still "
    "fits in 24h.",
]

PIN_SHA256 = "a1ae30d58317b77e085f625345829bfc156d80014ad95ddcd37ff9531e44e7a4"

TEXT = "\n\n".join(PARAGRAPHS) + "\n"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    data = TEXT.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert len(TEXT) == 968, "char count moved: %d" % len(TEXT)
    assert len(data) == 972, "byte count moved: %d" % len(data)
    assert digest == PIN_SHA256, "hash moved: %s" % digest
    with open(OUT_FILE, "wb") as fh:
        fh.write(data)
    print("wrote %s: %d chars, %d bytes, sha256 %s"
          % (OUT_FILE, len(TEXT), len(data), digest))


if __name__ == "__main__":
    main()
