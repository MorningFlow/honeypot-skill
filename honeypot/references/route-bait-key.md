# Bait API key: a decoy key that only an attacker would ever use

Use when the person says some version of "put a fake key in my code so I know if someone steals it". It is the most common request for this skill. First find out **whose key** the bait imitates, because that decides the mechanism:

| The bait looks like... | Mechanism | Route |
|---|---|---|
| A key for **their own API/backend** (their app checks API keys or bearer tokens) | Their backend recognises the bait value and records an event | This file, section A |
| An **AWS** access key | Provider-issued Canarytoken AWS key; fires when someone uses it against AWS | [route-canarytokens.md](route-canarytokens.md) (AWS keys row) |
| A secret that a person or tool would **open as a link, file or DNS name** | Hosted web/DNS/document token | [route-canarytokens.md](route-canarytokens.md) |
| A key for **someone else's service** (OpenAI, Stripe, Anthropic, Supabase service key, etc.) | Not possible as a working tripwire: that provider, not the user, sees its use | Say so plainly. Offer A (bait for their own API) or an AWS/web token placed next to the real secrets instead |

Never use a real key with a low balance, a revoked real key, or a key from another person's account as bait. Never weaken real authentication to make a bait key "work".

**Trigger:** a request presents the bait value to the user's own backend and the handler records it. Planting, reading or copying the key does not fire anything: the attacker has to *use* it. Silence does not prove nobody copied it.

## A. Bait key for the user's own API

1. **Find the key check.** Inspect (read-only) where the backend validates API keys or bearer tokens: middleware, auth guard, edge function, API gateway rule. Confirm the environment (development/staging/production) and an existing durable event or log sink. Do not print `.env` files or real keys.
2. **Mint the bait.** Generate a value that matches the shape of the user's real keys (same prefix and length), never a real key:

   ```sh
   python3 -c "import secrets; print('sk_live_' + secrets.token_hex(20))"   # adapt the prefix to their real format
   ```

   Store the bait value as a secret in the platform's secret manager under a clearly named variable (for example `DECOY_API_KEY`). The value itself may sit in plain sight in the bait location; it grants nothing.
3. **Recognise it before normal auth.** In the existing key check, compare the presented key with the bait (constant-time comparison where the language offers it). On a match: write one event with a generated UUID, UTC time, the decoy alias, route, method and source IP; then answer exactly like an invalid key (same status, body and timing). Never grant access, never echo the key, never include headers, body or query string in the event. Every other request keeps the existing behaviour.

   ```js
   // Node/Express-style sketch: adapt to the project's framework and event sink.
   import crypto from "node:crypto";
   const BAIT = process.env.DECOY_API_KEY ?? "";
   const same = (a, b) => a.length === b.length && crypto.timingSafeEqual(Buffer.from(a), Buffer.from(b));
   export function baitKeyCheck(req, res, next) {
     const key = (req.get("x-api-key") || req.get("authorization")?.replace(/^Bearer /i, "") || "").trim();
     if (BAIT && key && same(key, BAIT)) {
       recordDecoyEvent({ id: crypto.randomUUID(), at: new Date().toISOString(), decoy: "bait-api-key",
                          route: req.path, method: req.method, ip: req.ip });   // durable sink, see route-app-decoy.md step 3
       return res.status(401).json({ error: "invalid api key" });             // identical to a normal bad key
     }
     next();
   }
   ```

4. **Plant the bait** where an attacker looks and a legitimate user never does, after the person approves the exact spot: a commented-out config line, an old `.env.example`-style file in a private repo, a "legacy" constant in client code, a private doc. Avoid places that automated tools use (CI variables, test fixtures that run), or every build fires it. Secret scanners (GitHub, GitGuardian) may flag it: record that as an expected benign trigger or use a placement they skip.
5. **Alerts and validation.** Delivery, retries and the three gates follow [route-app-decoy.md](route-app-decoy.md) steps 3, 5, 6 and 8 and [alerts.md](alerts.md). The controlled trigger is one request with the bait key from a known machine inside a recorded UTC window, for example:

   ```sh
   curl -s -o /dev/null -w "%{http_code}\n" -H "x-api-key: $DECOY_API_KEY" https://staging.example.com/api/anything
   ```

   Expected: the same status as an invalid key, one matching event, and the alert received at the chosen destination.

Setup estimate (engineering judgement): 30–90 minutes when the app already has an event sink and a notification path; longer when those must be added. No new paid service is needed for A.

## What an alert means

Someone presented a value that was only ever written in the bait location. Likely causes: the bait location leaked (repo, laptop, backup, client bundle), a teammate or tool tested it, or a secret scanner checked it. It does not prove the real keys were taken. Suggest next steps (look at the source IP and access logs, check who can read the bait location, rotate the real secrets stored next to it), but never block users or revoke production credentials automatically.
