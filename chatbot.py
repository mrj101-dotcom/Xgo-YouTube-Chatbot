#!/usr/bin/env python3
"""
Garland YouTube Chatbot — YouTube only
=================================================
A simple YouTube chat bot starter. Local sample-chat mode — see README.md for live setup.

What it does:
  - Reads sample chat messages (sample_chat.json) and prints them.
  - Answers chat commands: !hello, !song, !uptime, !socials, !rules
    (plus the 20 commands listed in COMMANDS.md).
  - Also replies to normal chat — not just !commands: greetings,
    "how are you", "what game is this", "when do you stream",
    hype ("lets go", "gg", "wow"), and thank-yous.
  - Empathy layer: picks up on sad, stressed, frustrated, happy
    or distressed-sounding demo messages and gives a warm, canned,
    supportive reply. It is NOT a real mind, feelings, or a
    counsellor — see PERSONALITY.md. It never gives medical advice.
  - Interactive mode (--interactive): type chat messages and get
    replies in real time, offline, in the demo.
  - Stats: --stats prints a full session breakdown, and !stats /
    !topchatters work in chat. Top chatters are listed at the
    end of the demo. Commands have a 5-second cooldown (demo)
    to prevent spam; replies are still instant — no delays.
  - Moderates demo messages: flags banned words, caps spam, and
    link spam, and prints a moderation log.

What it does NOT do:
  - It is NOT connected to YouTube, Twitch, or Kick.
  - It does NOT read a real live chat, send real messages, time
    anyone out, or ban anyone on a real platform.
  - It does NOT use a real API key, OAuth token, or account.
    To connect it for real, a developer must use each platform's
    own API (see README.md), with their own account and key, and
    follow that platform's rules.
  - For live YouTube, see youtube_setup.py: that
    module is a dry-run / setup checker using the buyer's own key
    or token (from environment variables, never in code) and reuses
    the reply logic in this file. This file on its own still
    never connects to anything.

Run the demo:
  python3 chatbot.py --demo
  python3 chatbot.py --file sample_chat.json
  python3 chatbot.py --interactive
  python3 chatbot.py --help
"""

import argparse
import json
import os
import random
import re
import sys
import time
from collections import Counter

VERSION = "1.3.2"

DEFAULT_CONFIG = {
    "bot_name": "GarlandYouTubeBot",
    "stream_title": "Coolum Coast — Live Stream",
    "streamer": "Joel Garland",
    "current_song": "Golden Hour — Coolum Coast Walks",
    "uptime_minutes": 42,
    "socials": "YouTube: Garland Video  |  Twitch: garland_live  |  Kick: garlandlive",
    "rules": "Be kind. No spam, no links without permission, no hate. Have fun!",
    "banned_words": ["spamword", "freescam", "buyfollowers"],
    "max_caps_percent": 70,
    "command_cooldown_seconds": 5,
}


def load_json(path, kind):
    """Load a JSON file, with a clear error instead of a traceback."""
    if not path or not os.path.exists(path):
        print(f"Error: {kind} file not found: {path}")
        sys.exit(1)
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: {kind} file {path} is not valid JSON: {e}")
        sys.exit(1)
    except OSError as e:
        print(f"Error: could not read {kind} file {path}: {e}")
        sys.exit(1)
    return data


def load_config(path):
    """Load an optional config file; fall back to defaults."""
    if not path or not os.path.exists(path):
        return dict(DEFAULT_CONFIG)
    data = load_json(path, "config")
    if not isinstance(data, dict):
        print("Warning: config file must contain a JSON object; using defaults.")
        return dict(DEFAULT_CONFIG)
    merged = dict(DEFAULT_CONFIG)
    merged.update(data)
    return merged


def caps_percent(text):
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0
    upper = sum(1 for c in letters if c.isupper())
    return round(100 * upper / len(letters))


def moderate(msg, config):
    """Return a list of moderation flags for one message (demo only)."""
    flags = []
    text = msg.get("text", "")
    lowered = text.lower()
    for word in config.get("banned_words", []):
        if word.lower() in lowered:
            flags.append(f"banned word: '{word}'")
    if caps_percent(text) >= config.get("max_caps_percent", 70) and len(text) >= 10:
        flags.append(f"caps spam ({caps_percent(text)}% caps)")
    if len(re.findall(r"https?://\S+|www\.\S+", text)) >= 2:
        flags.append("link spam (2+ links)")
    if len(text) > 300:
        flags.append("message too long (>300 chars)")
    return flags


