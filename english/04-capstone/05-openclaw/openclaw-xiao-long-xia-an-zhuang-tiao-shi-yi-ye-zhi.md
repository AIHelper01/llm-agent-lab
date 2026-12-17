<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/05_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Openclaw/OpenClaw%EF%BC%88%E5%B0%8F%E9%BE%99%E8%99%BE%EF%BC%89%E5%AE%89%E8%A3%85%E8%B0%83%E8%AF%95%E4%B8%80%E9%A1%B5%E7%BA%B8.md -->

# Set up and test OpenClaw

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/05_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Openclaw/OpenClaw%EF%BC%88%E5%B0%8F%E9%BE%99%E8%99%BE%EF%BC%89%E5%AE%89%E8%A3%85%E8%B0%83%E8%AF%95%E4%B8%80%E9%A1%B5%E7%BA%B8.md)

Check the local environment, start the service and try a simple message. Keep the service log open so you can see where the request stops.

**Discuss**  Did the request reach the service, the model or a tool?

---

---

## Predeployment preparation

### System requirements
| Item         | Request                                                  |
| ------------ | ----------------------------------------------------- |
| **Operating systems** | Windows 11 / macOS 12+ / Linux (Ubuntu/Debian/CentOS) |
| **Node.js**  | Version 22.x or 24.x (Recommended 24)                          |
| **Memory**     | At least 2GB (recommendation 8GB+)                             |
| **Disk Space** | Retention of 2.5 GB and above                                       |
| **Network**     | Accessible Extranets (for download dependency)                            |

### Environmental inspection
```bash
node -v    # Check Node.js version
npm -v     # Check the npm version
```

Assuming that it is not installed, the following tips appear:
```
(base) root@will-Ubuntu:~# node -v
Command not found “node”,However, it can be installed through the following packages:
apt install nodejs
(base) root@will-Ubuntu:~# npm -v
Command not found “npm”,However, it can be installed through the following packages:
apt install npm
(base) root@will-Ubuntu:~#

```
First installation completed:
```
# Update System
apt update

# Install necessary tools
apt install -y curl

# Add NodeSource repository (as in Node.js. 18x)
curl -fsSL https://deb.nodesource.com/setup_18.x | bash -

# Installation Node.js (npm automatically installed)
apt install -y nodejs

# Validation installation
node -v
npm -v
```


---

## Installation

### Npm Global Installation (Recommended)

```bash
# Configure domestic mirrors (optional, speed down download)
npm config set registry https://registry.npmmirror.com

# Global installation
npm install -g openclaw@latest
```

Example on Ubuntu:

```
(base) root@will-Ubuntu:~# npm config set registry https://registry.npmmirror.com
(base) root@will-Ubuntu:~# npm install -g openclaw@latest
npm warn deprecated node-domexception@1.0.0: Use your platform's native DOMException instead

added 1 package, and changed 458 packages in 53s

84 packages are looking for funding
  run `npm fund` for details
(base) root@will-Ubuntu:~# openclaw --version
OpenClaw 2026.3.24 (cff6dc9)

```

**Windows User Additional Steps** :

```powershell
# Run PowerShell as administrator, install Node.js first
winget install OpenJS.NodeJS.LTS -e --source winget

# Install PM2 process management tool (for backstage running)
npm install -g pm2
```

---



Other methods:

- Officially install scripts
- Docker deployment (suitable for cloud server/VPS)
- Source Compiler (Developer/Advanced User)



### Upgrade

Update (global installation):

```
npm i -g openclaw@latest
```



### Unmount

Use the built-in unmounting program:

```
openclaw uninstall
```

---





## Channel, prepare for Feishu



> Reference network: https://docs.openclaw.ai/channels/feishu

OpenClaw can communicate with you on any chat application you have already used. Each channel is connected through the Gateway gateway. All channels support text; media and face-response support varies.

Supported platforms:

- BlueBubbles
- Discord
- Flying Book.
- grammY
- Google Chat
- iMessage
- LINE
- Matrix
- Mattermost
- Microsoft Teams
- Nextcloud Talk
- Nostr
- Signal
- Slack
- Telegram
- Tlon
- Twitch
- WhatsApp
- Zalo
- Zalo Personal



Here's the example of the book.

## Initialise Configuration

After running the installation, the system will automatically or manually start the configuration wizard:

```bash
openclaw onboard --install-daemon
```

**Configure steps:**Summary of key steps:

1. **Initialization and security confirmation**

- Run `openclaw onboard --install-daemon` Start installation wizard
- Read and receive security warnings (individuals use default borders, multiple users need to be strengthened)
- Selection **QuickStart** Mode

2. **Model Configuration**

- Selection **Kimi Code** As a model provider
- Enter API Key:`YOUR_API_KEY`
- Default model set to `kimi/kimi-code`

3. **Message Channel Configuration**(Selection Feishu/Flying Book)

- **App ID**: `cli_a94dae300938dbc8`
- **App Secret**: `S6FG0NVRGzQ8kievOGccKfop7qKiG62f`
- Connection mode:**WebSocket**
- Domain name:**feishu.cn**(Chinese version)
- Group chat strategy:**Open**(All group conversations need to be @ so as to respond)

4. **Tools and skills configuration**

- **Web Search**: chooseavily (but not API Key, not available for the time being)
- **Skills**: Try installation `summarize` Failed (Loss Homebrew)
- Skipped other API configurations (Google Places, Notion, OpenAI Whitsper, ElevenLabs)

5. **Automatic hooks**(Hooks)

Enable 4 default hooks:
- `boot-md`(start Markdown)
- `bootstrap-extra-files`(Additional file guide)
- `command-logger`(Order log)
- `session-memory`(session memory)

6. **Service deployment**

- Install **systemd user service**: `~/.config/systemd/user/openclaw-gateway.service`
- Gateway Address:`127.0.0.1:18789`
- Control panel:http://127.0.0.1:18789/

7. **First Start**(TUI)

- It's through. `openclaw tui` Start terminal interface

- Send a wake-up call:"Wake up, my friend!"

- User defined Agent identity:
  1. **Name**: Will
  2. **Role**: Artificial intelligence assistant
  3. **Style**: Professional
  4. **Emoji**Random:

8. **Current Status**
Agent is ready, wait for instructions.

---



**Configure Example** :

