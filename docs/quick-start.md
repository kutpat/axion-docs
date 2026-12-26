---
description: From a free test key to your first signal.
---

# Quick start

## Make a test key

Sign in at [axioncrypto.net/account/api](https://axioncrypto.net/account/api) and make a test key. It is free and needs no membership. It gets made-up messages and signals that behave like the real ones, so you can build everything with it.

## See your first signal

Put your key into this command and run it in a terminal. On Windows, write `curl.exe` instead of `curl`.

```bash
curl -N -H "Authorization: Bearer YOUR_TEST_KEY" "https://api.axioncrypto.net/v1/stream?simulate=signal_created"
```

After a short hello from the API you see a message from an analyst, and then the signal Axion read from it. This is the message, shortened:

```json
{
  "number": 1,
  "type": "message.posted",
  "message": {
    "id": "TEST-1577323384012800400",
    "analyst": { "id": "test-a", "name": "Test analyst A" },
    "text": "Long AXTEST1 here at 100, SL 95, TP 110 and 120"
  }
}
```

And this is the signal, shortened too:

```json
{
  "number": 2,
  "type": "signal.created",
  "signal": {
    "id": "TEST-2026-12-01-00041",
    "status": "open",
    "symbol": "AXTEST1USDT",
    "side": "long",
    "entries": [{ "label": "Entry 1", "type": "market", "price": "100" }],
    "stop": { "price": "95" },
    "targets": [
      { "label": "TP1", "price": "110" },
      { "label": "TP2", "price": "120" }
    ],
    "messages": ["TEST-1577323384012800400"]
  }
}
```

The connection stays open, because that is how your program gets the next one. Press Ctrl+C to end it.

`simulate` plays a short story. There is one for [every case](how-it-works.md#trying-out-every-case) your program can meet. Without `simulate`, a test key gets new made-up messages and signals all the time, a few every minute.

## Write your program

Start from our [example in Python](https://github.com/kutpat/axion-api-example). It stays connected, remembers where it was and comes back after an interruption. Your own code goes into one function, `on_event()`.

```bash
git clone https://github.com/kutpat/axion-api-example
cd axion-api-example
pip install -r requirements.txt
```

It reads the key from the environment variable `AXION_API_KEY`. On a Mac or Linux you set it like this:

```bash
export AXION_API_KEY="YOUR_TEST_KEY"
```

And like this in PowerShell on Windows:

```powershell
$env:AXION_API_KEY = "YOUR_TEST_KEY"
```

Then play the same story:

```bash
python listen.py signal_created
```

Any other language works too. It has to send a header and read [server-sent events](staying-connected.md).

## Let an AI agent write it

Copy this into Claude Code, Cursor or another agent and finish the last line. Give the agent your key as an environment variable, not in the chat.

{% prompt description="Build a program with the Axion API" defaultExpanded="full" %}
```markdown
Build a program that uses the Axion API. It gives Axion members the analysts' original messages and the signals we read from them, live.

Read this first: https://docs.axioncrypto.net/llms.txt
Every endpoint, field, event and error: https://api.axioncrypto.net/v1/openapi.json

Start with my test key. It gets made-up data and can play every kind of event on demand.
Read the key from the environment variable AXION_API_KEY. Never write it into code, logs or this chat.

What I want the program to do:
```
{% endprompt %}

## Switch to the real ones

Make a live key in the same place and put it into the same environment variable. The code of your program stays as it is. Let it start empty, though: the last number and everything else it saved belong to the test key.
