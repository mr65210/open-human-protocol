# Layer 4: Release switch

A release switch must be **reliable** (it fires when the subject dies) and
**safe** (it never fires while they are alive). Use several independent
triggers; any one starts the process; a human confirmation finishes it.

## Triggers (use at least three)

1. **Check-in**: the subject is asked to check in every N weeks. After M
   missed check-ins (for example about two months) the executor and trustees
   are alerted.
2. **Platform legacy features**: Google Inactive Account Manager, Apple Legacy
   Contact, Facebook legacy contact, GitHub successor.
3. **Scheduled post pushed back by the subject**: a post set to publish in the
   future that the subject keeps moving. If they stop, it publishes.
4. **Trusted people**: family, executor, lawyer, who learn of the death.
5. **Will**: the will names the executor and points to this policy.

## Confirmation

An alert is not a release. The executor, or k trustees, confirm the death
and then combine key shares (Layer 3) and follow `release/policy.json`.

## Release policy

`release/policy.json` (schemas/release-policy.schema.json) says:

- who the executor and trustees are (roles, not secrets),
- what opens at release and what waits (by year, by name, by tag),
- which names are redacted and until when,
- the licence of the archive after release,
- where the released copy is published, in which languages,
- who keeps the persona running and how it is funded.

## Test it

Once a year, run a dry release with a test vault: trigger, alert, confirm,
combine shares, decrypt, publish to a private location. Write down what broke.