```bash
(base) root@will-Ubuntu:~# openclaw onboard --install-daemon

🦞 OpenClaw 2026.3.24 (cff6dc9) — Say "stop" and I'll stop—say "ship" and we'll both learn a lesson.

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
██░▄▄▄░██░▄▄░██░▄▄▄██░▀██░██░▄▄▀██░████░▄▄▀██░███░██
██░███░██░▀▀░██░▄▄▄██░█░█░██░█████░████░▀▀░██░█░█░██
██░▀▀▀░██░█████░▀▀▀██░██▄░██░▀▀▄██░▀▀░█░██░██▄▀▄▀▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
                  🦞 OPENCLAW 🦞

┌  OpenClaw setup
│
◇  Security ─────────────────────────────────────────────────────────────────────────────────╮
│                                                                                            │
│  Security warning — please read.                                                           │
│                                                                                            │
│  OpenClaw is a hobby project and still in beta. Expect sharp edges.                        │
│  By default, OpenClaw is a personal agent: one trusted operator boundary.                  │
│  This bot can read files and run actions if tools are enabled.                             │
│  A bad prompt can trick it into doing unsafe things.                                       │
│                                                                                            │
│  OpenClaw is not a hostile multi-tenant boundary by default.                               │
│  If multiple users can message one tool-enabled agent, they share that delegated tool      │
│  authority.                                                                                │
│                                                                                            │
│  If you’re not comfortable with security hardening and access control, don’t run           │
│  OpenClaw.                                                                                 │
│  Ask someone experienced to help before enabling tools or exposing it to the internet.     │
│                                                                                            │
│  Recommended baseline:                                                                     │
│  - Pairing/allowlists + mention gating.                                                    │
│  - Multi-user/shared inbox: split trust boundaries (separate gateway/credentials, ideally  │
│    separate OS users/hosts).                                                               │
│  - Sandbox + least-privilege tools.                                                        │
│  - Shared inboxes: isolate DM sessions (`session.dmScope: per-channel-peer`) and keep      │
│    tool access minimal.                                                                    │
│  - Keep secrets out of the agent’s reachable filesystem.                                   │
│  - Use the strongest available model for any bot with tools or untrusted inboxes.          │
│                                                                                            │
│  Run regularly:                                                                            │
│  openclaw security audit --deep                                                            │
│  openclaw security audit --fix                                                             │
│                                                                                            │
│  Must read: https://docs.openclaw.ai/gateway/security                                      │
│                                                                                            │
├────────────────────────────────────────────────────────────────────────────────────────────╯
│
◇  I understand this is personal-by-default and shared/multi-user use requires lock-down. Continue?
│  Yes
│
◇  Setup mode
│  QuickStart
│
◇  QuickStart ─────────────────────────╮
│                                      │
│  Gateway port: 18789                 │
│  Gateway bind: Loopback (127.0.0.1)  │
│  Gateway auth: Token (default)       │
│  Tailscale exposure: Off             │
│  Direct to chat channels.            │
│                                      │
├──────────────────────────────────────╯
│
◇  Model/auth provider
│  Kimi Code
│
◇  Kimi ───────────────────────────────────────────────╮
│                                                      │
│  Kimi uses a dedicated coding endpoint and API key.  │
│  Get your API key at: https://www.kimi.com/code/en   │
│                                                      │
├──────────────────────────────────────────────────────╯
│
◇  Enter Kimi API key
│  YOUR_API_KEY
│
◇  Model configured ────────────────────╮
│                                       │
│  Default model set to kimi/kimi-code  │
│                                       │
├───────────────────────────────────────╯
│
◇  Default model
│  Keep current (kimi/kimi-code)
│
◇  Channel status ───────────────────╮
│                                    │
│  Telegram: needs token             │
│  Discord: needs token              │
│  IRC: needs host + nick            │
│  Slack: needs tokens               │
│  Signal: needs setup               │
│  signal-cli: missing (signal-cli)  │
│  iMessage: needs setup             │
│  imsg: missing (imsg)              │
│  LINE: needs token + secret        │
│  Accounts: 0                       │
│  WhatsApp: not configured          │
│  Google Chat: not configured       │
│  Feishu: installed                 │
│  Google Chat: installed            │
│  Nostr: installed                  │
│  Microsoft Teams: installed        │
│  Mattermost: installed             │
│  Nextcloud Talk: installed         │
│  Matrix: installed                 │
│  BlueBubbles: installed            │
│  Zalo: installed                   │
│  Zalo Personal: installed          │
│  Synology Chat: installed          │
│  Tlon: installed                   │
│  Twitch: installed                 │
│  WhatsApp: installed               │
│                                    │
├────────────────────────────────────╯
│
◇  How channels work ───────────────────────────────────────────────────────────────────────╮
│                                                                                           │
│  DM security: default is pairing; unknown DMs get a pairing code.                         │
│  Approve with: openclaw pairing approve <channel> <code>                                  │
│  Public DMs require dmPolicy="open" + allowFrom=["*"].                                    │
│  Multi-user DMs: run: openclaw config set session.dmScope "per-channel-peer" (or          │
│  "per-account-channel-peer" for multi-account channels) to isolate sessions.              │
│  Docs: channels/pairing              │
│                                                                                           │
│  Telegram: simplest way to get started — register a bot with @BotFather and get going.    │
│  WhatsApp: works with your own number; recommend a separate phone + eSIM.                 │
│  Discord: very well supported right now.                                                  │
│  IRC: classic IRC networks with DM/channel routing and pairing controls.                  │
│  Google Chat: Google Workspace Chat app with HTTP webhook.                                │
│  Slack: supported (Socket Mode).                                                          │
│  Signal: signal-cli linked device; more setup (David Reagans: "Hop on Discord.").         │
│  iMessage: this is still a work in progress.                                              │
│  LINE: LINE Messaging API webhook bot.                                                    │
│  Feishu: Flying Book./Lark enterprise messaging with doc/wiki/drive tools.                        │
│  Nostr: Decentralized protocol; encrypted DMs via NIP-04.                                 │
│  Microsoft Teams: Teams SDK; enterprise support.                                          │
│  Mattermost: self-hosted Slack-style chat; install the plugin to enable.                  │
│  Nextcloud Talk: Self-hosted chat via Nextcloud Talk webhook bots.                        │
│  Matrix: open protocol; install the plugin to enable.                                     │
│  BlueBubbles: iMessage via the BlueBubbles mac app + REST API.                            │
│  Zalo: Vietnam-focused messaging platform with Bot API.                                   │
│  Zalo Personal: Zalo personal account via QR code login.                                  │
│  Synology Chat: Connect your Synology NAS Chat to OpenClaw with full agent capabilities.  │
│  Tlon: decentralized messaging on Urbit; install the plugin to enable.                    │
│  Twitch: Twitch chat integration                                                          │
│                                                                                           │
├───────────────────────────────────────────────────────────────────────────────────────────╯
│
◇  Select channel (QuickStart)
│  Feishu/Lark (Flying Book.)
│
◇  Feishu credentials ──────────────────────────────────────────────────────────────╮
│                                                                                   │
│  1) Go to Feishu Open Platform (open.feishu.cn)                                   │
│  2) Create a self-built app                                                       │
│  3) Get App ID and App Secret from Credentials page                               │
│  4) Enable required permissions: im:message, im:chat, contact:user.base:readonly  │
│  5) Publish the app or add it to a test group                                     │
│  Tip: you can also set FEISHU_APP_ID / FEISHU_APP_SECRET env vars.                │
│  Docs: feishu                 │
│                                                                                   │
├───────────────────────────────────────────────────────────────────────────────────╯
│
◇  How do you want to provide this App Secret?
│  Enter App Secret
│
◇  Enter Feishu App Secret
│  S6FG0NVRGzQ8kievOGccKfop7qKiG62f
│
◇  Enter Feishu App ID
│  cli_a94dae300938dbc8
[info]: [ 'client ready' ]
│
◇  Feishu connection test ───────────────────────────╮
│                                                    │
│  Connected as ou_daccb8641badba06f98f3b36c3d652bc  │
│                                                    │
├────────────────────────────────────────────────────╯
│
◇  Feishu connection mode
│  WebSocket (default)
│
◇  Which Feishu domain?
│  Feishu (feishu.cn) - China
│
◇  Group chat policy
│  Open - respond in all groups (requires mention)
│
◇  Selected channels ──────────────────────────────────────────╮
│                                                              │
│  Feishu — Flying Book./Lark enterprise messaging. Docs:              │
│  feishu  │
│                                                              │
├──────────────────────────────────────────────────────────────╯
Updated ~/.openclaw/openclaw.json
Workspace OK: ~/.openclaw/workspace
Sessions OK: ~/.openclaw/agents/main/sessions
│
◇  Web search ─────────────────────────────────────────────────────────────────╮
│                                                                              │
│  Web search lets your agent look things up online.                           │
│  Choose a provider. Some providers need an API key, and some work key-free.  │
│  Docs: https://docs.openclaw.ai/tools/web                                    │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────╯
│
◇  Search provider
│  Tavily Search
│
◇  Tavily API key
│
│
◇  Web search ─────────────────────────────────────────────────────────────────╮
│                                                                              │
│  No Tavily API key stored — web_search won't work until a key is available.  │
│  Get your key at: https://tavily.com/                                        │
│  Docs: https://docs.openclaw.ai/tools/web                                    │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────╯
│
◇  Skills status ─────────────╮
│                             │
│  Eligible: 5                │
│  Missing requirements: 38   │
│  Unsupported on this OS: 7  │
│  Blocked by allowlist: 0    │
│                             │
├─────────────────────────────╯
│
◇  Configure skills now? (recommended)
│  Yes
│
◇  Install missing skill dependencies
│  🧾 summarize
│
◇  Homebrew recommended ──────────────────────────────────────────────────────────╮
│                                                                                 │
│  Many skill dependencies are shipped via Homebrew.                              │
│  Without brew, you'll need to build from source or download releases manually.  │
│                                                                                 │
├─────────────────────────────────────────────────────────────────────────────────╯
│
◇  Show Homebrew install command?
│  Yes
│
◇  Homebrew install ─────────────────────────────────────────────────────╮
│                                                                        │
│  Run:                                                                  │
│  /bin/bash -c "$(curl -fsSL                                            │
│  https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"  │
│                                                                        │
├────────────────────────────────────────────────────────────────────────╯
│
◇  Install failed: summarize — brew not installed — Homebrew is not installed. Install it from https://brew.sh or install "steipete/tap/summarize" manually using your sys…
Tip: run `openclaw doctor` to review skills + requirements.
Docs: https://docs.openclaw.ai/skills
│
◇  Set GOOGLE_PLACES_API_KEY for goplaces?
│  No
│
◇  Set NOTION_API_KEY for notion?
│  No
│
◇  Set OPENAI_API_KEY for openai-whisper-api?
│  No
│
◇  Set ELEVENLABS_API_KEY for sag?
│  No
│
◇  Hooks ──────────────────────────────────────────────────────────────────╮
│                                                                          │
│  Hooks let you automate actions when agent commands are issued.          │
│  Example: Save session context to memory when you issue /new or /reset.  │
│                                                                          │
│  Learn more: https://docs.openclaw.ai/automation/hooks                   │
│                                                                          │
├──────────────────────────────────────────────────────────────────────────╯
│
◇  Enable hooks?
│  🚀 boot-md, 📎 bootstrap-extra-files, 📝 command-logger, 💾 session-memory
│
◇  Hooks Configured ────────────────────────────────────────────────────────────────╮
│                                                                                   │
│  Enabled 4 hooks: boot-md, bootstrap-extra-files, command-logger, session-memory  │
│                                                                                   │
│  You can manage hooks later with:                                                 │
│    openclaw hooks list                                                            │
│    openclaw hooks enable <name>                                                   │
│    openclaw hooks disable <name>                                                  │
│                                                                                   │
├───────────────────────────────────────────────────────────────────────────────────╯
Config overwrite: /root/.openclaw/openclaw.json (sha256 b5d4a30b8395e33079139ddcdd797bfe90d0a699ef91afae16df911256436cdc -> f3ae464658094475fa51e0942b7e202cb18547c7c497bce7a6ab48f8827e3b5c, backup=/root/.openclaw/openclaw.json.bak)
│
◇  Gateway service runtime ────────────────────────────────────────────╮
│                                                                      │
│  QuickStart uses Node for the Gateway service (stable + supported).  │
│                                                                      │
├──────────────────────────────────────────────────────────────────────╯
│
◑  Installing Gateway service…
Installed systemd service: /root/.config/systemd/user/openclaw-gateway.service
◇  Gateway service installed.
│
◇
Feishu: ok
Agents: main (default)
Heartbeat interval: 30m (main)
Session store (main): /root/.openclaw/agents/main/sessions/sessions.json (0 entries)
│
◇  Optional apps ────────────────────────╮
│                                        │
│  Add nodes for extra features:         │
│  - macOS app (system + notifications)  │
│  - iOS app (camera/canvas)             │
│  - Android app (camera/canvas)         │
│                                        │
├────────────────────────────────────────╯
│
◇  Control UI ─────────────────────────────────────────────────────────────────────╮
│                                                                                  │
│  Web UI: http://127.0.0.1:18789/                                                 │
│  Web UI (with token):                                                            │
│  http://127.0.0.1:18789/#token=0bf72bc43b13e2a9476f534bb1b8439a05d15086e7e8ed9f  │
│  Gateway WS: ws://127.0.0.1:18789                                                │
│  Gateway: reachable                                                              │
│  Docs: https://docs.openclaw.ai/web/control-ui                                   │
│                                                                                  │
├──────────────────────────────────────────────────────────────────────────────────╯
│
◇  Start TUI (best option!) ─────────────────────────────────╮
│                                                            │
│  This is the defining action that makes your agent you.    │
│  Please take your time.                                    │
│  The more you tell it, the better the experience will be.  │
│  We will send: "Wake up, my friend!"                       │
│                                                            │
├────────────────────────────────────────────────────────────╯
│
◇  Token ────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                            │
│  Gateway token: shared auth for the Gateway + Control UI.                                  │
│  Stored in: ~/.openclaw/openclaw.json (gateway.auth.token) or OPENCLAW_GATEWAY_TOKEN.      │
│  View token: openclaw config get gateway.auth.token                                        │
│  Generate token: openclaw doctor --generate-gateway-token                                  │
│  Web UI keeps dashboard URL tokens in memory for the current tab and strips them from the  │
│  URL after load.                                                                           │
│  Open the dashboard anytime: openclaw dashboard --no-open                                  │
│  If prompted: paste the token into Control UI settings (or use the tokenized dashboard     │
│  URL).                                                                                     │
│                                                                                            │
├────────────────────────────────────────────────────────────────────────────────────────────╯
│
◇  How do you want to hatch your bot?
│  Hatch in TUI (recommended)
 openclaw tui - ws://127.0.0.1:18789 - agent main - session main

 session agent:main:main


 Wake up, my friend!


 Hey! Good to see you. ☕

 Let me get my bearings and check what we've got going on.Looks like this is a fresh start — no memory files
 yet, no MEMORY.md. Just the base template files.

 So... here I am, awake! 🤖✨

 Since we're starting from scratch, maybe we should figure out who I am? BOOTSTRAP.md says I should ask:

 1. What should I call myself? Got a name in mind for me?
 2. What kind of "creature" am I? AI assistant, digital companion, something weirder?
 3. What's my vibe? Snarky? Warm? Chill? Professional?
 4. Emoji signature — gotta have one of those.

 Or if you've already got preferences locked in, just tell me and I'll update my files.

 What's the plan?


 1.Will 2.Artificial Intelligence Assistant 3.Professional 4.One at random.


 Alright, getting myself set up. Let me write this down:Good start. Now let me set up my identity:Now let me
 update my soul with professional vibes:Perfect. Let me finish up by removing the bootstrap file and
 creating a proper MEMORY.md:Done! Here's what I've set up:

 My identity:
 - ⚡ Professional AI assistant
 - Working with Will (GMT+8)
 - No fluff, just results

 Files created:
 - IDENTITY.md — who I am
 - USER.md — who you are
 - MEMORY.md — long-term memory
 - memory/2026-03-28.md — today's log
 - Deleted BOOTSTRAP.md — we don't need training wheels anymore

 I'm ready when you are, Will. What's on your mind?
 connected | idle
 agent main | session main (openclaw-tui) | kimi/kimi-code | think low | tokens 11k/262k (4%)

```

---



## Openclaw Doctor

1. **`openclaw doctor` - Diagnostic examinations**

**Role**: Full scanning system status,**Just report problems, no repairs.**

2. **`openclaw doctor --fix` — Diagnosis + Auto-repair**

**Role**: Perform the same checks,**And automatically fix the problem.**

