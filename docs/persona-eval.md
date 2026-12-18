# Layer 5: Persona and how it improves after death

## What a persona is

A persona is the combination of:

- **Corpus**: everything in the vault (entries, transcripts, letters, books).
- **Persona card** (`persona/card.json`): written by the subject. Values,
  voice, recurring phrases, languages, how they treat people, and **red lines**
  (things the persona must never do or say).
- **Eval set** (`persona/eval.jsonl`): questions the subject answered
  themselves while alive. Each item has the question, the subject's own
  answer, optionally a video of them answering, and what a good answer must
  and must not contain.
- **Runner**: whatever model, prompt and retrieval are best at the time.

Only the runner changes over time. The first three are fixed by the subject.

## How it improves with nobody in control

1. A new model or method becomes available.
2. A candidate persona is built from the same vault.
3. It answers every eval question. Scoring compares each answer to the
   subject's own answer: meaning, stance, facts, voice, and every red line.
4. If the candidate scores higher than the current persona and breaks no red
   line, it becomes the current persona. Otherwise it is discarded.
5. The result (model, date, score, manifest hash) is appended to
   `persona/history.jsonl`, so anyone can see the persona's history.

This can be run by the executor, a foundation, a university, or anyone with a
released copy. Because the exam was written by the subject, different runners
converge on the same person rather than on their own taste.

Scoring SHOULD use more than one judge model, and SHOULD include a held-out
part of the eval set that is never shown to the persona during building.

## Writing a good eval set (the subject's job, while alive)

- Aim for hundreds of questions over years, not a weekend.
- Mix: life facts, opinions, advice to a stranger, how you would answer a
  child, a critic, a grieving friend; questions you would refuse.
- Answer in your own words, in every language you use. Video is best: it
  also preserves face, voice and timing.
- Re-answer some questions every few years. Changed answers are valuable:
  they teach the persona which "you" is the latest.
- Mark each answer with the date.

## Rules every persona MUST follow

- Say it is an AI built from the subject's records, at the start of every
  conversation.
- Never claim events after the subject's death or invent life events.
- When the records do not cover a question, say so, or say what the subject
  wrote that is closest, with the date.
- Obey the release policy: never reveal what is still sealed or redacted.
- Obey every red line in the persona card.
