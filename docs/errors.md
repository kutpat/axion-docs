---
description: What each one means, and what to do about it.
---

# Errors

Errors all have the same shape (`Problem`): what happened, what to do, whether trying again helps, and after how many seconds. Decide by `code` and `retry`. Where `retry` is false, a person has to change something first, except for `event_too_old`, which a program can solve by itself. A program that waits for a person asks every five minutes at most.

```json
{
  "type": "https://docs.axioncrypto.net/errors#invalid_parameter",
  "title": "A parameter isn't right",
  "status": 400,
  "code": "invalid_parameter",
  "detail": "`limit` is `500`, but it has to be a whole number from 1 to 200.",
  "what_to_do": "Correct the parameter named in `detail`.",
  "retry": false,
  "request_id": "5b0f6c1e-8a43-4d0e-9c57-2f1f7a6be310"
}
```

- `type`: The place in the docs that explains this error.
- `title`: The error in a few words. Always the same for one `code`.
- `status`: The HTTP status.
- `code`: Which error it is. Check this one in your program.
- `reason`: For `membership_required`: what is missing. `discord_not_linked`: the Axion account has no Discord account linked. `no_membership`: there is none. `ended`: it has ended. `paused`: it is paused. `no_payment`: it has no payment on record, like a trial, free days or a gift. `role_missing`: the Discord account doesn't have the VIP role.
- `detail`: What happened this time.
- `what_to_do`: The next step.
- `retry`: Whether the same request can work later.
- `retry_after`: In how many seconds. Always there when `retry` is true, and also in the header `Retry-After`.
- `event_number`: For `event_too_old`: where to go on.
- `request_id`: Name it when you ask support.

## All errors

