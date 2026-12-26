# make-fun-image-prompt-works

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kristinwinfredgi705-ship-it/make-fun-image-prompt-works/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kristinwinfredgi705-ship-it/make-fun-image-prompt-works/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Repository: kristinwinfredgi705-ship-it/make-fun-image-prompt-works

An entry for the make.fun bounty "One Image Prompt That Always
Works": a reusable image-generation prompt of at most 140
characters, plus the one concrete visual detail it forces, as
exactly two lines. The kit's gate counts the whole entry file at
1 to 140 characters, so the two lines together total 136.

The prompt keeps an explicit [subject] slot -- that is what makes
it reusable -- and spends its characters on what transfers
between subjects: eye-level camera and off-centre composition.
Its one forced detail is not a prop added beside the subject,
which can look staged when the subject changes; instead one
fixed light, low sun from the left, forces the detail every real
subject already casts -- a long, crisp-edged shadow reaching
toward the camera. A person, an animal, a vehicle, a building
or an object on a surface all cast one, so it adds believability
without changing what the picture is of, and no generic quality
words are needed. The second line names that shadow plainly.

> Eye-level photo of [subject] off-centre, low sun from left, long crisp-edged shadow reaching toward camera
> the long shadow toward camera

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

That validates the entry against the kit's gate (UTF-8 text, 1
to 140 characters for the whole file) and the judge's shape
(exactly two non-blank lines, no generic quality words), writes
it to `/output/entry.txt` creating the directory if needed, and
prints it. For a local run somewhere else, set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

No dependencies, no network, deterministic output -- just Python
3 and two fixed lines.

---

Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