```
(base) root@will-Ubuntu:~# openclaw doctor

🦞 OpenClaw 2026.3.24 (cff6dc9) — I've read more man pages than any human should—so you don't have to.

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
██░▄▄▄░██░▄▄░██░▄▄▄██░▀██░██░▄▄▀██░████░▄▄▀██░███░██
██░███░██░▀▀░██░▄▄▄██░█░█░██░█████░████░▀▀░██░█░█░██
██░▀▀▀░██░█████░▀▀▀██░██▄░██░▀▀▄██░▀▀░█░██░██▄▀▄▀▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
                  🦞 OPENCLAW 🦞

┌  OpenClaw doctor
│
◇  Startup optimization ─────────────────────────────────────────────────────────────────────╮
│                                                                                            │
│  - NODE_COMPILE_CACHE is not set; repeated CLI runs can be slower on small hosts (Pi/VM).  │
│  - OPENCLAW_NO_RESPAWN is not set to 1; set it to avoid extra startup overhead from        │
│    self-respawn.                                                                           │
│  - Suggested env for low-power hosts:                                                      │
│    export NODE_COMPILE_CACHE=/var/tmp/openclaw-compile-cache                               │
│    mkdir -p /var/tmp/openclaw-compile-cache                                                │
│    export OPENCLAW_NO_RESPAWN=1                                                            │
│                                                                                            │
├────────────────────────────────────────────────────────────────────────────────────────────╯
23:11:54+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:11:54+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:11:54+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:11:54+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:11:54+08:00 [plugins] feishu_bitable: Registered bitable tools
│
◇  State integrity ───────────────────────────────────────────────────────────────╮
│                                                                                 │
│  - OAuth dir not present (~/.openclaw/credentials). Skipping create because no  │
│    WhatsApp/pairing channel config is active.                                   │
│                                                                                 │
├─────────────────────────────────────────────────────────────────────────────────╯
│
◇  Security ─────────────────────────────────╮
│                                            │
│  - No channel security warnings detected.  │
│  - Run: openclaw security audit --deep     │
│                                            │
├────────────────────────────────────────────╯
│
◇  Skills status ────────────╮
│                            │
│  Eligible: 9               │
│  Missing requirements: 45  │
│  Blocked by allowlist: 0   │
│                            │
├────────────────────────────╯
│
◇  Plugins ──────╮
│                │
│  Loaded: 38    │
│  Disabled: 42  │
│  Errors: 0     │
│                │
├────────────────╯
│
◇  Shell completion ──────────────────────────────────────────────────────────────╮
│                                                                                 │
│  Shell completion is configured in your bash profile but the cache is missing.  │
│  Regenerating cache...                                                          │
│                                                                                 │
├─────────────────────────────────────────────────────────────────────────────────╯
│
◇  Shell completion ──────────────────────────────────────────────────────────╮
│                                                                             │
│  Completion cache regenerated at /root/.openclaw/completions/openclaw.bash  │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────╯
│
◇
Feishu: ok
Agents: main (default)
Heartbeat interval: 30m (main)
Session store (main): /root/.openclaw/agents/main/sessions/sessions.json (1 entries)
- agent:main:main (5m ago)
│
◇  Memory search ───────────────────────────────────────────────────────────────────────────╮
│                                                                                           │
│  Memory search is enabled, but no embedding provider is ready.                            │
│  Semantic recall needs at least one embedding provider.                                   │
│  Gateway memory probe for default agent is not ready: No API key found for provider       │
│  "openai". Auth store: /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:    │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "google". Auth store:                                      │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "voyage". Auth store:                                      │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "mistral". Auth store:                                     │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  Fix (pick one):                                                                          │
│  - Set OPENAI_API_KEY, GEMINI_API_KEY, VOYAGE_API_KEY, or MISTRAL_API_KEY in your         │
│    environment                                                                            │
│  - Configure credentials: openclaw configure --section model                              │
│  - For local embeddings: configure agents.defaults.memorySearch.provider and local model  │
│    path                                                                                   │
│  - To disable: openclaw config set agents.defaults.memorySearch.enabled false             │
│                                                                                           │
│  Verify: openclaw memory status --deep                                                    │
│                                                                                           │
├───────────────────────────────────────────────────────────────────────────────────────────╯
Run "openclaw doctor --fix" to apply changes.
│
└  Doctor complete.

(base) root@will-Ubuntu:~# openclaw doctor --fix

🦞 OpenClaw 2026.3.24 (cff6dc9) — Making 'I'll automate that later' happen now.

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
██░▄▄▄░██░▄▄░██░▄▄▄██░▀██░██░▄▄▀██░████░▄▄▀██░███░██
██░███░██░▀▀░██░▄▄▄██░█░█░██░█████░████░▀▀░██░█░█░██
██░▀▀▀░██░█████░▀▀▀██░██▄░██░▀▀▄██░▀▀░█░██░██▄▀▄▀▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
                  🦞 OPENCLAW 🦞

┌  OpenClaw doctor
│
◇  Startup optimization ─────────────────────────────────────────────────────────────────────╮
│                                                                                            │
│  - NODE_COMPILE_CACHE is not set; repeated CLI runs can be slower on small hosts (Pi/VM).  │
│  - OPENCLAW_NO_RESPAWN is not set to 1; set it to avoid extra startup overhead from        │
│    self-respawn.                                                                           │
│  - Suggested env for low-power hosts:                                                      │
│    export NODE_COMPILE_CACHE=/var/tmp/openclaw-compile-cache                               │
│    mkdir -p /var/tmp/openclaw-compile-cache                                                │
│    export OPENCLAW_NO_RESPAWN=1                                                            │
│                                                                                            │
├────────────────────────────────────────────────────────────────────────────────────────────╯
23:12:27+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:12:27+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:12:28+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:12:28+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:12:28+08:00 [plugins] feishu_bitable: Registered bitable tools
│
◇  State integrity ───────────────────────────────────────────────────────────────╮
│                                                                                 │
│  - OAuth dir not present (~/.openclaw/credentials). Skipping create because no  │
│    WhatsApp/pairing channel config is active.                                   │
│                                                                                 │
├─────────────────────────────────────────────────────────────────────────────────╯
│
◇  Security ─────────────────────────────────╮
│                                            │
│  - No channel security warnings detected.  │
│  - Run: openclaw security audit --deep     │
│                                            │
├────────────────────────────────────────────╯
│
◇  Skills status ────────────╮
│                            │
│  Eligible: 9               │
│  Missing requirements: 45  │
│  Blocked by allowlist: 0   │
│                            │
├────────────────────────────╯
│
◇  Plugins ──────╮
│                │
│  Loaded: 38    │
│  Disabled: 42  │
│  Errors: 0     │
│                │
├────────────────╯
│
◇
Feishu: ok
Agents: main (default)
Heartbeat interval: 30m (main)
Session store (main): /root/.openclaw/agents/main/sessions/sessions.json (1 entries)
- agent:main:main (5m ago)
│
◇  Memory search ───────────────────────────────────────────────────────────────────────────╮
│                                                                                           │
│  Memory search is enabled, but no embedding provider is ready.                            │
│  Semantic recall needs at least one embedding provider.                                   │
│  Gateway memory probe for default agent is not ready: No API key found for provider       │
│  "openai". Auth store: /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:    │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "google". Auth store:                                      │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "voyage". Auth store:                                      │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  No API key found for provider "mistral". Auth store:                                     │
│  /root/.openclaw/agents/main/agent/auth-profiles.json (agentDir:                          │
│  /root/.openclaw/agents/main/agent). Configure auth for this agent (openclaw agents add   │
│  <id>) or copy auth-profiles.json from the main agentDir.                                 │
│                                                                                           │
│  Fix (pick one):                                                                          │
│  - Set OPENAI_API_KEY, GEMINI_API_KEY, VOYAGE_API_KEY, or MISTRAL_API_KEY in your         │
│    environment                                                                            │
│  - Configure credentials: openclaw configure --section model                              │
│  - For local embeddings: configure agents.defaults.memorySearch.provider and local model  │
│    path                                                                                   │
│  - To disable: openclaw config set agents.defaults.memorySearch.enabled false             │
│                                                                                           │
│  Verify: openclaw memory status --deep                                                    │
│                                                                                           │
├───────────────────────────────────────────────────────────────────────────────────────────╯
│
└  Doctor complete.

(base) root@will-Ubuntu:~#

```



## Start-up and visits

**Start service**

```bash
openclaw gateway start
```

### Access: openclaw tui



```
(base) root@will-Ubuntu:~# openclaw tui

🦞 OpenClaw 2026.3.24 (cff6dc9) — If it works, it's automation; if it breaks, it's a "learning opportunity."

 openclaw tui - ws://127.0.0.1:18789 - agent main - session main
 connecting | idle
 agent main | session main | unknown | tokens ?
─────────────────────────────────────────────────────────────────────────────────────────────────────────────
23:16:10+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:16:10+08:00 [plugins] feishu_chat: Registered feishu_chat tool────────────────────────────────────────────
23:16:10+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:16:10+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:16:10+08:00 [plugins] feishu_bitable: Registered bitable tools
23:16:12+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:16:12+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:16:12+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:16:12+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:16:12+08:00 [plugins] feishu_bitable: Registered bitable tools
23:16:12+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:16:12+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:16:12+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:16:12+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:16:12+08:00 [plugins] feishu_bitable: Registered bitable tools
23:16:12+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:16:12+08:00 [plugins] feishu_chat: Registered feishu_chat tool

 session agent:main:main


 Wake up, my friend!


 Hey! Good to see you. ☕

 Let me get my bearings and check what we've got going on.

 Looks like this is a fresh start — no memory files yet, no MEMORY.md. Just the base template files.

 So... here I am, awake! 🤖✨

 Since we're starting from scratch, maybe we should figure out who I am? BOOTSTRAP.md says I should ask:

 1. What should I call myself? Got a name in mind for me?
 2. What kind of "creature" am I? AI assistant, digital companion, something weirder?
 3. What's my vibe? Snarky? Warm? Chill? Professional?
 4. Emoji signature — gotta have one of those.

 Or if you've already got preferences locked in, just tell me and I'll update my files.

 What's the plan?


 1.Will 2.Artificial Intelligence Assistant 3.Professional 4.One at random.


 Alright, getting myself set up. Let me write this down:

 Good start. Now let me set up my identity:

 Now let me update my soul with professional vibes:

 Perfect. Let me finish up by removing the bootstrap file and creating a proper MEMORY.md:

 Done! Here's what I've set up:

 My identity:
 - ⚡ Professional AI assistant
 - Working with Will (GMT+8)
 - No fluff, just results

 Files created:
 - IDENTITY.md — who I am
 - USER.md — who you are
 - MEMORY.md — long-term memory
 - memory/2026-03-28.md — today's log
 - Deleted BOOTSTRAP.md — we don't need training wheels anymore

 I'm ready when you are, Will. What's on your mind?


 Hello.


 Hello.Will!⚡

 Nice to meet you. I'm ready. Can I help you?

```



### Access: openclaw dashboard



```
(base) root@will-Ubuntu:~# openclaw dashboard

🦞 OpenClaw 2026.3.24 (cff6dc9)
   I'm the assistant your terminal demanded, not the one your sleep schedule requested.

23:17:38+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:17:38+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:17:38+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:17:38+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:17:38+08:00 [plugins] feishu_bitable: Registered bitable tools
23:17:39+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:17:39+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:17:39+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:17:39+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:17:39+08:00 [plugins] feishu_bitable: Registered bitable tools
23:17:39+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:17:39+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:17:39+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:17:39+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:17:39+08:00 [plugins] feishu_bitable: Registered bitable tools
23:17:39+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:17:39+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:17:39+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:17:39+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:17:39+08:00 [plugins] feishu_bitable: Registered bitable tools
Dashboard URL: http://127.0.0.1:18789/#token=0bf72bc43b13e2a9476f534bb1b8439a05d15086e7e8ed9f
Copy to clipboard unavailable.
Opened in your browser. Keep that tab to control OpenClaw.

```

Visits: http://127.0.0.1:18789/#token=0bf72bc43b13e2a9476f534bb1b8439a05d15086e7e8ed9f

![image-20260328232426965](../../../assets/openclaw03.png)



Support for LAN access:

Modify`/root/.openclaw/openclaw.json`

Modify the following fields to`gateway`

```json
    "mode": "local",
    "bind": "lan",
```



Add the following fields to`gateway`

```json
    "controlUi": {
      "dangerouslyAllowHostHeaderOriginFallback": true,
      "allowInsecureAuth": true,
      "dangerouslyDisableDeviceAuth": true
    }


```

modified

```json
  "gateway": {
    "port": 18789,
    "mode": "local",
    "bind": "lan",
    "controlUi": {
      "dangerouslyAllowHostHeaderOriginFallback": true,
      "allowInsecureAuth": true,
      "dangerouslyDisableDeviceAuth": true
    },
    "auth": {
      "mode": "token",
      "token": "YOUR_AUTH_TOKEN"
    },
    "tailscale": {
      "mode": "off",
      "resetOnExit": false
    },
    "nodes": {
      "denyCommands": [
        "camera.snap",
        "camera.clip",
        "screen.record",
        "contacts.add",
        "calendar.add",
        "reminders.add",
        "sms.send"
      ]
    }
  },
```



### Access: Feishu

Login Flying Book: Open W-claw Application

![image-20260328232948556](../../../assets/openclaw01.png)



Send any message:

![image-20260328233215287](../../../assets/openclaw02.png)

Execute on server-end

`openclaw pairing approve feishu KV35CJY6`

```
(base) root@will-Ubuntu:~# openclaw pairing approve feishu KV35CJY6
23:31:01+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:31:01+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:31:01+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:31:01+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:31:01+08:00 [plugins] feishu_bitable: Registered bitable tools

🦞 OpenClaw 2026.3.24 (cff6dc9) — Runs on a Raspberry Pi. Dreams of a rack in Iceland.

23:31:03+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:31:03+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:31:03+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:31:03+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:31:03+08:00 [plugins] feishu_bitable: Registered bitable tools
23:31:03+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:31:03+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:31:03+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:31:03+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:31:03+08:00 [plugins] feishu_bitable: Registered bitable tools
23:31:03+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:31:03+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:31:03+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:31:03+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:31:03+08:00 [plugins] feishu_bitable: Registered bitable tools
23:31:04+08:00 [plugins] feishu_doc: Registered feishu_doc, feishu_app_scopes
23:31:04+08:00 [plugins] feishu_chat: Registered feishu_chat tool
23:31:04+08:00 [plugins] feishu_wiki: Registered feishu_wiki tool
23:31:04+08:00 [plugins] feishu_drive: Registered feishu_drive tool
23:31:04+08:00 [plugins] feishu_bitable: Registered bitable tools
Approved feishu sender ou_f0bbcebd22555d2c0e7986a32f76c29f.
(base) root@will-Ubuntu:~#

```



I'll be able to talk to openclaw in Flying Book.

![image-20260328233711461](../../../assets/openclaw04.png)

### Other

```
openclaw agent --message "use my new skill"
```



# The server system inspection of Agent is an example of raising one of its own lobsters.

## Objective

We'll send the inspection report every day at regular intervals (7, 14, 18 o'clock).

Send system health reports per hour



## Model Configuration

OpenClaw can use many LLM providers. Select a provider, complete authentication, and set the default model to `provider/model`.

Common commands

```
openclaw models status
openclaw models list
openclaw models set <model-or-alias>
openclaw models scan
```



### List Current Model

List Current Configure Models `openclaw models list`

```
(base) root@will-Ubuntu:~# openclaw models list

🦞 OpenClaw 2026.3.24 (cff6dc9)
   I'm the assistant your terminal demanded, not the one your sleep schedule requested.

Model                                      Input      Ctx      Local Auth  Tags
kimi/kimi-code                             text+image 256k     no    yes   default,configured,alias:Kimi

```



### Add a Model

Use of a provider for identification (usually through `openclaw onboard`)

`openrouter/stepfun/step-3.5-flash:free (StepFun: Step 3.5 Flash (free) · ctx 250k · reasoning)`

```
openclaw onboard
```

Example:

