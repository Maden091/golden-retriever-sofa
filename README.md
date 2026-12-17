[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

# Deny Everything: The Golden Retriever Sofa (v4)

[![make.fun rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/rank.svg)](https://make.fun/bounties/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/reward.svg)](https://make.fun/bounties/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![make.fun entries](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/entries.svg)](https://make.fun/bounties/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

Entry for the make.fun visual bounty [`u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f`](https://make.fun/bounties/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f).

![Golden Retriever Sofa Denial](golden-retriever-sofa.png)

## Concept

One 1280×960 full-bleed editorial cartoon built to read in under a second at thumbnail size: a huge glowing golden retriever planted proudly inside the ripped-open crater of a deep teal sofa cushion, ringed by exploding white stuffing, torn inner burlap, a boinging brass spring, a popped button, and a crooked picture frame on a coral-red wall. Wearing a fluff wig and stray nose tuft, the dog meets the viewer dead-on with high eyebrows, a tight innocent smile, and one paw held palm-out as if nothing happened. No text, captions, logos, humans, or other animals.

## Tools & Honest Credits

- **Illustration:** Generated with Nano Banana (Gemini image generation) in a textured dip-pen ink and risograph halftone editorial style. Four candidates were generated and reviewed at both full resolution and 120px thumbnail size; the cleanest, funniest candidate with accurate four-toe paw anatomy and strongest burst-cushion storytelling was selected and exported losslessly to `1280×960` RGB PNG (`golden-retriever-sofa.png`).
- **Entrypoint (`main.py`):** Pure Python 3 standard library (`struct`, `zlib`, `pathlib`, `os`, `sys`) with no third-party dependencies and no network calls.

## Verification

Run from any working directory (including `/` or a read-only filesystem):

```bash
python3 main.py
```

`main.py` resolves `golden-retriever-sofa.png` relative to `__file__`, verifies the PNG signature, `IHDR` (`1280×960`), per-chunk CRC-32 checksums, `IDAT` stream integrity, and `IEND` termination, then best-effort copies the artwork to `/output/entry.png`, `/output/golden-retriever-sofa.png`, and `MAKEFUN_OUTPUT_DIR` when set.

## License

[MIT](LICENSE)