def pick(options):
    """Pick one reply variant at random, so the bot doesn't sound like a recording.

    Every variant says the same thing in different words. The bot is
    still picking from a short list of pre-written replies — it is
    not thinking, feeling, or understanding anything.
    """
    return random.choice(options)

# Empathy / sentiment layer — canned supportive replies, NOT a real
# mind, feelings, or a counsellor. The bot does not understand
# feelings; it matches simple words and gives a warm canned reply.
# It never gives medical advice. If a message sounds like someone
# is in distress, it suggests talking to a trusted person or a
# professional, and says plainly it is only a chat helper.
def empathy_reply(text):
    """Return a warm, supportive canned reply, or None."""
    t = text.lower().strip()
    # Distress first — always take this seriously, gently.
    # This reply is fixed on purpose: it is never varied or joked with.
    if any(w in t for w in ("want to die", "kill myself", "hurt myself",
                            "self harm", "self-harm", "end it all",
                            "don't want to be here", "dont want to be here")):
        return ("I'm really sorry you're feeling like that, and I'm glad "
                "you said something here. I'm only a chat helper — I can't "
                "help the way a real person can. Please reach out to a "
                "trusted person or a professional support service, and "
                "stay with someone if you can. You matter, and you don't "
                "have to carry this alone.")
    if any(w in t for w in ("sad", "depressed", "feeling down", "down today",
                            "lonely", "heartbroken", "cry", "crying", "bad day")):
        return pick([
            "Aw, I'm sorry you're having a hard day. Take your time — there's no rush here, and we're really glad you're here with us.",
            "That sounds tough, honestly. No rush at all, just hang with us for a bit. Glad you showed up.",
            "Sorry to hear that. Bad days happen — you're welcome here, take all the time you need.",
        ])
    if any(w in t for w in ("stressed", "anxious", "worried", "overwhelmed",
                            "can't cope", "cant cope", "exhausted", "so tired")):
        return pick([
            "That sounds like a lot to carry right now. Take a slow breath with us — you've got this, one step at a time.",
            "Yeah, that sounds really full-on. Breathe for a sec — one thing at a time, and we're here with you.",
            "Oof, that's a lot. No pressure here — just take it slow, you've got this.",
        ])
    if any(w in t for w in ("frustrated", "angry", "annoyed", "furious",
                            "so done", "fed up")):
        return pick([
            "I hear you — that sounds really frustrating. It's okay to feel that way. Take a moment, we're with you.",
            "Ugh, yeah, that's annoying. Fair enough to feel that way — take a breather, we're here.",
            "That'd frustrate anyone, honestly. Take a moment — no rush, we're with you.",
        ])
    if any(w in t for w in ("happy", "excited", "great news", "amazing day",
                            "so happy", "best day")):
        return pick([
            "That's wonderful — so glad to hear it! Thanks for sharing the good news with us, we're celebrating with you.",
            "Oh that's awesome! Love hearing that — we're all cheering with you over here.",
            "Yes! That's the good stuff. So happy for you — thanks for telling us!",
        ])
    return None


# Auto-replies to normal chat — not just !commands.
# These are canned demo replies. A real connected bot would wire
# the same ideas to its platform's chat API (see README.md).
def auto_reply(text, config):
    """Return a canned reply for normal chat, or None."""
    t = text.lower().strip()
    if any(w in t for w in ("how are you", "how's it going", "hows it going")):
        return pick([
            "Pretty good, thanks for asking! How's your day going?",
            "Doing great, thanks — enjoying the stream. How about you?",
            "Not bad at all! Thanks for asking. How are you doing today?",
        ])
    if any(w in t for w in ("what game", "what are you playing", "what are we playing")):
        return pick([
            f"Today we're playing {config['stream_title']} — hope you like it!",
            f"Today's game: {config['stream_title']}.",
            f"We're on {config['stream_title']} tonight — what do you reckon?",
        ])
    if any(w in t for w in ("when do you stream", "when are you live", "what time do you stream", "when is the next stream")):
        return pick([
            "We stream most evenings — check the channel page for real times.",
            "Usually most evenings! Follow the channel and you won't miss the next one.",
        ])
    if "what are the rules" in t or "whats the rules" in t or "what's the rules" in t:
        return pick([
            f"Chat rules: {config['rules']}",
            f"Quick rundown — {config['rules']}",
        ])
    if any(w in t for w in ("lets go", "let's go", "gg", "wow", "amazing", "love this", "great stream", "this is awesome")):
        return pick([
            "Let's gooo! Thanks for the hype!",
            "GG! That was a cracker.",
            "Woo! Love that energy — thanks for being here!",
        ])
    if any(w in t for w in ("thank", "thanks", "ty ", "ty!")):
        return pick([
            "You're welcome — thanks for being here!",
            "Anytime! Glad you're here.",
            "Of course — thanks for hanging out with us!",
        ])
    if any(w in t for w in ("good morning", "good afternoon", "good evening")):
        return pick([
            "Good day to you too! Welcome to the stream.",
            "Hey, good to see you! Welcome in.",
        ])
    if re.search(r"\b(hello|hi|hey|g'day|gday)\b", t):
        return pick([
            "Hey there! Welcome to the stream — type !commands to see what I can do.",
            "Hi! Good to see you — !commands shows you everything I can do.",
            "Hey, welcome in! Make yourself at home.",
        ])
    return None


