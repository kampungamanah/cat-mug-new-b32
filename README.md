# The Cat Clearly Did Not Knock Over That Mug

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d) [![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/kampungamanah/cat-mug-new-b32/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d) [![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/kampungamanah/cat-mug-new-b32/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

One original picture for the make.fun bounty "The Cat Clearly Did Not
Knock Over That Mug".

## The picture

A chubby orange tabby fills the left half of the frame, sitting bolt
upright on a sunlit kitchen table with its paws neatly together and its
tail curled around its feet. Its huge green eyes stare straight at the
viewer, brows raised, mouth a tiny flat line — a flawless performance of
total innocence. Beside it, a large bright red mug lies toppled on its
side, glossy coffee pooling across the wood toward the foreground, and a
trail of coffee paw prints leads from the spill directly to the cat's one
coffee-stained paw. Underneath, a single short caption delivers the
denial: "I did nothing."

Cat, mug and spill are all large and unmistakable even at thumbnail size,
and the joke — the evidence versus the expression — lands in one glance.

## How it runs

`main.py` is a pure-standard-library Python 3 program. The artwork ships
beside it as `artwork.png`; the program validates the bytes (PNG
signature, an IHDR size of exactly 1024x1024, an IEND chunk, and the
1 MiB size gate) and writes them deterministically to
`/output/entry.png`, falling back to a local `output/entry.png` when
`/output` is not writable.

```sh
python3 -P -s main.py
```

## Specs

- Output: `/output/entry.png` (PNG)
- Dimensions: 1024x1024 pixels
- Size: 490,265 bytes (under the 1,048,576-byte / 1 MiB gate)
- Dependencies: none (Python 3 standard library only)
- Runtime: well under a second

## License

MIT — see `LICENSE`.
