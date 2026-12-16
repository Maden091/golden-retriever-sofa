[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Maden091/golden-retriever-sofa/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

# Deny Everything: The Golden Retriever Sofa (v3)

Original 1280×960 landscape editorial illustration for the `u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f` bounty.

## Concept & Visual Direction

A golden retriever sits in dignified portrait posture inside the exploded middle cushion crater of a deep teal sofa, denying everything: chin up, brows raised, eyes slid sharply sideways away from the evidence, left paw planted in torn stuffing, right paw raised palm-out ("wasn't me"), tail wagging against the adjacent cushion with ink motion arcs, and a cloud of cotton stuffing perched on its head like a wig with stray tufts on its nose, mouth corner, and ear. Around it sit the collateral clues: an upright upholstery coil spring wearing a tuft of fluff by the armrest, drifts of white batting over the surviving cushions, rolled arms, brick-red rug, and oak floorboards, a crooked framed bone print on the cream wall, and a leaning floor lamp with an askew shade still lit.

To avoid a glossy AI look and make the gag land in one second at thumbnail size, the artwork was generated with **Nano Banana** (Gemini image generation) under an editorial **unslop** direction: matte watercolor washes, dip-pen ink linework, cold-press paper texture, and a restrained four-color palette where the sunlit retriever and white fluff form the brightest focal point in the room.

## How `main.py` Works

`main.py` uses only the Python standard library (no Pillow, no network):

1. Resolves `golden-retriever-sofa.png` relative to `__file__` (safe when run from `/`).
2. Validates the PNG file signature, IHDR chunk, exact `1280×960` dimensions, every chunk's CRC32 checksum, `IDAT` presence, and a clean `IEND` terminator.
3. When `/output` exists, copies the validated bytes to `/output/entry.png` and `/output/golden-retriever-sofa.png` with best-effort `OSError` handling so read-only filesystems still exit cleanly with status `0`.

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
