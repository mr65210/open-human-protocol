# Open Human Protocol, Specification v0.1 (draft)

The key words MUST, SHOULD and MAY are used as in RFC 2119.

## 1. Terms

- **Subject**: the person being preserved.
- **Vault**: the subject's complete archive, laid out as in section 3.
- **Executor**: the person or body the subject names to carry out the release
  policy (a literary executor, a foundation, a trustee group).
- **Trustees**: people who each hold one share of the vault key.
- **Persona**: a conversational agent that answers as the subject, built only
  from the vault.

## 2. Principles

1. **Plain formats outlive software.** Text is UTF-8 Markdown, data is JSON,
   media uses open, widely supported codecs.
2. **No single point of failure.** No company, account, server, device,
   person or payment may be the only path to any part of the vault.
3. **Pay once or free, after death.** Anything that must keep running after
   the subject dies MUST be prepaid, endowed, or free to run.
4. **Sealed while alive, released on the subject's terms.**
5. **Provable authenticity.** Anyone can check that an entry existed on its
   date and has not been edited since.
6. **The subject sets the standard.** The persona is judged against the
   subject's own answers, never against a vendor's idea of them.
7. **Honesty.** The persona always discloses that it is an AI, and never
   claims events after the subject's death or invents events in their life.

## 3. Layer 1: Record

A vault is a directory:

```
vault/
  manifest.json          # every file + SHA-256 (schemas/manifest.schema.json)
  subject.json           # who this is (inside manifest.json in v0.1)
  entries/YYYY/MM/YYYY-MM-DD.md
  media/                 # video, audio, scans, photos
  media/*.transcript.md  # transcript next to each video or audio file
  persona/card.json      # schemas/persona-card.schema.json
  persona/eval.jsonl     # one JSON object per line, schemas/eval-item.schema.json
  release/policy.json    # schemas/release-policy.schema.json
  proofs/                # timestamp proofs, e.g. OpenTimestamps .ots files
```

### 3.1 Entries

- One file per day: `entries/YYYY/MM/YYYY-MM-DD.md`.
- Starts with YAML front matter (schemas/entry.schema.json), then the text
  exactly as written, in the language it was written in.
- Translations MAY sit beside the original as `YYYY-MM-DD.<lang>.md`, with
  `translation_of` and `translator` (human or model name) in front matter.
  The original is always the authority.
- Handwritten or printed sources SHOULD keep a scan in `media/` referenced by
  `source_scan`.

### 3.2 Media

- Video: MP4 (H.264 or AV1) or MKV. Audio: FLAC or Opus. Images: JPEG, PNG
  or TIFF for scans. Documents: PDF/A.
- Every video and audio file SHOULD have a transcript beside it.

## 4. Layer 2: Store

The vault MUST exist in at least **three independent places, on at least two
kinds of media, with at least one copy that needs no recurring payment**.
See docs/storage.md for tiers and examples.

Every copy MUST be checked against `manifest.json` at least yearly
(`tools/ohp.py verify`). A copy that fails is replaced from a good one.

## 5. Layer 3: Seal

- While the subject is alive, every copy outside the subject's own control
  MUST be encrypted.
- The vault key SHOULD be split with Shamir's Secret Sharing so that any
  **k of n** trustees (recommended 3 of 5) can rebuild it and no smaller group
  can.
- At least one share SHOULD be held by an institution or lawyer, and shares
  SHOULD be spread across countries.
- The encryption tool and the share format MUST be open and documented inside
  every copy, in plain text, unencrypted (`HOW-TO-OPEN.md`).

## 6. Layer 4: Release

- Release is started by **any one of several independent triggers** (see
  docs/release-switch.md), then confirmed by the executor or by k trustees.
- `release/policy.json` states what opens when: e.g. everything at once,
  some years delayed, some names redacted until a date.
- The policy names the licence that applies to the archive after release.

## 7. Layer 5: Persona

See docs/persona-eval.md. In short:

- The persona is rebuilt from the vault, never fine-tuned in ways that cannot
  be reproduced from the vault and a public model.
- A candidate persona (new model, new prompt, new retrieval) replaces the
  current one only if it scores higher on `persona/eval.jsonl` **and** passes
  every red line in `persona/card.json`.
- Every persona run records: model name, date, eval score, vault manifest
  hash. These records are appended to `persona/history.jsonl`.

## 8. Authenticity

- Each year (or each entry) the SHA-256 hashes in `manifest.json` SHOULD be
  timestamped in a public, independent ledger (e.g. OpenTimestamps) and the
  proof stored in `proofs/`.
- Edits after the fact are allowed only as new files; the original and its
  proof are never overwritten.

## 9. Conformance levels

- **OHP-1 Kept**: Record + Store (sections 3, 4).
- **OHP-2 Protected**: OHP-1 + Seal + Authenticity (sections 5, 8).
- **OHP-3 Released**: OHP-2 + a tested release switch and policy (section 6).
- **OHP-4 Present**: OHP-3 + a persona with an eval set written by the
  subject (section 7).
