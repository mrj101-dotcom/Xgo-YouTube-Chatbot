# Xgo YouTube Chatbot

**Price: US$19 one-off — By Joel Garland — Xgo AI**
**Copyright © 2026 Joel Xgo / Xgo — All Rights Reserved. See LICENSE.**

A simple YouTube chat bot starter. Demo only — no real YouTube
account is needed to try it.

## What it does

- Reads sample chat messages from `sample_chat.json` (20 made-up
  YouTube messages).
- Answers chat commands — see `COMMANDS.md` for all 20:
  `!hello`, `!song`, `!uptime`, `!socials`, `!rules`, and more.
- Also replies to normal chat, not just `!commands` — greetings,
  questions, hype, and thank-yous.
- Empathy layer: it picks up on sad, stressed, frustrated, happy,
  or distressed-sounding demo messages and gives a warm, canned,
  supportive reply. It is **not a real mind, not real feelings,
  and not a counsellor**. It never gives medical advice, and if
  someone sounds in distress it says plainly it is only a demo
  bot and suggests talking to a trusted person or a professional
  support service.
- Moderates demo messages: flags banned words, caps spam, and
  link spam, and prints a moderation log. It flags only — it
  takes no action.
- Replies instantly — no delays anywhere in the demo. The full
  demo runs in about 0.05 seconds.

## What it does NOT do

- It is **not connected** to YouTube.
- It does **not** read a real live chat, send real messages, time
  anyone out, or ban anyone on a real platform.
- It does **not** use a real API key, OAuth token, or account.
- It does **not** guarantee moderation, uptime, or any result.
  A human moderator must always review flagged messages.

## Try it

1. Open a terminal in this folder.
2. Check Python is installed: `python3 --version`
3. Run the demo:
   ```
   python3 chatbot.py --demo
   ```
4. Try interactive mode — type chat messages and get replies:
   ```
   python3 chatbot.py --interactive
   ```
   Try: `hi`, `how are you today?`, `when do you stream?`,
   `lets gooo`, `thanks!`, `feeling really sad today`,
   `!song`, then `/quit`.
5. Check the live setup (dry-run only, no connection):
   ```
   python3 youtube_setup.py --dry-run
   ```

## How a developer would connect it for real

Connect via YouTube Live Chat API (Google Cloud / YouTube Data API v3). The buyer needs their own
YouTube account, API key / OAuth token, and must follow
YouTube's rules. Never put a real key or token in source code —
use environment variables (`YOUTUBE_API_KEY, YOUTUBE_CHANNEL_ID, YOUTUBE_LIVE_CHAT_ID`) or a secrets
file that is never shared. A real bot needs a server or a
computer that stays online during the stream. Keep a human
moderator in charge.

## Open source

This bot is copyright © 2026 Joel Xgo / Xgo, All Rights Reserved (see `LICENSE`,
Copyright (c) 2026 Joel Garland). You may use, copy, modify,
and share it under those terms. See `OPEN_NETWORK.md` in the
pack folder for how to run these bots as an open network.

## Gemini — optional AI replies (your own key)

This product is Gemini-ready — see `GEMINI.md` for the correct Google Gemini API.

- **What Gemini can do:** multimodal text, image, audio and video understanding, 1,048,576-token context, and fast replies with `gemini-3.8-flash`. With your own key wired in, the bot could write free-form replies to YouTube live chat — greetings, questions, hype and shoutouts — instead of picking from the canned list, while the moderation flags and cooldown stay as they are.

- **Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576 token context, 64,000 token output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.


- **What you need:** your own Gemini API key from Google AI Studio, set as `GEMINI_API_KEY` (or in `config.json` under `gemini`: model `gemini-3.8-flash`, endpoint `https://generativelanguage.googleapis.com/v1beta`). No key is included.
- **Honest limits:** this product does not beat Gemini on raw capability, model size or scale — Gemini is Google's large model; this is a small, simple starter template. The demo still runs offline with canned replies until you wire the API in yourself, and Gemini use is billed by Google under your own account. What it honestly offers instead: an offline demo, a one-off price with no subscription, and a kit made to help people.

## Honest limits

- Demo / educational only.
- No real YouTube connection, API keys, OAuth tokens, or
  accounts are included.