# Command replies — canned demo replies, no network at all.
# `args` is the text after the command (e.g. "!shoutout CoolumCoastWalks"
# gives args="CoolumCoastWalks"). Community commands use it to send
# a link to another streamer's channel.
def command_reply(command, config, args=""):
    cmd = command.lower().strip()
    args = (args or "").strip()
    # Community commands that take a streamer name.
    # The name must be a single token — Twitch names have no spaces.
    def _streamer_name(args):
        parts = args.split()
        if len(parts) != 1:
            return None, len(parts) == 0
        name = parts[0].lstrip("@")
        if not re.fullmatch(r"[A-Za-z0-9_]{1,25}", name):
            return None, False
        return name, False

    if cmd in ("!shoutout", "!so"):
        name, missing = _streamer_name(args)
        if missing:
            return ("Shoutout to our amazing community! Try "
                    "!shoutout <streamer>, e.g. !shoutout CoolumCoastWalks, "
                    "to link their channel.)")
        if not name:
            return ("That doesn't look like a valid Twitch name — try "
                    "!shoutout <name> (one word, letters, numbers and _ only).")
        return (f"Shoutout to {name}! Go show them some love on YouTube: "
                f"https://youtube.com/@{name}")
    if cmd == "!raid":
        name, missing = _streamer_name(args)
        if missing:
            return "Raid hype! Thanks for bringing your community over!"
        if not name:
            return ("That doesn't look like a valid Twitch name — try "
                    "!raid <name> (one word, letters, numbers and _ only).")
        return (f"Raid hype! We're raiding {name} — go show them some love: "
                f"https://youtube.com/@{name}")
    if cmd == "!stats":
        return ("Stats are shown at the end of the session — run with "
                "--stats for the full breakdown.")
    if cmd == "!topchatters":
        return ("Top chatters are listed at the end of the session.")
    replies = {
        "!hello": pick([
            f"Hey! Welcome to the stream — I'm {config['bot_name']}. Glad you stopped by — type !commands to see what I can do.",
            f"Hi there! Good to see you. I'm {config['bot_name']} — !commands shows you the lot.",
            f"Hello, welcome in! I'm {config['bot_name']}. Make yourself at home.",
        ]),
        "!song": pick([
            f"That one's {config['current_song']} — good taste!",
            f"Now playing: {config['current_song']}",
            f"Currently on: {config['current_song']}. Turn it up!",
        ]),
        "!uptime": pick([
            f"We've been live about {config['uptime_minutes']} minutes now.",
            f"Live for {config['uptime_minutes']} minutes so far.",
        ]),
        "!socials": pick([
            f"Here you go: {config['socials']}",
            f"You can find us here: {config['socials']}",
        ]),
        "!rules": pick([
            f"Chat rules: {config['rules']}",
            f"Quick rundown — {config['rules']}",
        ]),
        "!commands": "Commands: !hello !song !uptime !socials !rules !discord !merch !donate !clip !lurk !hype !quote !weather !time !game !follow !raid !shoutout !poll !bet !help | Try !stats and !topchatters too",
        "!discord": pick([
            "Join the community Discord — link's in the stream description.",
            "Discord link's under the stream if you want to hang out with us more.",
        ]),
        "!merch": pick([
            "Merch is coming soon — check the links below the stream.",
            "No merch just yet — keep an eye on the links below the stream.",
        ]),
        "!donate": pick([
            "Thanks for thinking of donating! Donations aren't switched on yet, but the thought counts!",
            "Aw, thanks — donations aren't switched on yet, but the thought counts!",
        ]),
        "!clip": pick([
            "Clip it! Hit the clip button on your platform.",
            "That one's worth a clip — grab it with the clip button.",
        ]),
        "!lurk": pick([
            "Thanks for lurking! Enjoy the stream, no need to chat.",
            "Lurk away — good to have you here either way!",
        ]),
        "!hype": pick(["HYPE! Let's goooo!", "HYPE HYPE! Let's go!", "Let's gooo! The hype is real!"]),
        "!quote": pick([
            "Quote: 'Sky's the limit.' — Joel Garland",
            "Here's one for you: 'Sky's the limit.' — Joel Garland",
        ]),
        "!weather": pick([
            "Coolum Beach: 27°C, partly cloudy.",
            "Coolum Beach: 27°C and partly cloudy.",
        ]),
        "!time": "Stream time — check your own clock for the real time!",
        "!game": pick([
            f"Today's stream: {config['stream_title']}",
            f"We're playing {config['stream_title']} today — enjoy!",
        ]),
        "!follow": pick([
            "Thanks for the follow!",
            "Aw, thanks for following!",
        ]),
        "!raid": "Raid hype! Thanks for bringing your community over!",
        "!shoutout": "Shoutout to our amazing community! Add a username after the command, e.g. !shoutout CoolumCoastWalks.",
        "!poll": "Poll: what should we play next? 1) Coolum Beach 2) Byron Bay 3) Noosa — vote with 1, 2 or 3.",
        "!bet": "Bets are not open right now.",
        "!help": pick([
            "I'm GarlandBot. Try !commands to see what I can do.",
            "Hey, I'm GarlandBot — a chat bot. !commands shows you everything I can do.",
        ]),
    }
    return replies.get(cmd)


