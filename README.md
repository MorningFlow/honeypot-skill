# Honeypot skill: catch whoever tries to use your keys

A skill for Claude Code (and Codex) that sets a trap in your app and tells you the moment someone springs it.

It's the trick from the video: you plant a **bait API key** that looks real but unlocks nothing. A normal user never touches it, so the only person who ever uses it is someone trying to break in, and when they do, you get an alert.

The skill asks where your app runs (Vercel, Supabase, Render, Railway, AWS, your own server...) and what you want to catch, then picks **one** trap that fits and sets it up with you step by step:

- **Bait API key** for your own backend: fires when someone uses the stolen key.
- **Canarytokens**: a fake AWS key, link, document or DNS name that alerts when it's used or opened. Free and hosted, so you don't run a server.
- **Decoy web route**: catches people probing your app.
- **OpenCanary**: a fake server on your network.
- **Decoy files** and **AI/MCP tool traps**.
- **The library**: 340+ open-source honeypots (fake databases, SSH shells, WordPress, ICS/SCADA, IoT...) to choose from when you need something specific.

It only calls the job done when three things are proven: the trap is running, a harmless test set it off, and the alert landed where you chose (email, Slack, Discord or a webhook).

## Install

Paste this into Claude Code:

```text
Clone https://github.com/MorningFlow/honeypot-skill into ~/honeypot-skill (git pull if it is already there), read ~/honeypot-skill/honeypot/README.md, and install the honeypot skill for this agent without overwriting an existing one.
```

Or by hand:

```sh
git clone https://github.com/MorningFlow/honeypot-skill.git ~/honeypot-skill

# Claude Code
mkdir -p ~/.claude/skills
test ! -e ~/.claude/skills/honeypot && cp -R ~/honeypot-skill/honeypot ~/.claude/skills/honeypot

# Codex
mkdir -p ~/.agents/skills
test ! -e ~/.agents/skills/honeypot && cp -R ~/honeypot-skill/honeypot ~/.agents/skills/honeypot
```

Restart the agent if it doesn't see the skill yet.

## Use

Open Claude Code in your app's folder and type:

```text
/honeypot Put a bait API key in my app and alert me by email if anyone uses it. Use guided mode.
```

Other things you can ask:

- "Help me choose a honeypot for my app"
- "Find me an SSH honeypot from the library"
- "Test my alerts"
- "Why didn't I get notified?"
- "Remove this honeypot"

To browse the library yourself:

```sh
cd ~/honeypot-skill/honeypot
python3 scripts/library.py categories
python3 scripts/library.py search "mysql"
```

## Good to know

- **Defensive only:** use it on apps and systems you own or are allowed to run.
- **Bait only works for your own services:** a fake key for someone else's service (OpenAI, Stripe...) can't alert you, because only that company sees it being used. The skill will tell you this and offer something that works.
- **No automatic blocking:** the skill never blocks anyone or revokes keys by itself. A trap can fire for innocent reasons (a scanner, a teammate), so you decide what happens next.
- **Silence isn't proof:** a trap only sees what touches it, so no alert doesn't mean nothing happened.
- **Some options cost money:** they use a hosted service or a separate machine, and the skill asks before creating anything billable or public.
- **Removing the skill doesn't remove the trap:** deleting the skill folder doesn't stop a decoy or cancel costs. Ask the skill to remove the honeypot first.

## Credits

This combines two open-source projects:

- [christianjohnston-ai/honeypot](https://github.com/christianjohnston-ai/honeypot) provides the setup engine, routes, alert helper, tests and research (MIT).
- [paralax/awesome-honeypots](https://github.com/paralax/awesome-honeypots) by jose nazario and contributors is the source of the honeypot library (The Artistic License 2.0). The converted copy in `honeypot/library/` stays under that licence.

The skill itself is MIT licensed (see [LICENSE](LICENSE)). [honeypot/NOTICE.md](honeypot/NOTICE.md) lists what changed and the third-party projects it refers to.