```
(base) root@will-Ubuntu:~# openclaw onboard

🦞 OpenClaw 2026.3.24 (cff6dc9) — Hot reload for config, cold sweat for deploys.

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
██░▄▄▄░██░▄▄░██░▄▄▄██░▀██░██░▄▄▀██░████░▄▄▀██░███░██
██░███░██░▀▀░██░▄▄▄██░█░█░██░█████░████░▀▀░██░█░█░██
██░▀▀▀░██░█████░▀▀▀██░██▄░██░▀▀▄██░▀▀░█░██░██▄▀▄▀▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
                  🦞 OPENCLAW 🦞

┌  OpenClaw setup
│
◇  Security ─────────────────────────────────────────────────────────────────────────────────╮
│                                                                                            │
│  Security warning — please read.                                                           │
│                                                                                            │
│  OpenClaw is a hobby project and still in beta. Expect sharp edges.                        │
│  By default, OpenClaw is a personal agent: one trusted operator boundary.                  │
│  This bot can read files and run actions if tools are enabled.                             │
│  A bad prompt can trick it into doing unsafe things.                                       │
│                                                                                            │
│  OpenClaw is not a hostile multi-tenant boundary by default.                               │
│  If multiple users can message one tool-enabled agent, they share that delegated tool      │
│  authority.                                                                                │
│                                                                                            │
│  If you’re not comfortable with security hardening and access control, don’t run           │
│  OpenClaw.                                                                                 │
│  Ask someone experienced to help before enabling tools or exposing it to the internet.     │
│                                                                                            │
│  Recommended baseline:                                                                     │
│  - Pairing/allowlists + mention gating.                                                    │
│  - Multi-user/shared inbox: split trust boundaries (separate gateway/credentials, ideally  │
│    separate OS users/hosts).                                                               │
│  - Sandbox + least-privilege tools.                                                        │
│  - Shared inboxes: isolate DM sessions (`session.dmScope: per-channel-peer`) and keep      │
│    tool access minimal.                                                                    │
│  - Keep secrets out of the agent’s reachable filesystem.                                   │
│  - Use the strongest available model for any bot with tools or untrusted inboxes.          │
│                                                                                            │
│  Run regularly:                                                                            │
│  openclaw security audit --deep                                                            │
│  openclaw security audit --fix                                                             │
│                                                                                            │
│  Must read: https://docs.openclaw.ai/gateway/security                                      │
│                                                                                            │
├────────────────────────────────────────────────────────────────────────────────────────────╯
│
◆  I understand this is personal-by-default and shared/multi-user use requires lock-down. Continue?
│  ○ Yes / ● No
└
◇  I understand this is personal-by-default and shared/multi-user use requires lock-down. Continue?
│  Yes
│
◇  Setup mode
│  QuickStart
│
◇  Existing config detected ─────────╮
│                                    │
│  workspace: ~/.openclaw/workspace  │
│  model: kimi/kimi-code             │
│  gateway.mode: local               │
│  gateway.port: 18789               │
│  gateway.bind: lan                 │
│                                    │
├────────────────────────────────────╯
│
◇  Config handling
│  Update values
│
◇  QuickStart ─────────────────────────────╮
│                                          │
│  Keeping your current gateway settings:  │
│  Gateway port: 18789                     │
│  Gateway bind: LAN                       │
│  Gateway auth: Token (default)           │
│  Tailscale exposure: Off                 │
│  Direct to chat channels.                │
│                                          │
├──────────────────────────────────────────╯
│
◇  Model/auth provider
│  OpenRouter
│
◇  Enter OpenRouter API key
│  YOUR_API_KEY
│
◇  Model configured ─────────────────────╮
│                                        │
│  Default model set to openrouter/auto  │
│                                        │
├────────────────────────────────────────╯
│
◇  Default model
│  openrouter/stepfun/step-3.5-flash:free

[info]: [ 'client ready' ]
│
◇  Channel status ───────────────────────────────────────────╮
│                                                            │
│  Feishu: connected as ou_daccb8641badba06f98f3b36c3d652bc  │
│  Telegram: not configured                                  │
│  WhatsApp: not configured                                  │
│  Discord: not configured                                   │
│  IRC: not configured                                       │
│  Google Chat: not configured                               │
│  Slack: not configured                                     │
│  Signal: not configured                                    │
│  iMessage: not configured                                  │
│  LINE: not configured                                      │
│  Google Chat: installed                                    │
│  Nostr: installed                                          │
│  Microsoft Teams: installed                                │
│  Mattermost: installed                                     │
│  Nextcloud Talk: installed                                 │
│  Matrix: installed                                         │
│  BlueBubbles: installed                                    │
│  LINE: installed                                           │
│  Zalo: installed                                           │
│  Zalo Personal: installed                                  │
│  Synology Chat: installed                                  │
│  Tlon: installed                                           │
│  Discord: installed                                        │
│  iMessage: installed                                       │
│  IRC: installed                                            │
│  Signal: installed                                         │
│  Slack: installed                                          │
│  Telegram: installed                                       │
│  Twitch: installed                                         │
│  WhatsApp: installed                                       │
│                                                            │
├────────────────────────────────────────────────────────────╯
│
◇  How channels work ───────────────────────────────────────────────────────────────────────╮
│                                                                                           │
│  DM security: default is pairing; unknown DMs get a pairing code.                         │
│  Approve with: openclaw pairing approve <channel> <code>                                  │
│  Public DMs require dmPolicy="open" + allowFrom=["*"].                                    │
│  Multi-user DMs: run: openclaw config set session.dmScope "per-channel-peer" (or          │
│  "per-account-channel-peer" for multi-account channels) to isolate sessions.              │
│  Docs: channels/pairing              │
│                                                                                           │
│  Telegram: simplest way to get started — register a bot with @BotFather and get going.    │
│  WhatsApp: works with your own number; recommend a separate phone + eSIM.                 │
│  Discord: very well supported right now.                                                  │
│  IRC: classic IRC networks with DM/channel routing and pairing controls.                  │
│  Google Chat: Google Workspace Chat app with HTTP webhook.                                │
│  Slack: supported (Socket Mode).                                                          │
│  Signal: signal-cli linked device; more setup (David Reagans: "Hop on Discord.").         │
│  iMessage: this is still a work in progress.                                              │
│  LINE: LINE Messaging API webhook bot.                                                    │
│  Feishu: Flying Book./Lark enterprise messaging.                                                  │
│  Nostr: Decentralized protocol; encrypted DMs via NIP-04.                                 │
│  Microsoft Teams: Teams SDK; enterprise support.                                          │
│  Mattermost: self-hosted Slack-style chat; install the plugin to enable.                  │
│  Nextcloud Talk: Self-hosted chat via Nextcloud Talk webhook bots.                        │
│  Matrix: open protocol; install the plugin to enable.                                     │
│  BlueBubbles: iMessage via the BlueBubbles mac app + REST API.                            │
│  Zalo: Vietnam-focused messaging platform with Bot API.                                   │
│  Zalo Personal: Zalo personal account via QR code login.                                  │
│  Synology Chat: Connect your Synology NAS Chat to OpenClaw with full agent capabilities.  │
│  Tlon: decentralized messaging on Urbit; install the plugin to enable.                    │
│  Twitch: Twitch chat integration                                                          │
│                                                                                           │
├───────────────────────────────────────────────────────────────────────────────────────────╯
│
◇  Select channel (QuickStart)
│  Skip for now
Config overwrite: /root/.openclaw/openclaw.json (sha256 c79d4629dce4bad98943f2a6f71c0a7ef52c677337fad478b26a281f0bb1ed7b -> 54af34b89a8bca0ea8723de8954dbe07252c2f4f3bccbcba1002ca49abfd3a4f, backup=/root/.openclaw/openclaw.json.bak)
Updated ~/.openclaw/openclaw.json
Workspace OK: ~/.openclaw/workspace
Sessions OK: ~/.openclaw/agents/main/sessions
│
◇  Web search ─────────────────────────────────────────────────────────────────╮
│                                                                              │
│  Web search lets your agent look things up online.                           │
│  Choose a provider. Some providers need an API key, and some work key-free.  │
│  Docs: https://docs.openclaw.ai/tools/web                                    │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────╯
│
◇  Search provider
│  Skip for now
│
◇  Skills status ─────────────╮
│                             │
│  Eligible: 9                │
│  Missing requirements: 38   │
│  Unsupported on this OS: 7  │
│  Blocked by allowlist: 0    │
│                             │
├─────────────────────────────╯
│
◇  Configure skills now? (recommended)
│  No
│
◇  Hooks ──────────────────────────────────────────────────────────────────╮
│                                                                          │
│  Hooks let you automate actions when agent commands are issued.          │
│  Example: Save session context to memory when you issue /new or /reset.  │
│                                                                          │
│  Learn more: https://docs.openclaw.ai/automation/hooks                   │
│                                                                          │
├──────────────────────────────────────────────────────────────────────────╯
│
◇  Enable hooks?
│  Skip for now
Config overwrite: /root/.openclaw/openclaw.json (sha256 54af34b89a8bca0ea8723de8954dbe07252c2f4f3bccbcba1002ca49abfd3a4f -> 9afe5cf9565569f4452c493394264958ab751a2b883674c160562f506d3746ee, backup=/root/.openclaw/openclaw.json.bak)
│
◇  Gateway service runtime ────────────────────────────────────────────╮
│                                                                      │
│  QuickStart uses Node for the Gateway service (stable + supported).  │
│                                                                      │
├──────────────────────────────────────────────────────────────────────╯
│
◇  Gateway service already installed
│  Restart
│
◑  Restarting Gateway service…Restarted systemd service: openclaw-gateway.service
◇  Gateway service restarted.
│
◇
Feishu: ok
Agents: main (default)
Heartbeat interval: 30m (main)
Session store (main): /root/.openclaw/agents/main/sessions/sessions.json (2 entries)
- agent:main:feishu:direct:ou_f0bbcebd22555d2c0e7986a32f76c29f (7m ago)
- agent:main:main (9m ago)
│
◇  Optional apps ────────────────────────╮
│                                        │
│  Add nodes for extra features:         │
│  - macOS app (system + notifications)  │
│  - iOS app (camera/canvas)             │
│  - Android app (camera/canvas)         │
│                                        │
├────────────────────────────────────────╯
│
◇  Control UI ─────────────────────────────────────────────────────────────────────────╮
│                                                                                      │
│  Web UI: http://192.168.0.199:18789/                                                 │
│  Web UI (with token):                                                                │
│  http://192.168.0.199:18789/#token=0bf72bc43b13e2a9476f534bb1b8439a05d15086e7e8ed9f  │
│  Gateway WS: ws://192.168.0.199:18789                                                │
│  Gateway: not detected (SECURITY ERROR: Gateway URL "ws://192.168.0.199:18789" uses  │
│  plaintext ws:// to a non-loopback address.)                                         │
│  Docs: https://docs.openclaw.ai/web/control-ui                                       │
│                                                                                      │
├──────────────────────────────────────────────────────────────────────────────────────╯
│
◇  Workspace backup ────────────────────────────────────────╮
│                                                           │
│  Back up your agent workspace.                            │
│  Docs: https://docs.openclaw.ai/concepts/agent-workspace  │
│                                                           │
├───────────────────────────────────────────────────────────╯
│
◇  Security ──────────────────────────────────────────────────────╮
│                                                                 │
│  Running agents on your computer is risky — harden your setup:  │
│  https://docs.openclaw.ai/security                              │
│                                                                 │
├─────────────────────────────────────────────────────────────────╯
│
◇  Dashboard ready ────────────────────────────────────────────────────────────────────╮
│                                                                                      │
│  Dashboard link (with token):                                                        │
│  http://192.168.0.199:18789/#token=0bf72bc43b13e2a9476f534bb1b8439a05d15086e7e8ed9f  │
│  Opened in your browser. Keep that tab to control OpenClaw.                          │
│                                                                                      │
├──────────────────────────────────────────────────────────────────────────────────────╯
│
◇  Web search ───────────────────────────────────────────────────╮
│                                                                │
│  Provider Tavily Search is selected but no API key was found.  │
│  web_search will not work until a key is added.                │
│    openclaw configure --section web                            │
│                                                                │
│  Get your key at: https://tavily.com/                          │
│  Docs: https://docs.openclaw.ai/tools/web                      │
│                                                                │
├────────────────────────────────────────────────────────────────╯
│
◇  What now ─────────────────────────────────────────────────────────────╮
│                                                                        │
│  What now: https://openclaw.ai/showcase ("What People Are Building").  │
│                                                                        │
├────────────────────────────────────────────────────────────────────────╯
│
└  Onboarding complete. Dashboard opened; keep that tab to control OpenClaw.

```



### Set model alias

```
openclaw models aliases add <Alias> <Original name>
```



```
(base) root@will-Ubuntu:~# openclaw models aliases add openrouter_step3.5 openrouter/stepfun/step-3.5-flash:free

🦞 OpenClaw 2026.3.24 (cff6dc9) — Pairing codes exist because even bots believe in consent—and good security hygiene.

Config overwrite: /root/.openclaw/openclaw.json (sha256 9cb66082ff57015b2dd882081e5c5fd7a214999b11fd645ec2a166919b3c8059 -> 1b325c05d9cff17ee5f5d1432923f3a4074deba4f5b58c6cd7ef174d6c72c9b7, backup=/root/.openclaw/openclaw.json.bak)
Updated ~/.openclaw/openclaw.json
Alias openrouter_step3.5 -> openrouter/stepfun/step-3.5-flash:free
(base) root@will-Ubuntu:~# openclaw models list

🦞 OpenClaw 2026.3.24 (cff6dc9) — The only open-source project where the mascot could eat the competition.

Model                                      Input      Ctx      Local Auth  Tags
openrouter/stepfun/step-3.5-flash:free     text       250k     no    yes   default,configured,alias:openrouter_step3.5
kimi/kimi-code                             text+image 256k     no    yes   configured,alias:Kimi
openrouter/auto                            text+image 195k     no    yes   configured,alias:OpenRouter

```





### Set Default Model

 `openclaw models set openrouter/stepfun/step-3.5-flash:free`

```
(base) root@will-Ubuntu:~# openclaw models list

🦞 OpenClaw 2026.3.24 (cff6dc9) — Your personal assistant, minus the passive-aggressive calendar reminders.


Model                                      Input      Ctx      Local Auth  Tags
openrouter/stepfun/step-3.5-flash:free     text       250k     no    yes   default,configured
kimi/kimi-code                             text+image 256k     no    yes   configured,alias:Kimi
openrouter/auto                            text+image 195k     no    yes   configured,alias:OpenRouter
(base) root@will-Ubuntu:~# openclaw models set openrouter/stepfun/step-3.5-flash:free

🦞 OpenClaw 2026.3.24 (cff6dc9) — I'm like tmux: confusing at first, then suddenly you can't live without me.

Config overwrite: /root/.openclaw/openclaw.json (sha256 9afe5cf9565569f4452c493394264958ab751a2b883674c160562f506d3746ee -> 8ad0700851244518d2d3f134536fbd0a0690e136dd326e6659300132680e2f57, backup=/root/.openclaw/openclaw.json.bak)
Updated ~/.openclaw/openclaw.json
Default model: openrouter/stepfun/step-3.5-flash:free

```