def get_reply(text, config):
    """Return the bot's reply for one chat message, or None.

    This is the single reply entry point, shared by the demo
    (--demo / --interactive) and by twitch_setup.py, so a live
    Twitch connection answers exactly like the demo does.
    Returns None when the message is an unknown !command (the
    caller prints the "try !commands" hint) or when normal chat
    has no canned auto-reply.
    """
    if not text or not text.strip():
        return None
    parts = text.strip().split(None, 1)
    first = parts[0]
    rest = parts[1] if len(parts) > 1 else ""
    if first.startswith("!"):
        return command_reply(first, config, rest)
    return empathy_reply(text) or auto_reply(text, config)


def welcome_message(user, config):
    """Welcome message for a new chatter joining the stream.

    Used by twitch_setup.py when someone joins the channel.
    In the demo (--demo / --interactive) there are no join events,
    so this is not used there — it is documented here so the live
    bot and the demo share the same wording.
    """
    name = (user or "").strip() or "friend"
    return pick([
        f"Welcome in, {name}! Glad you're here — type !commands to see what {config['bot_name']} can do, and be kind in chat.",
        f"Hey {name}, welcome! Good to have you here — !commands shows you what {config['bot_name']} can do.",
    ])



def new_stats():
    """A fresh per-session stats record (demo only)."""
    return {
        "total": 0, "command_replies": 0, "auto_replies": 0,
        "empathy_replies": 0, "flagged": 0, "unknown": 0,
        "cooldown_skipped": 0, "no_reply": 0,
        "commands": Counter(), "users": Counter(),
    }


def format_stats(stats):
    """One-line-per-figure session stats, for --stats / !stats."""
    replied = stats["command_replies"] + stats["auto_replies"]
    lines = [
        "Session stats:",
        f"  Messages seen: {stats['total']}",
        f"  Bot replies: {replied} "
        f"({stats['command_replies']} command, {stats['auto_replies']} auto, "
        f"{stats['empathy_replies']} of them empathetic)",
        f"  Commands used: {sum(stats['commands'].values())} "
        f"({len(stats['commands'])} different)",
        f"  Flagged for moderation: {stats['flagged']}",
        f"  Unknown commands: {stats['unknown']}",
        f"  Skipped by the 5-second cooldown: {stats['cooldown_skipped']}",
        f"  No reply: {stats['no_reply']}",
        f"  Chatters: {len(stats['users'])}",
    ]
    return "\n".join(lines)


