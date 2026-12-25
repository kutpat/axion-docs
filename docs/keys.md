---
description: The two kinds, and where the key goes.
---

# Keys

Every request needs a key. Only `/v1/status` and `/v1/openapi.json` work without one.

|  | Test key | Live key |
| --- | --- | --- |
| What it gets | Made-up messages and signals | The real ones |
| What you need | An Axion account | A paid membership |
| How it begins | `axion_test_` | `axion_live_` |

You make both at [axioncrypto.net/account/api](https://axioncrypto.net/account/api). Both use the same address and the same endpoints, so a program that works with one works with the other. Every message and signal of a test key says `"test": true`.

## Sending the key

The key goes into a header, with every request:

```
Authorization: Bearer <your key>
```

It never goes into the address.

## Giving the key to your program

Put it into the environment variable `AXION_API_KEY` and let your program read it from there. Our example does it that way, and so do the instructions for AI agents.

In a web page only a test key works. With a live key, let a server of your own ask the API and hand on what the page shows.

## What a key may read

`/v1/me` tells you which key you are using, what it may read and until when, what is left of its limits, and its latest errors. Ask it first when something doesn't work.

A live key works as long as your paid membership does. If you renew, the same key goes on working.

## Replacing a key

You have one key of each kind. You see it when you make it, so save it right away. If you lose it, make a new one. The old one then stops working.

Your live key is for you alone. Don't pass on the key, the messages or the signals.
