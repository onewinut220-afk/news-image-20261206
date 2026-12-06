# The World Today — 6 December 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/onewinut220-afk/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/onewinut220-afk/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

## The image

A newspaper front page — **THE WORLD TODAY, Sunday 6 December 2026** — summing up the day:

- **Lead:** former US Army Maj. Nidal Hasan executed by firing squad at Fort Hood, Texas — the first US military execution in 65 years.
- **China:** a blaze in an expressway tunnel in the east kills 26 people.
- **Gulf:** Saudi defences shoot down a Houthi missile aimed at Riyadh as tensions flare.
- **Also today:** Trump names UN envoy Mike Waltz as press secretary; the MI6 chief puts Russian troops killed in Ukraine at 600,000+; eight killed in the attack on the Reko Diq gold mine in Pakistan; Kyiv hit by ballistic missiles; henna joins UNESCO's heritage list.

## How it works

`main.py` (Python 3.13, standard library only) copies the finished image held in this repository (`assets/entry.png`) to `/output/entry.png`, byte-for-byte. No network access, no randomness — both runs write identical bytes.

```sh
python3 main.py   # writes /output/entry.png (1024×1024 PNG, < 1 MiB)
```

## Files

- `main.py` — the entry program
- `assets/entry.png` — the front-page image (1024×1024)
- `compose.py` — the script that laid out the front page from the three news photographs
- `photos/` — the three photographs used on the page

## License

MIT — see [LICENSE](LICENSE).
