---
description: The endpoints, the stream, limits and how to try every case.
---

# How the API works

The original messages and signals of Axion's analysts, for members' own software. The API only reads. It never places a trade and suggests no position size.

## Endpoints

They are all at `https://api.axioncrypto.net`. Every parameter and field is in the [reference](reference/README.md).

- `GET /v1/stream`: Every event, the moment it happens
- `GET /v1/events`: The same on request
- `GET /v1/messages`: The messages of the last 30 days
- `GET /v1/messages/{id}`: One message
- `GET /v1/messages/{id}/images/{number}`: A picture from a message
- `GET /v1/signals`: Every signal that is waiting or open
- `GET /v1/signals/{id}`: One signal, with the messages it came from
- `GET /v1/analysts`: The analysts
- `GET /v1/me`: Your key and what it may read
- `GET /v1/status`: Whether everything runs
- `GET /v1/openapi.json`: The API's description, for programs

## The words

A *message* is what an analyst wrote in Discord, word for word. A *signal* is what Axion read from it: coin, direction, entries, stop, targets, and how it ended. An *event* says that one of them is new or has changed.

## Keys

Send your key as `Authorization: Bearer <key>`, never in an address. A *test key* (`axion_test_…`) is free and works with made-up data: the same endpoints, every object marked `test: true`, coins that exist at no exchange. A *live key* (`axion_live_…`) needs an active membership with a payment on record. Both are made at [axioncrypto.net/account/api](https://axioncrypto.net/account/api). Keep the key in an environment variable, by convention `AXION_API_KEY`. In a web page only a test key works. With a live key, let a server of your own ask and hand on what the page shows.

## Getting everything

Keep `/v1/stream` open and remember the `number` of the last event you handled. After an interruption connect again with `after` set to it, and you get what you missed, up to 30 days back. Each of these events holds the message or signal as it stands now, so several can hold the same. Without `after` a stream begins with what comes next. If you also want what is already there, load `/v1/messages` and `/v1/signals` first, page by page as long as there is a `next_cursor`, then connect with `after` set to the smallest `event_number` of all these answers. Programs that can't keep a connection open ask `/v1/events` instead. A small Python program that does all of this: [github.com/kutpat/axion-api-example](https://github.com/kutpat/axion-api-example)

## When something is off

Axion can switch messages or signals off for a while. The stream stays open and says so at once in `connection.alive`; `/v1/events` says it in every answer. What happens meanwhile isn't sent later, so load `/v1/messages` or `/v1/signals` again once they are back `on`.

## How long things are kept

Messages, events and ended signals: 30 days. Signals that are waiting or open: as long as they are. Made-up data for test keys: two hours.

## The stream

The stream consists of server-sent events. Each has the lines `id` (the event's number), `event` (its type) and `data` (one line of JSON), and ends with an empty line. Three kinds have no `id`: `connection.opened` at the start, `connection.alive` when nothing else came for 15 seconds, and `connection.closing` before we close, with the reason, for example a membership that ended or a newer stream with the same key, and in `retry` whether to come back. If nothing arrives for 45 seconds, the connection is broken: connect again. Wait one second first, and twice as long after every failure, up to 30 seconds.

## What `open` means

Neither the analyst nor the market has ended the signal, as far as we know. Analysts sometimes forget to end one; `last_message_at` says when they last wrote about it. What only the market shows, like a target or a stop, arrives minutes later.

## Signatures

With `signature` a program can check that a message or signal comes from Axion. It is `<key id>.<Ed25519 signature in base64url>`, made over that message or signal without its `signature`, written as JSON with the keys sorted at every level, no spaces, and characters outside ASCII as they are (RFC 8785). Public keys, in base64url: `live1` is `3V7ssJy3HMo1gtDur6eATlP_NbCk7waikRe6hvtLh9Y`, and `test`, for made-up data, is `9W054dIMSBwh3M6IWYlUxQJ2dStrwl7lwCgkvMUNVTg`. A new key gets a new id and is listed here.

## Limits

60 requests a minute for each key, up to 20 of them at once; pictures are counted separately with the same numbers. Every answer says in `X-RateLimit-Remaining` how many are possible right now. 2 streams can be open for each key; one more closes the oldest. Opening one counts as a request, and 10 in a minute are the most.

## Errors

Errors all have the same shape (`Problem`): what happened, what to do, whether trying again helps, and after how many seconds. Decide by `code` and `retry`. Where `retry` is false, a person has to change something first, except for `event_too_old`, which a program can solve by itself. A program that waits for a person asks every five minutes at most.

[All errors](errors.md)

## Trying out every case

With a test key, every endpoint that needs a key takes `simulate=<error code>` and answers with that error, even with one it never gives by itself. `after=1` leads to a real `event_too_old`, which a program should get over without help. `/v1/stream` and `/v1/events` also take the name of a short story, which always goes the same way:

- `message_posted`: a message with a picture.
- `message_edited`: a message, then the analyst changes it.
- `message_deleted`: a message, then the analyst removes it. Whoever was away only gets the deletion.
- `signal_created`: a message, then the signal Axion read from it.
- `signal_updated`: a signal that changes in every way there is and stays open.
- `signal_closed`: a signal that reaches its first target and then its stop.
- `signal_cancelled`: a signal whose entry is never reached.
- `connection_closing`: like `signal_closed`, but after two events the stream ends with `connection.closing`. Connect again with the last number and you get the rest.
- `connection_lost`: the same, but the connection breaks without a word.
- `switched_off`: a message, then signals are off for a moment. The one made meanwhile isn't sent, only its next change.
- `bad_signature`: a message, then a signal with a wrong signature. A program that checks signatures leaves it out.

Every story has event numbers of its own, beginning with 1, so leave `after` out. When it is told, the stream stays open and quiet. `/v1/events` tells it all at once, like after an interruption: every event already shows how it ends. Its messages, signals and pictures can also be loaded one by one.

## What can change

Fields, event types and words (another `end_reason`, for example) may be added to `/v1`; ignore what you don't know. Nothing is removed and nothing gets another meaning.
