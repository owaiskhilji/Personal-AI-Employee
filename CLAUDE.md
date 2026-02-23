# CLAUDE.md — Personal AI Employee (Digital FTE)

## Project Overview

This project builds an autonomous **Digital FTE (Full-Time Equivalent)** — an AI agent that manages personal and business tasks 24/7. It monitors Gmail, WhatsApp, and bank transactions, then reasons and acts using Claude Code as the brain and Obsidian as the memory/dashboard.

---

## Tech Stack

| Layer | Tool | Purpose |
|-------|------|---------|
| Brain | Claude Code | Reasoning engine |
| Memory / GUI | Obsidian (local Markdown) | Dashboard + long-term memory |
| Watchers | Python 3.13+ | Monitor Gmail, WhatsApp, filesystem |
| Actions | MCP Servers (Node.js v24+) | Send emails, browser automation |
| Web Automation | Playwright (Python) | WhatsApp Web, payment portals |
| Process Manager | PM2 | Keep watcher scripts alive 24/7 |
| ERP (Gold tier) | Odoo 19 Community | Accounting + invoicing |
| Version Control | GitHub Desktop | Vault + code versioning |

---

## Architecture

```
External Sources (Gmail / WhatsApp / Bank / Files)
        ↓
Perception Layer — Python Watcher Scripts
        ↓
Obsidian Vault — /Needs_Action/ folder (trigger point)
        ↓
Reasoning Layer — Claude Code
  (Read → Think → Plan → Request Approval or Act)
        ↓
Human-in-the-Loop — /Pending_Approval/ → /Approved/
        ↓
Action Layer — MCP Servers
  (Send Email / Browser Click / Social Post)
        ↓
Logging — /Logs/YYYY-MM-DD.json + Dashboard.md update
```

---

## Vault Folder Structure

```
AI_Employee_Vault/
├── CLAUDE.md                   ← you are here
├── Dashboard.md                ← real-time status
├── Company_Handbook.md         ← agent rules & behavior
├── Business_Goals.md           ← revenue targets, KPIs
│
├── Needs_Action/               ← watchers drop files here
├── Plans/                      ← claude creates PLAN_*.md here
├── In_Progress/                ← active task (claim-by-move)
├── Pending_Approval/           ← waiting for human sign-off
├── Approved/                   ← human approved → execute
├── Rejected/                   ← human rejected → log & skip
├── Done/                       ← completed tasks
│
├── Accounting/
│   └── Current_Month.md        ← bank transactions
├── Invoices/                   ← generated invoice files
├── Briefings/                  ← Monday CEO briefing reports
└── Logs/                       ← YYYY-MM-DD.json audit trail
```

---

## Key Components

### 1. Watcher Scripts (Python)

| Script | What it watches |
|--------|----------------|
| `gmail_watcher.py` | Unread important emails via Gmail API |
| `whatsapp_watcher.py` | Keyword messages via Playwright |
| `filesystem_watcher.py` | New files dropped in a folder |
| `finance_watcher.py` | Bank transactions via API or CSV |

Run all watchers via PM2:
```bash
pm2 start gmail_watcher.py --interpreter python3
pm2 start whatsapp_watcher.py --interpreter python3
pm2 save && pm2 startup
```

### 2. Orchestrator

```bash
python orchestrator.py
```

Master process that:
- Watches `/Needs_Action/` for new files
- Triggers Claude Code when files appear
- Watches `/Approved/` and fires MCP actions
- Manages scheduling (daily briefing at 8 AM, weekly CEO report)

### 3. Claude Code (Reasoning)

Claude is triggered by the orchestrator with a prompt pointing to the vault:

```bash
claude --cwd ./AI_Employee_Vault "Check /Needs_Action and process all pending items"
```

Claude reads files → creates plans → writes approval requests or acts directly.

### 4. MCP Servers (Actions)

Configured in `~/.config/claude-code/mcp.json`:

```json
{
  "servers": [
    {
      "name": "email",
      "command": "node",
      "args": ["/path/to/email-mcp/index.js"],
      "env": { "GMAIL_CREDENTIALS": "/path/to/credentials.json" }
    },
    {
      "name": "browser",
      "command": "npx",
      "args": ["@anthropic/browser-mcp"],
      "env": { "HEADLESS": "true" }
    }
  ]
}
```

### 5. Ralph Wiggum Loop (Persistence)

Keeps Claude working until a multi-step task is fully complete:

```bash
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

---

## Setup & Installation

```bash
# 1. Clone repo and enter project
git clone <your-repo>
cd personal-ai-employee

# 2. Python environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
pip install -r requirements.txt

# 3. Node dependencies
npm install

# 4. Install PM2 globally
npm install -g pm2

# 5. Copy and fill environment variables
cp .env.example .env
# Fill in: GMAIL_CLIENT_ID, GMAIL_CLIENT_SECRET, BANK_API_TOKEN etc.

# 6. Verify Claude Code
claude --version

# 7. Start watchers
pm2 start ecosystem.config.js
pm2 save && pm2 startup
```

---

## Environment Variables (.env)

```env
# Gmail
GMAIL_CLIENT_ID=your_client_id
GMAIL_CLIENT_SECRET=your_client_secret

# Banking
BANK_API_TOKEN=your_token

# WhatsApp
WHATSAPP_SESSION_PATH=/secure/path/session

# Safety
DRY_RUN=true          # set false only in production
MAX_EMAILS_PER_HOUR=10
MAX_PAYMENTS_PER_HOUR=3
```

---

## Hackathon Tiers

| Tier | What's built |
|------|-------------|
| 🥉 Bronze | Vault setup, 1 watcher, Claude reads/writes vault |
| 🥈 Silver | 2+ watchers, Email MCP, LinkedIn posting, HITL approval |
| 🥇 Gold | Odoo integration, CEO briefing, Ralph Wiggum loop |
| 💎 Platinum | Cloud VM deployment, Cloud+Local agent split, 24/7 always-on |

---

## Important Files

| File | Purpose |
|------|---------|
| `orchestrator.py` | Master process — ties everything together |
| `watchdog.py` | Monitors orchestrator health, auto-restarts |
| `base_watcher.py` | Base class all watchers inherit from |
| `retry_handler.py` | Exponential backoff for API failures |
| `audit_logic.py` | Subscription pattern matching for CEO briefing |
| `Company_Handbook.md` | Agent behavior rules |
| `Business_Goals.md` | Revenue targets and KPI thresholds |

---

## References

- Claude Code Docs: https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows
- MCP Introduction: https://modelcontextprotocol.io/introduction
- Agent Skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Ralph Wiggum Plugin: https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum
- Odoo API Docs: https://www.odoo.com/documentation/19.0/developer/reference/external_api.html
- 