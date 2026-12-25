# Axion API docs

The pages of [docs.axioncrypto.net](https://docs.axioncrypto.net). GitBook updates the site whenever something lands on `main`.

- `docs/` has the pages. `SUMMARY.md` is the menu.
- `openapi/axion-api.json` is a copy of [the API's own description](https://api.axioncrypto.net/v1/openapi.json). The reference is made from it, and so are `docs/errors.md` and `docs/how-it-works.md`. Don't edit those by hand.

After a change in the API:

```
python tools/build.py https://api.axioncrypto.net/v1/openapi.json
```

Before you push:

```
python tools/check.py
```

You need Python 3.10 or newer and nothing else.

Found a mistake? Open an issue, or write to us at [axioncrypto.net/support](https://axioncrypto.net/support).