def format_top_chatters(users, limit=5):
    """Top chatters by message count, most first, ties by name."""
    if not users:
        return "Top chatters: none yet."
    ranked = sorted(users.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    lines = ["Top chatters:"]
    for i, (user, count) in enumerate(ranked, 1):
        lines.append(f"  {i}. {user} — {count} message{'s' if count != 1 else ''}")
    if len(users) > limit:
        lines.append(f"  …and {len(users) - limit} more chatter(s).")
    return "\n".join(lines)


def cooldown_seconds(config):
    """Command cooldown in seconds (demo): 5 by default, from config."""
    try:
        return int(config.get("command_cooldown_seconds", 5))
    except (TypeError, ValueError):
        return 5

def run(messages, config, output=None, show_stats=False):
    """Process chat messages: print them, answer commands, log moderation."""
    if not isinstance(messages, list):
        print("Error: chat file must contain a JSON list of messages.")
        return 1
    print("Garland YouTube Chatbot — sample chat run.")
    print("Replies are generated locally from the sample chat;")
    print("no live chat is read and no messages are sent.")
    print(f"Stream: {config['stream_title']}  |  Bot: {config['bot_name']}\n")
    print(f"Commands have a {cooldown_seconds(config)}-second cooldown "
          "to prevent spam. Replies are instant — no artificial delays.\n")

    flagged = []
    answered = 0
    auto_replies = 0
    stats = new_stats()
    last_command = {}  # (user, command) -> message index, for the demo cooldown
    for idx, msg in enumerate(messages):
        if not isinstance(msg, dict):
            print("Warning: skipping a chat entry that is not an object.")
            continue
        platform = msg.get("platform", "?")
        user = msg.get("user", "?")
        text = msg.get("text", "")
        print(f"[{platform}] {user}: {text}")
        flags = moderate(msg, config)
        if flags:
            flagged.append((platform, user, text, flags))
            stats["flagged"] += 1
            print(f"  [MOD] Flagged — {'; '.join(flags)} (no action taken)")
        # A message that is a command gets a bot reply; normal
        # chat also gets a reply — empathy first, then greetings,
        # questions, hype, thank-yous — not just !commands.
        # Both go through get_reply(), the same logic twitch_setup.py uses.
        first = text.strip().split()[0] if text.strip() else ""
        stats["total"] += 1
        stats["users"][user] += 1
        if first.startswith("!"):
            stats["commands"][first.lower()] += 1
            # !stats / !topchatters answer from the live session stats.
            if first.lower() in ("!stats", "!topchatters"):
                reply = (format_stats(stats) if first.lower() == "!stats"
                         else format_top_chatters(stats["users"]))
                print(f"  [{config['bot_name']}] {reply}")
                answered += 1
                stats["command_replies"] += 1
                continue
            # 5-second cooldown, simulated in the demo by message order:
            # the same chatter repeating the same command within 5
            # messages is skipped, to prevent spam. Replies stay instant.
            key = (user, first.lower())
            if key in last_command and idx - last_command[key] < cooldown_seconds(config):
                print(f"  [{config['bot_name']}] (Cooldown — {first} was just used; "
                      f"wait {cooldown_seconds(config)} seconds. No reply sent.)")
                stats["cooldown_skipped"] += 1
                continue
            last_command[key] = idx
            reply = get_reply(text, config)
            if reply:
                print(f"  [{config['bot_name']}] {reply}")
                answered += 1
                stats["command_replies"] += 1
            else:
                print(f"  [{config['bot_name']}] Unknown command '{first}'. Try !commands.")
                stats["unknown"] += 1
        elif empathy_reply(text):
            reply = empathy_reply(text)
            print(f"  [{config['bot_name']}] {reply}")
            auto_replies += 1
            stats["auto_replies"] += 1
            stats["empathy_replies"] += 1
        elif auto_reply(text, config):
            reply = auto_reply(text, config)
            print(f"  [{config['bot_name']}] {reply}")
            auto_replies += 1
            stats["auto_replies"] += 1
        else:
            stats["no_reply"] += 1
    print(f"\nProcessed {len(messages)} messages.")
    print(f"Bot replies: {answered}  |  Auto-replies to normal chat: {auto_replies}  |  Flagged for moderation: {len(flagged)}")
    print(format_top_chatters(stats["users"]))
    if show_stats:
        print()
        print(format_stats(stats))
        if stats["commands"]:
            print("  Commands used:")
            for cmd, count in stats["commands"].most_common():
                print(f"    {cmd}: {count}")
    if flagged:
        print("\nModeration log (review by hand, no action taken):")
        for platform, user, text, flags in flagged:
            print(f"  [{platform}] {user}: {'; '.join(flags)}")
    print("\nTip: to read a live chat, connect your own account and key — see README.md.")
    if output:
        try:
            with open(output, "w", encoding="utf-8") as f:
                for platform, user, text, flags in flagged:
                    f.write(f"[{platform}] {user}: {'; '.join(flags)} | {text}\n")
            print(f"Moderation log written to: {output}")
        except OSError as e:
            print(f"Error: could not write moderation log to {output}: {e}")
            return 1
    return 0


def interactive(config, show_stats=False):
    """Type chat messages and get bot replies in real time (demo, offline)."""
    print("Garland YouTube Chatbot — interactive chat (local, works offline).")
    print("Type chat messages as if you were chatting in the stream.")
    print("The bot answers commands, greetings, questions and hype.")
    print("Type /quit to stop.\n")
    stats = new_stats()
    last_command = {}  # command -> last use time, for the 5-second cooldown
    print(f"Commands have a {cooldown_seconds(config)}-second cooldown "
          "to prevent spam. Type !stats or /stats for session stats, "
          "!topchatters for the top chatters. Replies are instant.\n")
    while True:
        try:
            text = input("Chat: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if not text:
            continue
        if text == "/quit":
            if show_stats:
                print(format_stats(stats))
                print(format_top_chatters(stats["users"]))
            print("Goodbye!")
            break
        if text == "/stats":
            print(format_stats(stats))
            print(format_top_chatters(stats["users"]))
            continue
        flags = moderate({"text": text}, config)
        if flags:
            print(f"  [MOD] Flagged — {'; '.join(flags)} (no action taken)")
            stats["flagged"] += 1
        first = text.split()[0]
        stats["total"] += 1
        stats["users"]["you"] += 1
        if first.startswith("!"):
            stats["commands"][first.lower()] += 1
            if first.lower() == "!stats":
                print(f"  [{config['bot_name']}] {format_stats(stats)}")
                stats["command_replies"] += 1
                continue
            if first.lower() == "!topchatters":
                print(f"  [{config['bot_name']}] {format_top_chatters(stats['users'])}")
                stats["command_replies"] += 1
                continue
            now = time.time()
            key = first.lower()
            if key in last_command and now - last_command[key] < cooldown_seconds(config):
                print(f"  [{config['bot_name']}] (Cooldown — {first} was just used; "
                      f"wait {cooldown_seconds(config)} seconds. No reply sent.)")
                stats["cooldown_skipped"] += 1
                continue
            last_command[key] = now
            reply = get_reply(text, config)
            if reply:
                print(f"  [{config['bot_name']}] {reply}")
                stats["command_replies"] += 1
            else:
                print(f"  [{config['bot_name']}] Unknown command '{first}'. Try !commands.")
                stats["unknown"] += 1
        elif empathy_reply(text):
            print(f"  [{config['bot_name']}] {empathy_reply(text)}")
            stats["auto_replies"] += 1
            stats["empathy_replies"] += 1
        elif auto_reply(text, config):
            print(f"  [{config['bot_name']}] {auto_reply(text, config)}")
            stats["auto_replies"] += 1
        else:
            print(f"  [{config['bot_name']}] (no auto-reply for that one — try hi, a question, or !commands)")
            stats["no_reply"] += 1
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Garland YouTube Chatbot — YouTube only (local sample-chat mode)."
    )
    parser.add_argument("--version", action="version", version="%(prog)s 1.3.2")
    parser.add_argument("--demo", action="store_true",
                        help="Run on the included sample_chat.json")
    parser.add_argument("--file", default=None,
                        help="Path to your own chat JSON file (a list of messages)")
    parser.add_argument("--config", default="config.json",
                        help="Optional JSON config file (default: config.json if present)")
    parser.add_argument("--output", default=None,
                        help="Where to write the moderation log")
    parser.add_argument("--interactive", action="store_true",
                        help="Interactive chat: type chat messages and get replies in real time")
    parser.add_argument("--stats", action="store_true",
                        help="Print a full session stats breakdown after the run")
    args = parser.parse_args()

    config = load_config(args.config)
    if args.interactive:
        return interactive(config, show_stats=args.stats)
    path = "sample_chat.json" if args.demo else args.file
    if not path:
        print("Error: use --demo, or --file <chat.json>. See --help.")
        return 1
    messages = load_json(path, "chat")
    return run(messages, config, output=args.output, show_stats=args.stats)


if __name__ == "__main__":
    sys.exit(main())
