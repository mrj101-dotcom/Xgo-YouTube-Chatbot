# Gemini API readiness — Garland YouTube Chatbot

This product is **Gemini-ready**: it documents the correct Google Gemini API so a developer can wire it in with their own key. The demo itself runs offline with canned replies and does not call Gemini — no key is included, and none is needed to try it.

## The correct API (as of Dec 2026)

- **Provider:** Google Gemini API (Google AI Studio / Google Cloud)
- **Base URL:** `https://generativelanguage.googleapis.com/v1beta`
- **Default model:** `gemini-3.8-flash` — 1,048,576 token context, 64,000 token output, multimodal text/image/audio/video in, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026.
- **Pro option:** `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers.
- **Preview option:** `gemini-3-flash-preview` — $0.50/$3.00 per 1M tokens, 1M context.
- **Generate endpoint:** `POST /v1beta/models/gemini-3.8-flash:generateContent`
- **Auth:** API key in the `x-goog-api-key` header (or `?key=` query parameter)
- **Get a key:** the buyer creates their own free key at Google AI Studio (aistudio.google.com). No key is included in this product.

## Example request

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{"contents": [{"parts": [{"text": "Say hello to the chat!"}]}]}'
```

## Config

In `config.example.json` (copy it to `config.json` first):

```json
"gemini": {
  "api_key": "",
  "model": "gemini-3.8-flash",
  "pro_model": "gemini-3-pro",
  "endpoint": "https://generativelanguage.googleapis.com/v1beta"
}
```

Prefer the environment variable when you can:

```bash
export GEMINI_API_KEY='YOUR_KEY_HERE'
```

Never put a real key in code, in a shared file, or in chat. The placeholder above is empty on purpose.


No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

## What Gemini can do (for this product)

- **Multimodal:** text, image, audio and video input, so a bot could react to a screenshot or an image a chatter shares (where the platform allows it).
- **Long context:** it can hold a long conversation history (1,048,576-token context on Gemini 3.8 Flash), so replies can stay on-topic across a whole stream.
- **Fast:** `gemini-3.8-flash` is built for low-latency replies, which suits live chat.
- With your own key wired in, the bot could write free-form replies to YouTube live chat — greetings, questions, hype and shoutouts — instead of picking from the canned list, while the moderation flags and cooldown stay as they are.

## Honest limits

- This product does **not** beat Gemini on raw capability, model size, or scale. Gemini is a large model run by Google; this is a small, simple starter template.
- Gemini is not built in: the demo replies are canned and offline. A developer still has to wire the API call into the reply path, keep their key secret, and follow Google's usage rules and rate limits.
- Gemini use is billed by Google under the buyer's own account (free-tier limits apply) — that cost is not included in this product's one-off price.
- What this product honestly offers instead: a simple offline demo, a one-off price with no subscription, and a kit made to help people.
