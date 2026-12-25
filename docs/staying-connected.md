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

Every event has a `number` that goes up. Save it once your program has handled the event. After an interruption or a restart, connect again with `after`:

```bash
curl -N -H "Authorization: Bearer YOUR_KEY" "https://api.axioncrypto.net/v1/stream?after=LAST_NUMBER"
```

You first get everything you missed, in the right order, and then what is new. Numbers can be skipped, so a gap doesn't mean that something is missing.

When you catch up, an event holds the message or signal as it stands now, not as it was then. Look at the signal's `status` before you do anything with it.

## Notice a dead connection

When nothing happens, the stream sends `connection.alive` again and again. If even that stops coming, the connection is dead: close it and connect again. If that fails, wait a little longer before every new attempt. The exact times are under [The stream](how-it-works.md#the-stream).

## When we close it

Before we close a connection, we say why in `connection.closing`. It has the same fields as an [error](errors.md). If `retry` is true, connect again after `retry_after` seconds. If it is false, something has to change first, and `what_to_do` says what.

## Begin with what is already there

A new stream begins with what comes next. If your program also needs the signals that are open right now:

1. Load `/v1/signals`, and `/v1/messages` if you want them.
2. Connect with `after` set to the `event_number` of the answer. With two answers, take the smaller one.

This way nothing falls between the two steps.

## Without an open connection

Some programs can't stay connected, for example one that a timer starts. They ask `/v1/events` with `after`, and get the same events as a list. Its `next_after` is the number for the next time. If `more` is true, there is more right now.

The stream is faster and needs fewer requests, so use it if you can.
