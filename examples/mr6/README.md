# Example vault: Mr. 6 (George W. Liu, 劉威麟), PUBLIC PART ONLY

> **This is a partial diary.** It is not the whole person and not the whole
> record. Read this before drawing any conclusion from it.

Mr. 6 has written a diary every day since **July 9, 1992** (age 15), in
Traditional Chinese, and recorded a daily video since July 22, 2013. He is
the author of this protocol and the first person preserving himself with it.

## What is here

- **2,654 days, September 10, 2019 to today**, from his semi-public diary site
  [mr6.life](https://mr6.life), converted to OHP entries
  (`entries/YYYY/MM/YYYY-MM-DD.md`).
- Every entry is marked `partial: true`. On most days only an excerpt was
  made public; the full day's text stays sealed. Many entries say how many
  characters were held back.
- Each entry links to its original page (`source_url`) and to that day's
  video where there is one (`media_urls`).
- Daily health log lines and site boilerplate were removed.

## What is NOT here (sealed until after his death)

- Every entry from **1992 to 2019**, more than 27 years, including the
  handwritten notebooks of 1992 to 2000.
- The **full text** of every day from 2019 on (what you see is an excerpt).
- The daily videos themselves (only links), photos and scans.
- The persona card and the eval set (his own answers), which are the exam a
  future persona must pass, so they are kept private to keep them honest.

All of that lives in a private, encrypted vault laid out exactly like this
folder and is released by the switch described in `release/policy.json`.

## Why use a partial diary as the example

It shows the real format at real scale (thousands of days, Chinese text,
video links), and it shows a real choice every subject faces: what to make
public while alive, and what to seal.

## Updating

Regenerate from the public site and rebuild the manifest:

```bash
python3 tools/ohp.py manifest examples/mr6
python3 tools/ohp.py verify   examples/mr6
python3 tools/ohp.py check    examples/mr6
```
