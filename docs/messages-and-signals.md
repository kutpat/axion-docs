---
description: What you get, and how the two belong together.
---

# Messages and signals

## A message

A message is what an analyst wrote in Discord, word for word, with its pictures. This is one, shortened:

```json
{
  "id": "TEST-1577323384012800400",
  "analyst": { "id": "test-a", "name": "Test analyst A" },
  "posted_at": "2026-12-01T14:00:00.000Z",
  "text": "Long AXTEST1 here at 100, SL 95, TP 110 and 120",
  "images": ["/v1/messages/TEST-1577323384012800400/images/1"],
  "signals": ["TEST-2026-12-01-00041"]
}
```

The pictures are addresses on the API. Load them with your key.

Your program gets every message, also those that aren't about a signal: a thought on the market, an answer, a chart.

## A signal

A signal is what Axion read from one or more messages: coin, direction, entries, stop and targets. It is always complete: every event about it brings the whole signal, so you never have to put it together from pieces. Shortened again:

```json
{
  "id": "TEST-2026-12-01-00041",
  "status": "open",
  "symbol": "AXTEST1USDT",
  "side": "long",
  "entries": [
    { "label": "Entry 1", "type": "market", "price": "100", "reached_at": "2026-12-01T14:00:00.000Z" }
  ],
  "stop": { "price": "95", "break_even": false, "trigger": "touch" },
  "targets": [
    { "label": "TP1", "price": "110", "reached_at": null },
    { "label": "TP2", "price": "120", "reached_at": null }
  ],
  "messages": ["TEST-1577323384012800400"]
}
```

## How they belong together

A message lists its `signals`, and a signal lists its `messages`. One message can be about several signals, and a signal can come from several messages.

The message comes first. The signal follows as soon as Axion has read it. If you want to compare our reading with the analyst's own words, `/v1/signals/{id}` gives you both.

## What can happen

* `message.posted`: An analyst wrote something
* `message.edited`: The analyst changed the words or the pictures
* `message.deleted`: The analyst removed it
* `signal.created`: Axion has read a new signal
* `signal.updated`: Something about it changed. `changed` says what
* `signal.closed`: It started and is over
* `signal.cancelled`: It never started, or it was no signal after all

A signal can be over at once. Then it comes as `signal.closed` or `signal.cancelled` without a `signal.created` before.

## The states of a signal

`status` says where a signal stands:

* `waiting`: No entry has been reached yet
* `open`: At least one entry has been reached
* `closed`: It started and is over
* `cancelled`: It never started, or it was no signal after all

`end_reason` says why a signal is over.

`waiting` and `open` mean that neither the analyst nor the market has ended the signal, as far as we know. Analysts sometimes forget to end one. `last_message_at` says when they last wrote about it.

## Good to know

* Prices are text, like `"0.0001234"`, so that no digit gets lost.
* Times are in UTC.
* `null` means that the analyst didn't say it, or that it hasn't happened yet. If we couldn't read it, `warnings` says so, for example with `stop_unclear`.
* If you have two copies of a message or signal, the one with the higher `version` is newer. To tell events apart, use their `number`: after an interruption, several can hold the same version.
* The names of analysts can change. Their `id` stays.
* Fields and words may be added. Let your program ignore [what it doesn't know](how-it-works.md#what-can-change).
