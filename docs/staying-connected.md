---
description: Getting everything, also after an interruption.
---

# Staying connected

## Open the stream and leave it open

`/v1/stream` is one connection that stays open. Every new message and signal arrives on it as an event. It is made of server-sent events, which most languages have a library for. One looks like this:

```
id: 2
event: signal.created
data: {"number": 2, "type": "signal.created", "signal": {"id": "TEST-2026-12-01-00041"}}
```

All of it is in `data`, as one line of JSON. An empty line ends the event.

## Remember the number

Every event has a `number` that goes up. Save it once your program has handled the event. `connection.alive` has one too: you have everything up to it, so save it the same way. After an interruption or a restart, connect again with `after`:

```bash
curl -N -H "Authorization: Bearer YOUR_KEY" "https://api.axioncrypto.net/v1/stream?after=LAST_NUMBER"
```

You first get everything you missed, in the right order. Then the first `connection.alive` says that you have caught up, and everything after it is new. Numbers can be skipped.

When you catch up, an event holds the message or signal as it stands now, not as it was then. Look at the signal's `status` before you do anything with it. Several events can hold the same, so tell them apart by their `number`, not by the `version` of what is in them.

## Notice a dead connection

When nothing happens, the stream sends `connection.alive` again and again. If even that stops coming, the connection is dead: close it and connect again. If that fails, wait a little longer before every new attempt. The exact times are under [The stream](how-it-works.md#the-stream).

## When we close it

Before we close a connection, we say why in `connection.closing`, in the same words as an [error](errors.md). If `retry` is true, connect again after `retry_after` seconds. If it is false, something has to change first, and `what_to_do` says what.

## Begin with what is already there

A new stream begins with what comes next. If your program also needs the signals that are open right now:

1. Load `/v1/signals`, and `/v1/messages` if you want them. Long lists come in pages: as long as an answer has a `next_cursor`, ask again with `cursor` set to it.
2. Connect with `after` set to the `event_number` of the answers. If they differ, take the smallest.

This way nothing falls between the two steps.

`/v1/signals` has the signals that are waiting or open. One that is no longer in it has ended. `/v1/signals/{id}` says how, as long as we [keep it](how-it-works.md#how-long-things-are-kept).

## When to load the list again

If your program keeps its own list of messages or signals, load it again in two cases:

* The error [`event_too_old`](errors.md#event_too_old) comes. The number is older than the [events we keep](how-it-works.md#how-long-things-are-kept), or it is from your other key. Load the list, then go on with the `event_number` from the error.
* Messages or signals were `off` and are `on` again. What happened in between [isn't sent later](how-it-works.md#when-something-is-off). If your program was never told `off`, it has missed nothing.

## Without an open connection

Some programs can't stay connected, for example one that a timer starts. They ask `/v1/events` with `after`, and get the same events as a list. Its `next_after` is the number for the next time. If `more` is true, there is more right now.

The stream is faster and needs fewer requests, so use it if you can.