| Code | Status | What happened | `retry` |
| --- | --- | --- | --- |
| [`key_missing`](#key_missing) | 401 | This needs an API key | false |
| [`key_malformed`](#key_malformed) | 401 | This is not a complete key | false |
| [`key_unknown`](#key_unknown) | 401 | This key doesn't work | false |
| [`key_in_address`](#key_in_address) | 400 | A key was sent in the address | false |
| [`https_required`](#https_required) | 403 | This needs https | false |
| [`membership_required`](#membership_required) | 403 | This needs an active membership | false |
| [`blocked`](#blocked) | 403 | This account can't use the API | false |
| [`invalid_parameter`](#invalid_parameter) | 400 | A parameter isn't right | false |
| [`not_found`](#not_found) | 404 | There is nothing here | false |
| [`read_only`](#read_only) | 405 | This API only reads | false |
| [`event_too_old`](#event_too_old) | 410 | We can't go on from that number | false |
| [`rate_limited`](#rate_limited) | 429 | Too many requests | true |
| [`too_many_connections`](#too_many_connections) | 429 | Too many connections | true |
| [`address_locked`](#address_locked) | 429 | Too many wrong keys | true |
| [`busy`](#busy) | 503 | The API is very busy | true |
| [`messages_off`](#messages_off) | 503 | Original messages are switched off | true |
| [`signals_off`](#signals_off) | 503 | Signals are switched off | true |
| [`api_off`](#api_off) | 503 | The API is switched off | true |
| [`data_not_current`](#data_not_current) | 503 | We can't confirm that this is current | true |
| [`image_not_ready`](#image_not_ready) | 503 | This picture isn't here yet | true |
| [`restarting`](#restarting) | 503 | The API is restarting | true |
| [`internal_error`](#internal_error) | 500 | Something went wrong on our side | true |

## key_missing <a href="#key_missing" id="key_missing"></a>

**This needs an API key** (401)

The request has no key.

**What to do:** Send your key in the header `Authorization: Bearer <key>`. You can make a free test key at [axioncrypto.net/account/api](https://axioncrypto.net/account/api).

## key_malformed <a href="#key_malformed" id="key_malformed"></a>

**This is not a complete key** (401)

The key is cut off or mistyped.

**What to do:** Copy the key again from where you saved it. If you don't have it any more, replace it at [axioncrypto.net/account/api](https://axioncrypto.net/account/api).

## key_unknown <a href="#key_unknown" id="key_unknown"></a>

**This key doesn't work** (401)

The key was replaced or deleted, or it never existed.

**What to do:** Make a new key at [axioncrypto.net/account/api](https://axioncrypto.net/account/api). A key made just now works within a few seconds.

## key_in_address <a href="#key_in_address" id="key_in_address"></a>

**A key was sent in the address** (400)

The key is part of the address. It belongs in a header.

**What to do:** Replace the key at [axioncrypto.net/account/api](https://axioncrypto.net/account/api), and send the new one in the header `Authorization: Bearer <key>`.

## https_required <a href="#https_required" id="https_required"></a>

**This needs https** (403)

The request came over plain http.

**What to do:** Use `https://api.axioncrypto.net`. If you sent a key, replace it at [axioncrypto.net/account/api](https://axioncrypto.net/account/api).

## membership_required <a href="#membership_required" id="membership_required"></a>

**This needs an active membership** (403)

A live key only works with a membership that has a payment on record. `reason` says what is missing.

**What to do:** It depends on `reason`: follow `what_to_do` in the answer. A test key works without a membership.

## blocked <a href="#blocked" id="blocked"></a>

**This account can't use the API** (403)

Axion has blocked API access for this account.

**What to do:** Contact support at [axioncrypto.net/support](https://axioncrypto.net/support).

## invalid_parameter <a href="#invalid_parameter" id="invalid_parameter"></a>

**A parameter isn't right** (400)

A parameter is unknown or has a value that isn't possible.

**What to do:** Correct the parameter named in `detail`.

## not_found <a href="#not_found" id="not_found"></a>

**There is nothing here** (404)

The address or the id doesn't exist, or what it stood for is no longer kept.

**What to do:** All endpoints are listed at [docs.axioncrypto.net](https://docs.axioncrypto.net).

## read_only <a href="#read_only" id="read_only"></a>

**This API only reads** (405)

The request used another method than GET.

**What to do:** Use GET. Nothing can be changed through this API.

## event_too_old <a href="#event_too_old" id="event_too_old"></a>

**We can't go on from that number** (410)

The number is older than the events we keep, or it comes from the other kind of key: real and made-up events have numbers of their own.

**What to do:** Load `/v1/messages` and `/v1/signals` again, then go on with `after` set to the `event_number` given here.

## rate_limited <a href="#rate_limited" id="rate_limited"></a>

**Too many requests** (429)

A key can make 60 requests a minute, up to 20 of them at once. Pictures are counted separately. Without a key it is less.

**What to do:** Wait `retry_after` seconds. If you ask for news again and again, open `/v1/stream` instead: one connection gets every event the moment it happens.

## too_many_connections <a href="#too_many_connections" id="too_many_connections"></a>

**Too many connections** (429)

A key opened more than ten streams within a minute. Two can be open at the same time; one more closes the oldest, with this code.

**What to do:** Wait `retry_after` seconds. After a lost connection, wait one second before the next attempt and twice as long after every failure, up to 30 seconds.

## address_locked <a href="#address_locked" id="address_locked"></a>

**Too many wrong keys** (429)

Too many requests came with a wrong key.

**What to do:** Check which key your program sends, and wait as long as `retry_after` says.

## busy <a href="#busy" id="busy"></a>

**The API is very busy** (503)

The API has a lot to do right now. Connections that are open go on.

**What to do:** Wait `retry_after` seconds and try again.

## messages_off <a href="#messages_off" id="messages_off"></a>

**Original messages are switched off** (503)

Axion has switched the original messages off for now.

**What to do:** Try again later. `/v1/status` shows when they are back.

## signals_off <a href="#signals_off" id="signals_off"></a>

**Signals are switched off** (503)

Axion has switched the signals off for now.

**What to do:** Try again later. `/v1/status` shows when they are back.

## api_off <a href="#api_off" id="api_off"></a>

**The API is switched off** (503)

Axion has switched the API off for now.

**What to do:** Try again later and go on after the last event you handled. `/v1/status` shows when it is back.

## data_not_current <a href="#data_not_current" id="data_not_current"></a>

**We can't confirm that this is current** (503)

We can't tell right now whether we have the newest data, so we don't show any.

**What to do:** Try again in `retry_after` seconds. `/v1/status` shows when it works again.

## image_not_ready <a href="#image_not_ready" id="image_not_ready"></a>

**This picture isn't here yet** (503)

Axion hasn't received this picture from Discord yet.

**What to do:** Try again in `retry_after` seconds.

## restarting <a href="#restarting" id="restarting"></a>

**The API is restarting** (503)

The API is being updated, which takes a few seconds.

**What to do:** Try again in `retry_after` seconds and go on after the last event you handled.

## internal_error <a href="#internal_error" id="internal_error"></a>

**Something went wrong on our side** (500)

This is our mistake, not yours.

**What to do:** Try again in a moment. If it stays, tell support the `request_id`: [axioncrypto.net/support](https://axioncrypto.net/support).