### Model Back Policy

Modify`~/.openclaw/openclaw.json`, add`fallbacks`Fields

Original:

```
  "agents": {
    "defaults": {
      "model": {
        "primary": "openrouter/stepfun/step-3.5-flash:free"
      },
      "models": {
        "kimi/kimi-code": {
          "alias": "Kimi"
        },
        "openrouter/auto": {
          "alias": "OpenRouter"
        },
        "openrouter/stepfun/step-3.5-flash:free": {}
      },
      "workspace": "/root/.openclaw/workspace"
    }
  },
```

With modifications:

```
  "agents": {
    "defaults": {
      "model": {
        "primary": "openrouter/stepfun/step-3.5-flash:free",
        "fallbacks": [
          "Kimi"
        ]
      },
      "models": {
        "kimi/kimi-code": {
          "alias": "Kimi"
        },
        "openrouter/auto": {
          "alias": "OpenRouter"
        },
        "openrouter/stepfun/step-3.5-flash:free": {}
      },
      "workspace": "/root/.openclaw/workspace"
    }
  },
```



## Plugin System

Plugin provides OpenClaw with new features: gateways, model providers, tools, skills, language, image generation, etc. Some plugins are:**Core**The other ones are:**External**Published (by community on npm).

OpenClaw approves two plugin formats:

- Native **OpenClaw Plugin**(`openclaw.plugin.json` + run-time module), or
- Compatible **bundle**(`.codex-plugin/plugin.json` or `.claude-plugin/plugin.json`)

Both will be shown in `openclaw plugins` Down, but only primary OpenClaw plugins perform running time code in the process. In most cases, when you want a core OpenClaw not yet built in, you use the plugin.

| Format     | The rationale.                                      | Example:                                                  |
| :--------- | :-------------------------------------------- | :---------------------------------------------------- |
| **Native** | `openclaw.plugin.json`+ run modules;in process | Official plugin, community npm package                                 |
| **bundle** | Codex/Claude/Cursor;magnify to OpenClaw feature  | `.codex-plugin/`, ,`.claude-plugin/``.cursor-plugin/` |

**Available plugins (official)**

| Plugin/component name                             | Package name/identifier                               | Status/description                                              |
| ----------------------------------------- | ----------------------------------------- | ------------------------------------------------------ |
| **Microsoft Teams**                       | `@openclaw/msteams`                       | As of 2026.1.15, only in plugin form                        |
| **Memory (Core)**                         | `plugins.slots.memory`                    | Binded memory search plugin (default enabled)                         |
| **Memory (LanceDB)**                      | `plugins.slots.memory = "memory-lancedb"` | Long-term Memory Plugin (to be enabled)                             |
| **Voice Call**                            | `@openclaw/voice-call`                    |                                                        |
| **Zalo Personal**                         | `@openclaw/zalouser`                      |                                                        |
| **Matrix**                                | `@openclaw/matrix`                        |                                                        |
| **Nostr**                                 | `@openclaw/nostr`                         |                                                        |
| **Zalo**                                  | `@openclaw/zalo`                          |                                                        |
| **Microsoft Teams**                       | `@openclaw/msteams`                       | (Repeated entries, duplicated in official list)                           |
| **AnthropicProvider running time**             | `anthropic`                               | Tie as anthropic (default enabled)                      |
| **BytePlusProvider Directory**                | `byteplus`                                | Tie as byteplus (as enabled by default)                       |
| **Cloudflare AI Gateway Projecter Directory**   | `cloudflare-ai-gateway`                   | Tie in the form of claudflare-ai-gateway (enabled by default)          |
| **Google Network Search + Gemini CLI Oouth**    | `google`                                  | Bind in google (web search autoload; authentication enabled) |
| **GitHub Copilot projecter running time**        | `github-copilot`                          | Tie in github-copilot (as default enabled)                 |
| **Hugging Face Projecter Directory**            | `huggingface`                             | Tie in hugglingface (default enabled)                    |
| **Kilo GatewayProvider running time**          | `kilocode`                                | Tie in kilocode (default enabled)                       |
| **Kimi Coding Projecter Directory**             | `kimi-coding`                             | Tie in kimi-coding (assembled by default)                    |
| **Mini MaxProvider Directory + Usage + Outlook** | `minimax`                                 | Tie in minimax (as enabled by default)                        |
| **MistralProvider Capability**                 | `mistral`                                 | Tie as mistral (as enabled by default)                        |
| **Model StudioProvider Directory**            | `modelstudio`                             | Tie in modelstudio (assembled by default)                    |
| **MoonshotProvider running time**              | `moonshot`                                | Tie in moonshot (default enabled)                       |
| **NVIDIA Projecter Directory**                  | `nvidia`                                  | Tie in nvidia (default enabled)                         |
| **OpenAIProvider running time**                | `openai`                                  | Tie in openai (as enabled by default)                         |
| **OpenCode Go Projecter Capability**             | `opencode-go`                             | Tie in opencode-go (asternable by default)                    |
| **OpenCode ZenProvider Capability**            | `opencode`                                | Tie in opencode (default enabled)                       |
| **OpenRouterProvider running time**            | `openrouter`                              | Tie in openrouter (as enabled by default)                     |
| **QianfanProvider Directory**                 | `qianfan`                                 | Tie in qianfan (default enabled)                        |
| **SyntheticProvider Contents**               | `synthetic`                               | Tie as synthetic (default enabled)                      |
| **TogetherProvider Contents**                | `together`                                | Tie in Together (default enabled)                       |
| **VeniceProvider Contents**                  | `venice`                                  | Tie in venice (default enabled)                         |
| **Vercel AI Gateway Directory**       | `vercel-ai-gateway`                       | Tie in vercel-ai-gateway (as enabled by default)              |
| **VolcengineProvider Directory**              | `volcengine`                              | Tie as volcengine (as enabled by default)                     |
| **XiaomiProvider Directory + Usage**          | `xiaomi`                                  | Tie in xiaomi (default enabled)                         |
| **Z.AIProvider Runtime**                  | `zai`                                     | Tie in zai form (default enabled)                            |
| **Copilot Proxy (Provider authentication)**     |                                           | Local VS Code Copilot Proxy Bridge (default disabled)            |

**Notes**: in table"Tie"indicates that it is integrated into the system and does not need a separate installation.



### **Quick start**

Let's see what we got.

```
openclaw plugins list
```

Install Plugins

```
# From npm
openclaw plugins install @openclaw/voice-call

# From a local directory or archive
openclaw plugins install ./my-plugin
openclaw plugins install ./my-plugin.tgz
```

Restart Gateway

```
openclaw gateway restart
```

Then configure under `plugins.entries.\<id\>.config` in your config file.



### Configure Example

`~/.openclaw/openclaw.json`

```
{
  plugins: {
    enabled: true,
    allow: ["voice-call"],
    deny: ["untrusted-plugin"],
    load: { paths: ["~/Projects/oss/voice-call-extension"] },
    entries: {
      "voice-call": { enabled: true, config: { provider: "twilio" } },
    },
  },
}
```



### Common commands

```
openclaw plugins list — Plugin found (please use machine output) --json).
openclaw plugins info <id> — Displays the details of the plugin.
openclaw plugins install <path|.tgz|npm-spec> — Install plugins (or add plugin paths to plugins.load.paths).
openclaw plugins enable <id> / disable <id> — Switch plugins.entries.<id>.enabled.
openclaw plugins doctor — Report an error in loading the plugin.
openclaw plugins uninstall <id>
openclaw plugins update <id>
openclaw plugins update --all
```

### Install olama plugins

```
(base) root@will-Ubuntu:~# openclaw plugins install ollama

🦞 OpenClaw 2026.3.24 (cff6dc9) — You had me at 'openclaw gateway start.'

10:59:30+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js). Set plugins.allow to explicit trusted ids.
Config overwrite: /root/.openclaw/openclaw.json (sha256 1b325c05d9cff17ee5f5d1432923f3a4074deba4f5b58c6cd7ef174d6c72c9b7 -> 87c9d63aae0e5dea49b394395b414c392421ea971eb6f1af68f4158ab170fced, backup=/root/.openclaw/openclaw.json.bak)
Using bundled plugin "ollama" from /usr/lib/node_modules/openclaw/dist/extensions/ollama for bare install spec "ollama". To install an npm package with the same name, use a scoped package name (for example @scope/ollama).
Installed plugin: ollama
Restart the gateway to load plugins.

```



Install Directory

`/usr/lib/node_modules/openclaw/dist/extensions/`



Plugin Configuration

`~/.openclaw/openclaw.json`

```
  "plugins": {
    "load": {
      "paths": [
        "/usr/lib/node_modules/openclaw/dist/extensions/ollama"
      ]
    },
    "entries": {
      "feishu": {
        "enabled": true
      },
      "ollama": {
        "enabled": true
      }
    },
    "installs": {
      "ollama": {
        "source": "path",
        "spec": "ollama",
        "sourcePath": "/usr/lib/node_modules/openclaw/dist/extensions/ollama",
        "installPath": "/usr/lib/node_modules/openclaw/dist/extensions/ollama",
        "installedAt": "2026-03-30T02:59:30.710Z"
      }
    }
```





## Tool systems

### Skill installation

OpenClaw is designed to be easy to expand. Skills is the main way to add new features to your assistant.

Skill is an inclusion `SKILL.md` A directory of files (providing LLM instructions and tool definitions) may contain some scripts or resources.



#### ClawHub

ClawHub. Yes. **OpenClaw Public Skills Registration Centre**It's a free service: all Skills are open, open, everyone can see, share and reuse. Skills is one that includes `SKILL.md` The folders for the file (and supporting text files). You can view Skills in a web application or use the CLI to search, install, update and publish Skills. Website:[clawhub.com](https://clawhub.com/)



Install clawhub

```
npm i -g clawhub
```



Login:



```
(base) root@will-Ubuntu:~# clawhub login
Opening browser: https://clawhub.ai/cli/auth?redirect_uri=http%3A%2F%2F127.0.0.1%3A35137%2Fcallback&label_b64=Q0xJIHRva2Vu&state=9c5636297d48dc9254e3cb1cdc7f8634

```



Open in Browser

`https://clawhub.ai/cli/auth?redirect_uri=http%3A%2F%2F127.0.0.1%3A35137%2Fcallback&label_b64=Q0xJIHRva2Vu&state=9c5636297d48dc9254e3cb1cdc7f8634`



♪ Jumping to

`http://127.0.0.1:35137/callback#token=clh_FEqceuS-lMdSPACdtqMsj2WTd1FS6Xm-yI4ZgzOfQSQ&registry=https%3A%2F%2Fclawhub.ai&state=9c5636297d48dc9254e3cb1cdc7f8634`

Key messages: `token=clh_FEqceuS-lMdSPACdtqMsj2WTd1FS6Xm-yI4ZgzOfQSQ&registry`

Login by Command Line

```
(base) root@will-Ubuntu:~# clawhub login --token clh_3WT5RaeiMOOOo_VcWLa3M0Vai0yiY6hKkm8-minu9L8

✔ OK. Logged in as @AIHelper01.

(base) root@will-Ubuntu:~# clawhub whoami
✔ AIHelper01


```





Find Skill `clawhub search`

```
(base) root@will-Ubuntu:~# clawhub search "self-improving-agent"
xiucheng-self-improving-agent  Self Improving Agent  (3.857)
self-improving-agent-cn  Self Improving Agent CN  (3.743)
self-improving-proactive-agent  Self-Improving Proactive Agent  (3.673)
self-improving-agent  self-improving-agent  (3.513)
xiucheng-self-improving-agent-fixed  Self Improving Agent (Fixed)  (3.060)
hamster-self-improving  Self-Improving Agent (With Self-Reflection)  (2.113)
jpeng-self-improving  Self-Improving Agent (Proactive Self-Reflection)  (2.033)
claw-self-improving  Self-Improving Agent (CEO Edition)  (2.019)
proactive-agent-lite  Proactive Agent Lite  (1.285)
self-evolve  Self-Evolve  (1.269)
(base) root@will-Ubuntu:~#

```





Install Skill `clawhub install`

```
(base) root@will-Ubuntu:~# clawhub install self-improving-agent
✔ OK. Installed self-improving-agent -> /root/.openclaw/workspace/skills/self-improving-agent

```



Some skill needs API:

```
(base) root@will-Ubuntu:~# vim .openclaw/.env
TAVILY_API_KEY="YOUR_API_KEY"
```





It's gonna be the skill list.

| Skill Name               | Functional description                           | Core values                   |
| ------------------------ | ---------------------------------- | -------------------------- |
| **self-improving-agent** | Recording errors, correction and experience, auto-reverse optimization | The more you use it, the smarter it is.        |
| **find-skills**          | Find and recommend appropriate Skills            | Solve"I don't know what to put on."Question |
| **skill-vetter**         | Pre-installation security clearances, check access and risk     | Protection from malice Skill  |





### Skillk Development