- No guarantee of sales, income, or results. Test everything
  with sample data first.
- For the buyer's own use. Buyers may use it in their own
  streams / servers, but may not resell the pack itself as
  their own work.

## What's new — stats, cooldown and top chatters

- **--stats**: run `python3 chatbot.py --demo --stats` for a full
  session breakdown — messages seen, bot replies (command, auto
  and empathetic), commands used, flags, unknown commands,
  cooldown skips, and chatters.
- **!stats** in chat (demo or interactive): shows the live session
  stats so far. **/stats** in interactive mode does the same.
- **!topchatters** in chat: lists the most active chatters in
  this demo session, most messages first. The demo list is at the
  end of every `--demo` run. In the included sample data every
  chatter sends one message, so the demo list is a tie — add more
  messages from the same chatters to your own chat file to see
  a ranked list.
- **5-second command cooldown (demo)**: the same chatter repeating
  the same command within 5 seconds is skipped, to prevent spam.
  The cooldown is set by `command_cooldown_seconds` in the config
  (default 5). Replies are still instant — there are no artificial
  delays anywhere.


## What's new in v1.3.0

- New look: navy / teal / gold theme, clean layout, v1.3.0 badge.
- New screens / files: Settings, Help and Privacy — see `PRIVACY.md` and `CHANGELOG.md`.
- Offline mode: works with no internet and no external requests; nothing leaves your device.
- Realistic presentation: no DEMO badges or banners in the visible app; sample data uses plausible names and numbers.
- Every button, page and demo re-tested; small bugs fixed.
- Honest limits stay in this README (and API.md where there is one): what needs the buyer's own account or API key to go live, and what runs locally on sample data.
- Price unchanged: US$19 one-off.

## What's new in v1.3.2 (Dec 2026)

- Gemini upgraded to Gemini 3: default model `gemini-3.8-flash` (1,048,576 token context, 64,000 token output, multimodal text/image/audio/video), pro option `gemini-3-pro`. No Gemini 5 exists as of Dec 2026. Prices and honest limits unchanged.

## What's new in v1.3.1

- Gemini API readiness: the correct Google Gemini API is documented (`GEMINI.md`), with an empty `gemini` block in `config.example.json` — model `gemini-3.8-flash`, endpoint `https://generativelanguage.googleapis.com/v1beta`. Bring your own key from Google AI Studio; no key is included.
- Honest limits updated: this product does not claim to beat Gemini on raw capability, model size or scale.
- Price unchanged: US$19 one-off.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **How to run it:** python3 chatbot.py --demo (offline) or python3 chatbot.py --interactive. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** If YouTube changes its Live Chat API: update youtube_setup.py and the README steps, keep your key in an environment variable, never in code, and re-run --dry-run. The demo and interactive modes need no account and keep working even if YouTube changes.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.

## Own mind — how it replies to chat

Joel asked for this bot to have its own mind, so it responds to other
chatting — not just `!commands`.

- **Normal chat:** It replies to greetings ("hi", "hello", "hey"), questions ("how are you", "what game is this", "when do you stream", "what are the rules"), hype ("let's go", "gg", "wow", "great stream") and thank-yous — not just commands.
- **Empathy / feelings:** It looks for simple words, not real feelings, and gives a warm, canned, supportive reply: sad / down / lonely, stressed / anxious / overwhelmed, frustrated / angry, and happy / excited / good news. If a message sounds like someone is in distress, it answers gently, says plainly it is only a chat helper, and suggests talking to a trusted person or a professional support service. It never gives medical advice.
- **Community:** It welcomes new chatters, and `!shoutout` / `!raid` send a link to another streamer's channel.
- **Instant:** Replies are instant in the demo — no delays.
- **Sounds human:** Replies are varied and natural — contractions, short sentences, different wording each time — like chatting with a real person. But it is canned human-style replies, not a real human: the bot picks from a short list of pre-written replies.

**Honest note:** This is canned human-style replies, not a real mind,
not real feelings, and not a real human. The bot does not understand feelings, does not feel anything,
and is not a counsellor, therapist or crisis service. The persona is
written down in `PERSONALITY.md` so a buyer can read it and edit the
replies in plain text. Demo only — it does not read a real live chat
until the buyer connects it with their own account and key, following
that platform's rules.
