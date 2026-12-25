---
description: Read our analysts' messages and signals with your own software.
---

# Axion API

Your program gets two things: every message an analyst writes, word for word, and the signal Axion reads from it, with coin, direction, entries, stop and targets. It connects once and receives each new one as it comes out.

The API only reads. What your software does with a message or a signal is up to you.

## Where to go

| Page | What it is for |
| --- | --- |
| [Quick start](quick-start.md) | From a free test key to your first signal, also with an AI agent |
| [Keys](keys.md) | The two kinds, and where the key goes |
| [Messages and signals](messages-and-signals.md) | What you get, and how the two belong together |
| [Staying connected](staying-connected.md) | Getting everything, also after an interruption |
| [Errors](errors.md) | What each one means, and what to do about it |
| [How the API works](how-it-works.md) | All endpoints, limits and test cases on one page |
| [Reference](reference/README.md) | Every parameter and field, with examples |

## How it works

1. An analyst writes in Discord. Your program gets the message.
2. If the message is about a signal, Axion reads it. Your program gets the signal.
3. The analyst changes something, or the price reaches an entry or a target. Your program gets the signal as it stands then.
4. The signal ends. Your program gets it a last time, with the reason.

## The words

| Word | What it means here |
| --- | --- |
| Message | What an analyst wrote in Discord, word for word |
| Signal | What Axion read from it, and how it goes on |
| Event | Tells your program that a message or a signal is new or has changed |
| Analyst | Writes the messages and gives the signals |
| Member | Somebody with an Axion membership |
| Test key | Free, and gets made-up messages and signals |
| Live key | Comes with a paid membership, and gets the real ones |

## For software

* These docs in one list, made for AI agents: [docs.axioncrypto.net/llms.txt](https://docs.axioncrypto.net/llms.txt)
* The whole API as an OpenAPI description: `https://api.axioncrypto.net/v1/openapi.json`

## Help

Write to us at [axioncrypto.net/support](https://axioncrypto.net/support). If it is about an error, add its `request_id`.

***

Trading involves substantial risk of loss. Nothing here is financial advice and no outcome is promised. Past results do not indicate future performance. Axion Trading is not a licensed financial adviser.