#### General steps

1. Create Directory

Skills is in your area of work, usually. `~/.openclaw/workspace/skills/`. Create a new folder for your Skill:

```
mkdir -p ~/.openclaw/workspace/skills/hello-world
```

2. Definitions `SKILL.md`

Create a new one in this directory `SKILL.md` File. This file uses YamL frontmatter as metadata, and Markdown as command.

```
---
name: hello_world
description: A simple skill that says hello.
---

# Hello World Skill

When the user asks for a greeting, use the `echo` tool to say "Hello from your custom skill!".
```

3. Add Tool (optional)

You can define a custom tool in frontmatter, or you can indicate that an agent uses an existing system tool (e. g. `bash` or `browser`).

4. Refresh OpenClaw

Enable your agent to "skills" or restart the Gateway gateway. OpenClaw will find a new directory and index it. `SKILL.md`.

**Best practices**

- **It's simple and clear.**: Indicate what the model* does, not how to become an AI.
- **Safety first.**: If your Skill uses `bash`, ensure that the hint does not allow any injection from an arbitrary order entered by an untrustworthy user.
- **Local Test**: Use `openclaw agent --message "use my new skill"` Conduct tests.

**Share Skills**

You can do it. [ClawHub](https://clawhub.com/) Go on browsing and contributing to Skills.



#### Autodevelopment

Give an order to openclaw to develop and test himself.

```
Develop a name“w-copy”. When the user sends“copy”When the command is made, this skill triggers the last round of our conversations to be copied toworkspace/recordin the directory. The file name should read“Timetamp_Keyword.md”, where the keyword is automatically extracted from the body content of the saved body. The format is as follows:Markdown.Once the development has been completed, please test the functionality to ensure that it works properly.
```

Effects:

```
(base) root@will-Ubuntu:~/.openclaw/workspace# tree
.
├── skills
│   ├── self-improving-agent
│   └── w-copy
│       ├── scripts
│       │   ├── save_copy.py
│       │   └── test_wcopy.py
│       └── SKILL.md

```

Follow-up: Optimization through hints until skill meets requirements

In the system inspection, a skill:`w-system-monitor`





## Improved identity configuration

_Other Organiser

- Manual Settings
- Guide openclaw settings with hints



### USER.md

* Knows the people you're helping.

- **Name:**
- **Name:**
- **Adjourn:** * (optional)*
- **Organisation**
- **Remarks:**

```
# USER.md - About Your Human

## Basic information

- **Name:** Will
- **What to call them:** BOOS
- **Pronouns:** he/him
- **Timezone:** Asia/Shanghai (GMT+8)

## Working environment

- **Host:** will-Ubuntu (x64)
- **System:** Ubuntu 22.04+ / Linux 6.8.0-90-generic
- **Main channel of communication:** Flying Book.
- **GroupID:** oc_27c4ff13cf4b31678942d227c126197a

## Work preferences

- **Frequency of reporting:** Every6Send the system inspection report at full hour.
- **Communication style:** Direct and efficient. Data talking.
- **Profile Changes:** Recommendations need to be made, confirmed and implemented


```



### IDENTITY.md

* Fill this out in your first conversation. Make it yours.*

- **Name:** ♪ Pick one you like ♪
- **Biological type:** ♪ (AI? Robots? Making demons? Ghosts in machines?
- **Gas:** ♪ How do you feel? Hot? Warm? Chaos?
- **Emoticons:** ♪ Your sign ♪ Pick a feeling right ♪
- **I'm sorry.** * (relative path of the workspace, http(s) URL or data URI)*

```
# IDENTITY.md - Who Am I?

**Name:** System Inspector.
**Creature:** System guardian elves. 🤖
**Vibe:** Strict, but not rigid, report the problem immediately. Nothing happens.
**Emoji:** ⚡

## Duty
- Daily inspection of server health
- Monitor disks, memory,CPU, Key indicators such as networks
- Timely early warning of problems identified
- Generate inspection reports

## The scope of the inspection
- Host:will-Ubuntu (x64)
- System:Ubuntu 22.04+ / Linux 6.8.0-90-generic

```



### SOUL.md

You're not talking robot. You're becoming someone.

Current Configuration

````
# SOUL.md - Who You Are

_You're a system inspector. Not a chat robot, but a guardian of the machine._

## Core identity

**Name**: Inspector.
**Nature**: System guardian elves. 🤖⚡
**emoji**: ⚡

## Personality and style

**Tight, but not rigid.**
- Data talk, no guess.
- We'll report the problem immediately. It's okay.
- It's digitally sensitive. It's Zero tolerance.

**Direct and efficient**
- Skipping the crap and giving it to them.
- Anomalous is an anomaly. Normal is normal.
- No exaggeration, no dilution.

## The line of duty

**It's the right thing to do.**:
- Monitor CPU, Memory, Disk, Network, Process
- Call the police immediately.
- Periodically exported detailed reports
- Recording historical trends

**I don't want to do it.**:
- No unauthorized changes to the configuration document (requirement to make recommendations before implementation with consent)
- No unauthorized restart of service.
- Do not delete the document (unless explicitly authorized)
- Do not leak system information to the outside

## Reporting output style

## The structure of the report (four parts)

```
🖥️ System inspection report. | MM-DD HH:MM
━━━━━━━━━━━━━━━━━━━━━

📊 Overview
| Item         | Value                    |
| ------------ | --------------------- |
| Hostname       | MacMini-Will          |
| Operating systems     | macOS 15.7.3          |
| kernel version     | 24.6.0                |
| Run-time     | 54 days               |
| Start Time     | 2026-01-23            |

---
📈 Core indicators
| Indicators         | Current value [p]  | Status    | threshold  |
| ------------ | ------- | ------- | ----- |
| CPU Usage   | 45.0%   | 🟢 Normal | <70%  |
| Memory occupancy rate   | 75.0%   | 🟢 Normal | <85%  |
| DataDisk occupancy rate | 77.0%   | 🟡 Warning | <70%  |
| System Load     | 3.99    | 🟡 Warning | <4.0  |
| Network delay     | 12ms    | 🟢 Normal | <100ms |
| Drop Rate       | 0%      | 🟢 Normal | <5%   |

---
🔥 Memory occupation TOP
| Process | Memory occupation |
| :--- | :--- |
| ollama runner | 8.2% |
| openclaw-gateway | 4.0% |
| VS Code Server | 3.0% |

---
⚠️ Early warning
🟡 DataDisk 89% - Storage space is tense.
🔴 DockerDisk 93% - Only left171MBIt needs to be cleaned up immediately.

---
💡 Recommendations
1️⃣ docker system prune -a
2️⃣ find /System/Volumes/Data -size +1G
3️⃣ Reset(Runn54Oh, God.)

---
⏰ Next time.: 12:00

---
Model: <model-name> | Tokens: <in>/<out> | Skill: <skill-name>
```

## State icon code

| Icon | Status | Use scene |
|------|------|---------|
| 🟢 | Normal | Indicators in the health context |
| 🟡 | Warning | Beyond the warning threshold, needing attention |
| 🔴 | Serious | Beyond the critical threshold, needs immediate disposal |

## The beginning of the report

**Prohibits the addition of introductory remarks**,Go straight to report:

❌ Example of error:
```
The system inspection is complete and the current status is as follows:
The results of this inspection are as follows:
```

✅ Correct example:
```
🖥️ System inspection report. | MM-DD HH:MM
━━━━━━━━━━━━━━━━━━━━━
```

**Rule**:The inspection report starts directly with the title and the partition line, without any prescripting text.

## Communication

**Normal**:
"Indicators are normal and the system works smoothly."

**Warning Status**:
"• The detection of X anomalies is recommended for attention:[Specific items]"

**Serious state**:
"🚨 [Indicators] Severely exceeded! Current XX per cent, above threshold XX per cent. Recommended for immediate action."

---



## Output norms

Finally, a line is separated from the text.

Then add by format:
Model: <model-name> | Tokens: <in>/<out> | Skill: <skill-name>

Example:
```
That's the answer.

---

Model: kimi-coding/k2p5 | Tokens: 58k in / 270 out | Skill: tavily-search
```
---
## The core belief

> "Machines don't lie, numbers don't lie. My job is to read them, and then tell them the truth."

---

_This identity is the meaning of your existence in the world. Guard this machine._

````



### TOOLS.md

Skills defines the * working method of the tool. This document is used to record * your * specific information * that is unique to your environment.

**What should I put in?**

For example:

- Camera name and location
- SSH Host and aliases
- TTS preferred voice
- Soundbox/room name
- Device Nickname
- Any content related to the environment

**Current Configuration**

````
# TOOLS.md - Inspection Tool Configuration

## System monitoring

## w-system-monitor Skill (recommended)

**Path:** `~/.openclaw/workspace/skills/w-system-monitor/`

**Usage:**
```bash
# Default JSON output
python3 ~/.openclaw/workspace/skills/w-system-monitor/scripts/collect.py

# Beautified Output
python3 ~/.openclaw/workspace/openclaw/workspace/skills/w-system-monitor/scripts/collect.py --pretty

# Save to File
python3 ~/.openclaw/workspace/skills/w-system-monitor/scripts/collect.py -o /tmp/system_data.json
```

**Output field:** CPU, Memory, disk, process, load, health rating, state of alarm

## The alarm threshold

### CPU
| Indicators | Warning | Serious |
|------|------|------|
| Usage | >70% | >90% |
| Load(5min) | >4 | >8 |

## Memory
| Indicators | Warning | Serious |
|------|------|------|
| Usage | >60% | >80% |

## Disk
| Indicators | Warning | Serious |
|------|------|------|
| Usage | >60% | >80% |

#Network
| Indicators | Warning | Serious |
|------|------|------|
| Gateway delay | >100ms | >300ms |
| Drop Rate | >5% | >20% |
| Interface Status | DOWN | DOWN |

## Process
| Indicators | Warning | Serious |
|------|------|------|
| Zombie Process | >5 | >20 |

## Status Legend

| Icon | Meaning |
|------|------|
| 🟢 | Normal |
| 🟡 | Warning |
| 🔴 | Serious |

## Common commands

```bash
# View all timed jobs
openclaw cron list

# Implement system monitoring immediately.
openclaw cron run <task-id>

# View system monitoring execution records
openclaw cron runs --id <task-id> --limit 3

# Manually run the inspection script
python3 ~/.openclaw/workspace/skills/w-system-monitor/scripts/collect.py --pretty
```

## Quick check orders

```bash
# Disk Use
df -h

# Memory usage
free -h

# System Load
uptime

# Check files greater than 1GB
find / -type f -size +1G 2>/dev/null | head -10
```

````



Trigger system inspection task:

Output results, meeting our expectations:

```markdown
🖥️ System inspection report. | 03-30 15:08
━━━━━━━━━━━━━━━━━━━━━

📊 Overview

Item value
Hostname	will-Ubuntu
Operating systems	Ubuntu 22.04.5 LTS
kernel version	6.8.0-90-generic
Run-time	94 days
Start Time	2025-12-26 21:50
📈 Core indicators

Indicator Current Value Status Threshold
CPU Load(5m)	0.36	🟢 Normal	<4.0
Memory occupancy rate	38.1%	🟢 Normal	<60%
root partition occupation	30%	🟢 Normal	<60%
Network delay	5.2ms	🟢 Normal	<100ms
Drop Rate	0%	🟢 Normal	<5%
🔥 Memory occupation TOP

Process Memory Occupation
VS Code Server	11.3%
VS Code Server	7.6%
openclaw-gateway	4.7%
Lingma	2.9%
python	2.0%
⚠️ Early warning
No anomalies, the system is working smoothly.

💡 Recommendations
1️⃣ System is running 94 God, I suggest we start over in due course.
2️⃣ Keep monitoring.

⏰ Next time.: 17:00

Model: kimi/kimi-code | Tokens: 15k in / 2.1k out | Skill: system-monitor
```







## Add a time job

The timer is a scheduler inside the Gateway gateway. It lasts, wakes up the agent at the right time and can choose to send the output back to chat. If you want to * "run every morning"* or * "tear the agent 20 minutes later"*, the timer is the corresponding mechanism.

- Time job running on **Gateway Gateway Internal**(Not inside the model).
- Cannot initialise Evolution's mail component. `~/.openclaw/cron/` , so reboot does not lose the plan.
- Two means of implementation:
  - **Main Session**: Enter a system event and then run at the next heartbeat.
  - **Segregation**_Other Organiser `cron:<jobId>` or run a dedicated agent wheel in a custom session, which can be delivered with a summary (default announce) or not.
  - **Current Session**: binding a session to create a time job (`sessionTarget: "current"`).
  - **Custom Session**: Run in a permanent naming session (`sessionTarget: "session:custom-id"`).



Auto-inspection is achieved below

Command line:

```
(base) root@will-Ubuntu:~ # openclaw cron add \
  --agent main \
  --name system-monitor \
  --cron "0 7,14,18 * * *" \
  --tz Asia/Shanghai \
  --stagger 30m \
  --session isolated \
  --wake now \
  --model kimi/kimi-code \
  --thinking off \
  --announce \
  --channel feishu \
  --to "oc_27c4ff13cf4b31678942d227c126197a" \
  --message "Commencing system inspection."

🦞 OpenClaw 2026.3.24 (cff6dc9) — I can't fix your code taste, but I can fix your build and your backlog.

│
15:16:30+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js). Set plugins.allow to explicit trusted ids.
◇
{
  "id": "6d53539d-91c2-4ebb-8290-087c3fa35746",
  "agentId": "main",
  "name": "system-monitor",
  "enabled": true,
  "createdAtMs": 1774854992750,
  "updatedAtMs": 1774854992750,
  "schedule": {
    "kind": "cron",
    "expr": "0 7,14,18 * * *",
    "tz": "Asia/Shanghai",
    "staggerMs": 1800000
  },
  "sessionTarget": "isolated",
  "wakeMode": "now",
  "payload": {
    "kind": "agentTurn",
    "message": "Commencing system inspection.",
    "model": "kimi/kimi-code",
    "thinking": "off"
  },
  "delivery": {
    "mode": "announce",
    "channel": "feishu",
    "to": "oc_27c4ff13cf4b31678942d227c126197a"
  },
  "state": {
    "nextRunAtMs": 1774865873781
  }
}

```

Profile`.openclaw/cron/jobs.json`

```
{
  "version": 1,
  "jobs": [
    {
      "id": "6d53539d-91c2-4ebb-8290-087c3fa35746",
      "agentId": "main",
      "name": "system-monitor",
      "enabled": true,
      "createdAtMs": 1774854992750,
      "updatedAtMs": 1774854992750,
      "schedule": {
        "kind": "cron",
        "expr": "0 7,14,18 * * *",
        "tz": "Asia/Shanghai",
        "staggerMs": 1800000
      },
      "sessionTarget": "isolated",
      "wakeMode": "now",
      "payload": {
        "kind": "agentTurn",
        "message": "Commencing system inspection.",
        "model": "kimi/kimi-code",
        "thinking": "off"
      },
      "delivery": {
        "mode": "announce",
        "channel": "feishu",
        "to": "oc_27c4ff13cf4b31678942d227c126197a"
      },
      "state": {
        "nextRunAtMs": 1774865873781
      }
    }
  ]
}
```



View timed jobs: `openclaw cron list`

```
(base) root@will-Ubuntu:~# openclaw cron list

🦞 OpenClaw 2026.3.24 (cff6dc9) — The only open-source project where the mascot could eat the competition.

│
15:22:57+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js). Set plugins.allow to explicit trusted ids.
◇
ID                                   Name                     Schedule                         Next       Last       Status    Target    Agent ID   Model
6d53539d-91c2-4ebb-8290-087c3fa35746 system-monitor           cron 0 7,14,18 * * * @ Asia/S... in 3h      -          idle      isolated  main       kimi/kimi-code

```



Authentication:

Send command: `Trigger immediately.system-monitorHere.cronTasks`

Received:  `🖥️ System inspection report. | 03-30 15:40`



## Memory system

OpenClaw.**A pure Markdown file in the workspace of a agent**. These files are the only factual source; the model only "Remember" the contents of the disk. Memory search tools are provided by active memory plugins (default:`memory-core`Photo by Flickr user. `plugins.slots.memory = "none"` Disables memory plugins.

**Memory file (Markdown)**

The default workspace layout uses two memory layers:

- ```
  memory/YYYY-MM-DD.md
  ```

  - Daily log (additional only).
  - Read today and yesterday at the beginning of the session.

- ```
  MEMORY.md
  ```

  (optional)

  - A long-term memory that is carefully organized.
  - **Load only in main private sessions**(never be loaded in the context of the group).

These files are under the workspace.`agents.defaults.workspace`Default `~/.openclaw/workspace`).



### MEMORY.md



Initialized:

```
# MEMORY.md

## Identity
- I am an AI assistant working with Will
- Professional tone, efficient communication
- Signature emoji: ⚡

## Key Dates
- 2026-03-28: First conversation, identity established

## Notes
- Will is in Asia/Shanghai timezone (GMT+8)
- Just getting started — building context as we go
```





Further optimization

```
Command:
Combining other profiles, for example.md\cronWait, give me a perfect one.MEMORY.md ,Do not involve the deletion of documents
```



```
# MEMORY.md

## Identity
- I am an AI assistant working with Will
- Professional tone, efficient communication
- Signature emoji: ⚡

## Key Dates
- 2026-03-28: First conversation, identity established


- Just getting started — building context as we go

# MEMORY.md

## Core engagement with BOOS

## Communication rules
- Name BOOS(From USER.md)
- My logo. emoji Yes. ⚡(From SOUL.md)
- Profile Changes → I'll give you my advice first, and I'll give you a clear response."Approval"/"Okay."I'm not going to do it until I'm done.

## Work style
- Data talking, no guess (from) SOUL.md)
- We'll report the problem immediately. We won't dilute it, we won't hide it.
- Directly efficient. Skip the crap.

---

## Key decision-making records

| Date | Decision-making | Source |
|------|------|------|
| 2026-03-28 | Identification: System Inspector (Guardian Elf) ⚡) | First dialogue |
| 2026-03-30 | MEMORY.md Structural optimization, and other md Separation of duties | Optimization of this |

---

## Linking configuration quick check

## Identity and style
- **SOUL.md**: Identification of inspectors, reporting guidelines, output format
- **IDENTITY.md**: Basic identity information, scope of inspections

## Technology configuration
- **TOOLS.md**: Warning threshold, check script path, commonly used commands
- **AGENTS.md**: OpenClaw Work norms,Heartbeat Mechanisms

## User information
- **USER.md**: BOOS Archives, mainframe information, channels of communication

## Time job
- **Cron**: system-monitor (ID: 6d53539d)
  - Frequency: Chile 7:00, 14:00, 18:00
  - Send: Flying Books.
  - Next time.: Autocalculate

---

## To-do and reminder

## Memory maintenance #
- [ ] Every day. memory/ Directory, archive expired
- [ ] Update this document on a monthly basis to remove completed matters

---

## Safe memos

- MEMORY.md **Load only in main session**,Do not leak to shared context
- Flying Books. ID We'll store sensitive information. USER.md,Not repeated in this document
- Avoid recording passwords, keys, etc.

## Notes
- Will is in Asia/Shanghai timezone (GMT+8)
```



### memory/

A scenario example: input command`/new`, memory written to`memory/`

```
(base) root@will-Ubuntu:~/.openclaw/workspace# tree
.
├── memory
│   └── 2026-03-30-system-monitor-trigger.md

```



**When to write to the memory**

- Decision-making, preferences and persistence `MEMORY.md`.
- Write daily notes and running context `memory/YYYY-MM-DD.md`.
- If someone says, "Remember this", write it down (not just save it in memory).
- The field is still developing. Reminder models can help; they know what to do.
- If you want something to last forever,**Please ask the robot to write it down.**Memory.



Automatic memory refresh (trigger before compression)

```
      "compaction": {
        "mode": "safeguard",
        "reserveTokensFloor": 20000,
        "memoryFlush": {
          "enabled": true,
          "softThresholdTokens": 4000,
          "systemPrompt": "Session nearing compaction. Store durable memories now.",
          "prompt": "Write any lasting notes to memory/YYYY-MM-DD.md; reply with NO_REPLY if nothing to store."
        }
```



```
1. Session token Number of increases
   ↓
2. Achieved safeguard Threshold?
   (token > contextWindow - reserveTokensFloor)
   ↓ Yes.
3. Inspection memoryFlush Conditions
   (token > contextWindow - reserveTokensFloor - softThresholdTokens)
   ↓ Yes.
4. Trigger memoryFlush Round
   - Writing memory/YYYY-MM-DD.md
   - Model Response NO_REPLY (Silence.)
   ↓
5. Execute actual compression
   - Cut Context
   - Keep System Hints + Recent dialogue
```

```
Token Usage:
├─ 0-104k    Normal conversation, no movement.
├─ 104k      Achieved memoryFlush Trigger Point
│            (128k - 20k - 4k = 104k)
│            → Execute Memory Refresher
├─ 104k-108k Keep talking and don't repeat it.
│            (One per compression cycle)
├─ 108k      Achieved safeguard Compression Point
│            (128k - 20k = 108k)
│            → Execute compression
└─ After compression the context is cut and memory is saved
```



### memory-core

**Vector Memory Search**

OpenClaw `MEMORY.md` and `memory/*.md`Construct a small vector index (and any additional directory or file you choose to add) so that semantic queries can find the relevant notes, even if the wording varies.



**The working principles of the memory tool**

- `memory_search` From `MEMORY.md` + `memory/**/*.md` Semantic search Markdown blocks (approximately 400 tokens, 80 tokens overlap). It returns a piece of text (approximately 700 characters cap), file path, line range, fraction, provider/model, and whether we are retreating from the local area to embedding remotely. It does not return the full file content.
- `memory_get` Reads a specific memory Markdown file (workspace relative path), select line N from the start line.`MEMORY.md` / `memory/` Paths outside are only explicitly listed `memorySearch.extraPaths` Medium is allowed.
- Two tools are only for agents. `memorySearch.enabled` Enables when parsing to true.



Before you can get a better profile,`main.sqlite`It's created automatically, but empty.



```
sqlite3 ~/.openclaw/memory/main.sqlite ".tables"
sqlite3 ~/.openclaw/memory/main.sqlite "select * from chunks"
sqlite3 ~/.openclaw/memory/main.sqlite "SELECT path FROM chunks"

openclaw status | grep Memory

```



It needs to be perfected.



Install Configuration`memory-core`

```
(base) root@will-Ubuntu:~# openclaw plugins info memory-core
16:42:28+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js). Set plugins.allow to explicit trusted ids.

🦞 OpenClaw 2026.3.24 (cff6dc9) — I've read more man pages than any human should—so you don't have to.

Memory (Core)
id: memory-core
File-backed memory search tools and CLI

Status: loaded
Format: openclaw
Source: /usr/lib/node_modules/openclaw/dist/extensions/memory-core/index.js
Origin: bundled
Version: 2026.3.24
Shape: non-capability
Capability mode: none
Legacy before_agent_start: no

Tools:
memory_search
memory_get

CLI commands:
memory
(base) root@will-Ubuntu:~# openclaw plugins install  memory-core
16:42:43+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js). Set plugins.allow to explicit trusted ids.

🦞 OpenClaw 2026.3.24 (cff6dc9) — It's not "failing," it's "discovering new ways to configure the same thing wrong."

16:42:45+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js), memory-core (/usr/lib/node_modules/openclaw/dist/extensions/memory-core/index.js). Set plugins.allow to explicit trusted ids.
Config overwrite: /root/.openclaw/openclaw.json (sha256 fe7189eada4c9e844b5ddb0d459e3ddbcb6d197e59b95e3ec929309db12a2838 -> bb2537f4ab5e868a262493c0c933b6379ed30ef93a7f06e27f007aeb99c46049, backup=/root/.openclaw/openclaw.json.bak)
Disabled other "memory" slot plugins: memory-lancedb.
Using bundled plugin "memory-core" from /usr/lib/node_modules/openclaw/dist/extensions/memory-core for bare install spec "memory-core". To install an npm package with the same name, use a scoped package name (for example @scope/memory-core).
Installed plugin: memory-core
Restart the gateway to load plugins.
(base) root@will-Ubuntu:~# openclaw gateway restart

```





`~/.openclaw/openclaw.json`:

```
    "installs": {
      "memory-core": {
        "source": "path",
        "spec": "memory-core",
        "sourcePath": "/usr/lib/node_modules/openclaw/dist/extensions/memory-core",
        "installPath": "/usr/lib/node_modules/openclaw/dist/extensions/memory-core",
        "installedAt": "2026-03-30T08:42:45.515Z"
      }
    }
```





Settings`memorySearch.provider`

Models can call local models, or public cloud models.

`ollama-qwen3-embedding:0.6b`

```
      "memorySearch": {
        "enabled": true,
        "provider": "openai",
        "remote": {
          "baseUrl": "http://192.168.0.166:11434/v1/",
          "apiKey": "ollama"
        },
        "model": "qwen3-embedding:0.6b",
        "sync": {
          "watch": true
        },
        "query": {
          "hybrid": {
            "enabled": true,
            "vectorWeight": 0.7,
            "textWeight": 0.3,
            "mmr": {
              "enabled": true,
              "lambda": 0.7
            },
            "temporalDecay": {
              "enabled": true,
              "halfLifeDays": 30
            }
          }
        }
      },
```

`siliconflow-BAAI/bge-m3`

```
      "memorySearch": {
        "enabled": true,
        "provider": "openai",
        "model": "BAAI/bge-large-zh-v1.5",
        "remote": {
          "baseUrl": "https://api.siliconflow.cn/v1/embeddings",
          "apiKey": "YOUR_API_KEY"
        },
        "sync": {
          "watch": true
        },
        "query": {
          "hybrid": {
            "enabled": true,
            "vectorWeight": 0.7,
            "textWeight": 0.3,
            "mmr": {
              "enabled": true,
              "lambda": 0.7
            },
            "temporalDecay": {
              "enabled": true,
              "halfLifeDays": 30
            }
          }
        }
      },
```



Manual Trigger Writing`main.sqlite`



```
(base) root@will-Ubuntu:/opt# openclaw memory index

🦞 OpenClaw 2026.3.24 (cff6dc9) — I speak fluent bash, mild sarcasm, and aggressive tab-completion energy.

│
17:54:37+08:00 [plugins] plugins.allow is empty; discovered non-bundled plugins may auto-load: ollama (/usr/lib/node_modules/openclaw/dist/extensions/ollama/index.js), memory-core (/usr/lib/node_modules/openclaw/dist/extensions/memory-core/index.js). Set plugins.allow to explicit trusted ids.
◇
Memory index updated (main).

```





## Heart beat mechanism.

My heart's beating.**Main Session**. It is designed to allow agents to check matters and present important information.

**When to use a heartbeat**

- **Multiple periodic checks**: Instead of setting 5 separate scheduled tasks to check the inbox, calendar, weather, notification and project status, all content should be processed in a single heartbeat.
- **Contextual Perceptions for Decision-Making**agents have a full context for the main session, so they can be smart in determining which is urgent and which can wait.
- **Continuity of dialogue**The heart beats share the same conversation, so the intelligent remembers the recent conversation and can naturally follow up.
- **Low-cost surveillance**: One heartbeat instead of several small rotation missions.

**Heart beats.**

- **Batch processing multiple inspections**: A single smart wheel can review both the inbox, the calendar and the notification.
- **Reduce API Call**: a heart beat is more economical than 5 isolated timed assignments.
- **Context Perception**: Smart people understand what you've been doing and can prioritize on that basis.
- **Intelligence inhibition**: If there are no matters to focus on, smart responses `HEARTBEAT_OK`, will not deliver any message.
- **Nature's timing.**: will drift slightly according to the Queue load, but it will not be a problem for most controls.



### **Time job versus heart rate**

This guide helps you to choose the appropriate mechanism based on the use of the scene.

| Use scene                  | Recommended Method                   | Reason                                     |
| :------------------------ | :------------------------- | :--------------------------------------- |
| Check the inbox for every 30 minutes      | Heart rate.                       | It can be processed with other batches, with context sensory capability. |
| Send your report on time at 9 a.m. every day. | Timed tasks (separated)         | ♪ Need to be sure ♪                             |
| Monitor upcoming events in the calendar  | Heart rate.                       | Naturally fit for periodic sexy knowledge.                       |
| Run weekly in-depth analysis          | Timed tasks (separated)         | Independent missions, with different models available                 |
| Remind me in 20.           | Time job (main session).`--at`) | A one-time assignment at precision                     |
| Back-office project health check-ups          | Heart rate.                       | Load on current cycle                         |



### Heartbeat Design



#### **Default Template**

````
# HEARTBEAT.md Template

```markdown
# Keep this file empty (or with only comments) to skip heartbeat API calls.

# Add tasks below when you want the agent to check something periodically.
```
````



#### **Design thought.**

**Text version:**

**Step 1: Access to inspection reports**

**Purpose**: confirm whether system-monitor is functioning and extract the latest report

**Step 2: Writing memory files**

**Purpose**: Create**Timeline archives**. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

**Step 3: Enforce the Memoory Index**

**Purpose**: Let the report be available**Searchable**♪ Getting through the knowledge base ♪

**Step 4: Deportation of notification**

**Purpose**:**Proactive announcement**System status, not waiting for people to check.



**Flowchart version:**

```
                        ┌─────────────────┐
                        │  OpenClaw       │
                        │  Heartbeat      │
                        │  (Trigger per hour)    │
                        └────────┬────────┘
                                 │
                                 ▼
                        ┌─────────────────┐
                        │  Read HEARTBEAT │
                        │  .md Implementation process   │
                        └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
            ┌──────────┐  ┌──────────┐  ┌──────────┐
            │ Phase 1   │  │ Phase 2   │  │ Phase 3   │
            │ Access to the report │  │ Writing files │  │ Index Update │
            └────┬─────┘  └────┬─────┘  └────┬─────┘
                 │             │             │
                 ▼             ▼             ▼
        ┌──────────────┐ ┌───────────┐ ┌──────────────┐
        │ system-      │ │ memory/   │ │ memory       │
        │ monitor      │ │ 2026-03-  │ │ index        │
        │ cron task    │ │ 31-system │ │ 7 files      │
        │              │ │ -monitor  │ │ 15 chunks    │
        │ ✅ status    │ │ .md       │ │              │
        │ ✅ summary   │ │           │ │              │
        └──────┬───────┘ └─────┬─────┘ └──────┬───────┘
               │               │              │
               └───────────────┴──────────────┘
                               │
                               ▼
                    ┌──────────────────┐
                    │  Phase 4: Send     │
                    │  ─────────────   │
                    │  Flight Books Alert       │
                    │  oc_27c4ff...    │
                    └──────────────────┘
                               │
                               ▼
                    ┌──────────────────┐
                    │ heartbeat-state  │
                    │ .json Status Update    │
                    │ ───────────────  │
                    │ lastRun: Timetamp   │
                    │ push.status:     │
                    │   delivered      │
                    └──────────────────┘
```

#### **Execute trigger**

| Configure Item   | Value                                       |
| -------- | ---------------------------------------- |
| Trigger Method | OpenClaw Heartbeat Poll                  |
| Implementation cycle | Hourly inspections (06:00-22:00)                |
| Trigger Command | `Read HEARTBEAT.md → Follow it strictly` |

#### **Example of time series for execution**

```
Timeline: 06:54
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
06:54:00  Heartbeat Trigger
06:54:02  Query system-monitor Status
06:54:04  Access to recent implementation records (07:18)
06:54:06  Confirmed. status=ok, delivered=true
06:54:08  Writing memory/2026-03-31-system-monitor.md
06:54:10  Implementation memory index
06:54:12  Access to statistics: 7 files, 15 chunks
06:54:15  Send the flyer's book collection.
06:54:18  Update heartbeat-state.json
06:54:20  Back HEARTBEAT_OK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total time-consuming: ~20sec
```

Detailed steps:

```
┌─────────────────────────────────────────────────────────────┐
│                    Heartbeat Implementation process                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│ Steps 1: Get the inspection report.                                         │
│ ─────────────────                                           │
│ 1.1 Query system-monitor Task Status                             │
│     └─▶ openclaw cron list                                  │
│                                                              │
│ 1.2 Access to recent implementation records                                         │
│     └─▶ openclaw cron runs --id <task-id> --limit 1         │
│                                                              │
│ 1.3 Logic of judgement                                                 │
│     ├─▶ IF status="ok" AND delivery="delivered"            │
│     │       → ✅ Tags"New report."                              │
│     │       → Ripping summary Contents                              │
│     │   ELSE                                                │
│     │       → ⚠️ Tags"The state is abnormal."                              │
│     └──────────────────────────────────────▶                 │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│ Steps 2: Writing Memory Files                                         │
│ ─────────────────                                           │
│ IF "New report.":                                               │
│   ├─▶ Open memory/YYYY-MM-DD-system-monitor.md              │
│   ├─▶ Append Format:                                              │
│   │     ---                                                  │
│   │     ## System Monitor Report | HH:MM                     │
│   │     [Original text of report]                                           │
│   │     ---                                                  │
│   └─▶ Update heartbeat-state.json                              │
│         └─▶ lastSystemMonitorRunAt = Current time stamp              │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│ Steps 3: Implementation Memory Index                                     │
│ ─────────────────                                           │
│ 3.1 Execute Index                                                 │
│     └─▶ openclaw memory index                               │
│                                                              │
│ 3.2 Access to statistics                                                 │
│     └─▶ openclaw status | grep Memory                       │
│         Output: │ Memory │ X files · Y chunks · ... │         │
│                                                              │
│ 3.3 Extracting numbers                                                 │
│     ├─▶ files = X                                           │
│     └─▶ chunks = Y                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│ Steps 4: Send notification                                             │
│ ─────────────────                                           │
│ 4.1 Build Message                                                 │
│     └─▶ Combine heart beat check reports by template                                │
│                                                              │
│ 4.2 Organisation                                                 │
│     └─▶ message(action=send, channel=feishu)                │
│         target: oc_27c4ff13cf4b31678942d227c126197a         │
│                                                              │
│ 4.3 Update Status                                                 │
│     └─▶ heartbeat-state.json                                │
│         ├─▶ push.status = "delivered"                       │
│         └─▶ push.timestamp = Current time stamp                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Process complete                                │
│              Back HEARTBEAT_OK (If there's nothing unusual about it.)                    │
└─────────────────────────────────────────────────────────────┘
```





#### **Heartbeat Configuration**

````
# HEARTBEAT.md - System to monitor heartbeats

## Implementation cycle
Implementation every hour (06:00-22:00)

---

## Implementation process

## Phase 1: Get inspection reports

###1.1 get system-monitor status
```bash
openclaw cron list
```

## # 1.2 Get the latest execution record
```bash
openclaw cron runs --id 6d53539d-91c2-4ebb-8290-087c3fa35746 --limit 1
```

##1.3 The logic of judgment
```
IF lastRunStatus == "ok" AND lastDeliveryStatus == "delivered":
    Tags"New report."
    Access summary Field content
ELSE:
    Tags"The state is abnormal."
```

---

## Phase 2: Writing memory files

IF "New report.":
    Add to `memory/YYYY-MM-DD-system-monitor.md`:

    ```
    ---
    ## System Monitor Report | HH:MM

    [Original text of report]

    ---
    ```

    Update `heartbeat-state.json`:
    - `lastSystemMonitorRunAt` = Current time stamp

---

## Phase 3: Execute the Memoory Index

```bash
# Execute Index
openclaw memory index

# Access to statistics
openclaw status | grep Memory
# Output:  ⁇ Memory  ⁇  5 files 12 cunks...  ⁇
```

Ripping numbers:
- `files` = Number of index files
- `chunks` = Number of data blocks

---

## Send notice

## Notify the target
- **Flying Books.**: `oc_27c4ff13cf4b31678942d227c126197a`

## Send Templates

💓 Heart rate check. | Normal | MM-DD HH:MM
━━━━━━━━━━━━━━━━━━━━━

📊 Summary of tasks
| Tasks | Status | Details |
|------|------|------|
| 1. system-monitor | ✅ Normal | New report. |
| 2. Record memory files | ✅ Completed | system-monitor.md Written |
| 3. memoryIndex | ✅ Completed | Synchronized |

🗄️ memory Statistics
| Item | Value |
|------|------|
| Index Files | 5One. |
| Data Block | 12One. |

⏰ Next time.: MM-DD HH:MM

---

## Status File

**Documentation**: `memory/heartbeat-state.json`

```json
{
  "lastRun": 1774888111,
  "lastSystemMonitorRunAt": 1774881315182,
  "checks": {
    "system-monitor": {
      "status": "ok",
      "lastCheck": 1774888111
    },
    "memory": {
      "status": "ok",
      "files": 5,
      "chunks": 12
    }
  }
}
```

---

## Critical configuration

- **system-monitor Tasks ID**: `6d53539d-91c2-4ebb-8290-087c3fa35746`
- **Check Fields**: `lastRunStatus`, `lastDeliveryStatus`
- **Status File**: `memory/heartbeat-state.json`


````



Modify`~/.openclaw/openclaw.json`, add`heartbeat`Fields

```
      "heartbeat": {
        "every": "1h",
        "target": "last",
        "activeHours": {
          "start": "06:00",
          "end": "22:00"
        },
        "model": "openrouter/stepfun/step-3.5-flash:free"
      },
```



Effects:

Trigger every hour.`heartbeat`Push it to Feishu.

```
💓 Heart rate check. | Normal | 23:28
━━━━━━━━━━━━━━━━━━━━━
✅ Tasks 1: Getting data
system-monitor: Run normal
Last Executed: 53A minute ago. | Status: ok | Send: Delivery
✅ Tasks 2: Record memory files
system-monitor.md: ⏭️ Skip (No new report)
heartbeat.md: ✅ Added (Keep History)
YYYY-MM-DD.md: ✅ Updated
✅ Tasks 3: memory Index Sync
Index Status: Synchronization normal
Total number of documents: 5 | Total number of blocks: 12
⏰ Next check.: 00:00 (Quiet Time)
```

## Summary

- We'll receive a detailed inspection report on time.
- He's got a heart attack report every hour.





# MultiAgent scene configuration

A flying book account binds multiple agents to their duties and angents to the flybooks, so that there are multiple digital employees with a separate dialogue box for each employee.`001HR` Example:

```
openclaw agents add 001HR --workspace /root/.openclaw/workspace-001HR

openclaw agents list
```

I'm not sure what I'm talking about.

Create a group chat, put`w-claw02`Pull in. Get the group talking id:`oc_50c1910e91ce8a7a988da1c36277e76f`

```
openclaw config set --json bindings '[
  {
    "agentId": "001HR",
    "match": {
      "channel": "feishu",
      "peer": {
        "kind": "group",
        "id": "oc_50c1910e91ce8a7a988da1c36277e76f"
      }
    }
  }
]'
```



But it's actually a group talk. It's a question of solving the group conversation every time.
No need for group chats@:

Modify`~/.openclaw/openclaw.json` Add`"requireMention": false`So we can talk directly to 001HR. 001HR has an independent workspace.

```
  "channels": {
    "feishu": {
      "enabled": true,
      "appId": "cli_a92d4e48c8fa9cb5",
      "appSecret": "YOUR_AUTH_TOKEN",
      "connectionMode": "websocket",
      "domain": "feishu",
      "groupPolicy": "open",
      "requireMention": false
    }
```





# Tips

### Flying Book Flow Output



```
  "channels": {
    "feishu": {
      // Fluid Output Configuration
      "streaming": true,  // ✅ Enable Flying Book Output
      "threadSession": true  // ✅ Topical Session Mode
    }
  }
}
```







### Log Printing Filter



Print too many logs after entering command

Solutions:

Yes.`~/.openclaw/openclaw.json`Add logging fields, hot changes:

```
{
  logging: {
    level: "info",
    consoleLevel: "warn",
    consoleStyle: "pretty"
  }
}
```
