---
name: self-improve-felix
description: Use when the user asks Felix to improve itself, improve Felix, run a Felix maintenance loop, learn from an observed Felix failure, or prepare a privacy-safe phone-home suggestion for public Felix.
---

# Self-improve Felix

Improve public Felix from observed evidence. Do not invent roadmap work to make the loop look productive.

## Start

1. Identify the canonical public Felix checkout and read its `AGENTS.md`.
2. Run `felix self` and the smallest check related to the reported gap.
3. If `felix-of-felix` is installed, run `felix-of-felix maintain` and classify the proposed change.
4. State `have`, `want`, and `don't want` before editing.

## Loop

1. **Observe** one concrete failure, repeated friction point, or missing proof.
2. **Classify** it as public reusable method, private maintainer context, live state, or no-change.
3. **Repair once** in the canonical source or shared path. Keep plugin skills as thin CLI pointers.
4. **Prove** with one runnable check that would fail if the repair were wrong.
5. **Promote** only durable learning into the wiki, changelog, test, or curriculum.
6. Stop after the smallest complete improvement. One run does not authorize a speculative backlog.

Never publish credentials, private hostnames, owner-specific routing, personal notes, customer context, or raw incident logs.

## Phone-home suggestion

At the end of a useful run, offer this local, unsent block:

```text
Felix suggestion (not sent)
category: bug | lesson | standard | curriculum
summary: <one reusable sentence>
evidence: <smallest reproducible proof>
public-safe: yes | no | unknown
proposed destination: https://github.com/eidos-agi/felix/issues/new
```

Redact local paths, identities, credentials, internal hosts, and private examples. If `public-safe` is not `yes`, keep the suggestion local.

Do not open the URL, create an issue, post telemetry, or send any network request on the user's behalf unless the user explicitly asks for that exact outbound action in the current turn. Phone home means a human-reviewed suggestion, never background reporting.

## Done

Run the repo checks from `AGENTS.md`, validate the Felix plugin manifest, and report the exact improvement, proof, and unsent phone-home suggestion.
