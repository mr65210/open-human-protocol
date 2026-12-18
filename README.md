# Open Human Protocol

**An open method for preserving a whole person, so that what they wrote, said
and thought survives them, can be talked to, and gets more faithful as AI
gets better.**

Most of what a person leaves behind lives in accounts that close when the
bills stop: a cloud drive, a blog host, a video channel, a phone. Open Human
Protocol (OHP) is a plain, tool-independent way to record a life, store it in
places that outlast any one company, keep it sealed while the person is alive,
release it on their terms when they die, and keep a conversational persona of
them running afterwards, with nobody needing to be in control.

This repository holds the **method only**: the specification, file formats,
schemas, tools and a fictional sample person. A real person's archive (their
"vault") is never committed here.

## The five layers

| Layer | Question it answers | Spec |
|---|---|---|
| 1. Record | What is kept, and in what format? | [SPEC.md section 3](SPEC.md#3-layer-1-record) |
| 2. Store | Where do copies live so no single failure loses them? | [docs/storage.md](docs/storage.md) |
| 3. Seal | How does it stay private while the person is alive? | [SPEC.md section 5](SPEC.md#5-layer-3-seal) |
| 4. Release | What opens, when, and who decides? | [docs/release-switch.md](docs/release-switch.md) |
| 5. Persona | How can people still talk to the person, and how does that improve? | [docs/persona-eval.md](docs/persona-eval.md) |

## The core idea of the persona layer

A persona is **data, not a model**. Models will be replaced many times after
the person dies. What must survive is:

1. the **corpus** (every entry, transcript and letter),
2. a **persona card** written by the person (values, voice, red lines), and
3. an **eval set**: questions the person answered themselves while alive, in
   their own words, ideally on video.

Any future model can load the corpus. A new model replaces the current one
**only if it scores closer to the person on their own eval set**. That is how
the persona keeps improving after death without anyone steering it: the
person wrote the exam. The persona never invents new life events and always
says it is an AI.

## Quick start

```bash
# Check the sample person's archive is complete and unaltered
python3 tools/ohp.py verify examples/sample-person

# Rebuild its manifest after adding entries
python3 tools/ohp.py manifest examples/sample-person
```

Python 3.9+, standard library only.

## Status

Version 0.1 draft. The first reference implementation is being built by the
protocol's author for his own 30+ year daily diary; that archive stays private
and sealed and is not part of this repository.

## Licence

Specification, schemas and tools: Apache License 2.0. A person's own archive
is licensed separately by them or their executor (see the release policy).
