import json
import os

os.makedirs("data/articles", exist_ok=True)
os.makedirs("data/tickets", exist_ok=True)

# ─────────────────────────────────────────
# ARTICLES — Pre-written, no LLM needed
# ─────────────────────────────────────────

articles = {
    "getting_started.md": """# Getting Started with CloudFlow v2.3

## Overview
CloudFlow is a SaaS workflow automation tool that helps teams automate repetitive tasks.

## Step-by-Step Instructions
1. Go to https://cloudflow.io and click Sign Up
2. Enter your email and create a password
3. Verify your email address
4. Log in and complete your profile
5. Click 'New Workflow' to create your first automation

## Common Issues
- **ERR_101**: Email not verified — check your spam folder
- **ERR_102**: Password too weak — use 8+ characters with symbols
- **ERR_103**: Account already exists — try logging in instead

## FAQ
**Q: Is there a free trial?**
A: Yes, 14-day free trial with full Pro features.

**Q: What browsers are supported?**
A: Chrome, Firefox, Edge, Safari (latest versions).

**Q: Can I import data from other tools?**
A: Yes, CloudFlow supports CSV import and Zapier integration.
""",

    "reset_password.md": """# Reset Password & Account Security in CloudFlow

## Overview
Manage your CloudFlow account credentials and security settings from the Account Settings page.

## Step-by-Step Instructions
1. Click your profile icon (top right)
2. Go to Settings > Security
3. Click 'Change Password'
4. Enter current password, then new password twice
5. Click Save — you will be logged out and must log in again

## Reset Forgotten Password
1. Go to cloudflow.io/login
2. Click 'Forgot Password'
3. Enter your email address
4. Check email for reset link (valid for 30 minutes)
5. Click link and set new password

## Common Issues
- **ERR_401**: Session expired — log in again
- **ERR_403**: Too many reset attempts — wait 15 minutes
- Reset email not arriving — check spam or try again in 5 minutes

## FAQ
**Q: How do I enable Two-Factor Authentication?**
A: Go to Settings > Security > Enable 2FA and scan the QR code.

**Q: My 2FA code is not working?**
A: Make sure your phone time is synced correctly.

**Q: Can I change my email address?**
A: Yes, go to Settings > Profile > Change Email.
""",

    "billing_and_plans.md": """# Billing & Plans in CloudFlow

## Overview
CloudFlow offers three plans: Free, Pro ($49/month), and Enterprise (custom pricing).

## Plans Comparison
- **Free**: 3 workflows, 100 runs/month
- **Pro**: Unlimited workflows, 10,000 runs/month — $49/month
- **Enterprise**: Unlimited everything, SLA, dedicated support

## Step-by-Step Instructions — Upgrade to Pro
1. Go to Settings > Billing
2. Click 'Upgrade to Pro'
3. Enter credit card details
4. Click 'Confirm Upgrade'
5. Pro features activate immediately

## How to Cancel
1. Go to Settings > Billing > Cancel Plan
2. Select reason and confirm
3. You keep Pro access until end of billing period

## Common Issues
- **ERR_PAYMENT_001**: Card declined — contact your bank
- **ERR_PAYMENT_002**: Billing address mismatch
- Double charge — contact support@cloudflow.io for immediate refund

## FAQ
**Q: Do you offer refunds?**
A: Yes, full refund within 7 days of charge.

**Q: Is there an annual discount?**
A: Yes, 20% off with annual billing ($39/month).

**Q: Can I get an invoice?**
A: Yes, all invoices are in Settings > Billing > Invoice History.
""",

    "api_keys.md": """# API Keys in CloudFlow v2.3

## Overview
API keys allow you to connect CloudFlow to external apps and services.

## Step-by-Step Instructions — Generate API Key
1. Go to Settings > API Keys
2. Click 'Generate New Key'
3. Give it a name (e.g., 'Production App')
4. Select permissions (Read, Write, or Admin)
5. Copy the key immediately — it will not be shown again

## Step-by-Step Instructions — Rotate API Key
1. Go to Settings > API Keys
2. Find the key you want to rotate
3. Click 'Rotate' — a new key is generated
4. Update your application with the new key within 24 hours
5. Old key expires after 24 hours

## Common Issues
- **ERR_401**: Invalid API key — regenerate and update your app
- **ERR_429**: Rate limit exceeded — max 1000 requests/hour on Pro
- **ERR_403**: Insufficient permissions — check key permission level
- v2.3 Breaking Change: Keys generated before v2.3 must be regenerated

## FAQ
**Q: How many API keys can I create?**
A: Up to 10 keys on Pro plan.

**Q: My API key stopped working after the v2.3 update?**
A: v2.3 introduced new key format — regenerate your key in Settings > API Keys.

**Q: Can I restrict a key to specific IP addresses?**
A: Yes, Enterprise plan supports IP whitelisting.
""",

    "export_data.md": """# Export Data from CloudFlow

## Overview
CloudFlow allows you to export all your data in CSV or JSON format at any time.

## Step-by-Step Instructions — Export Workflows
1. Go to Dashboard > Workflows
2. Click 'Export' button (top right)
3. Choose format: CSV or JSON
4. Select date range
5. Click 'Download' — file downloads immediately

## Step-by-Step Instructions — Bulk Export All Data
1. Go to Settings > Data & Privacy
2. Click 'Export All Data'
3. Choose format (JSON recommended)
4. Click 'Request Export'
5. You will receive an email with download link within 1 hour

## Common Issues
- Export email not received — check spam folder, allow up to 2 hours
- **ERR_EXPORT_001**: Export too large — split into smaller date ranges
- CSV opening incorrectly — open with Excel using UTF-8 encoding

## FAQ
**Q: How long are export download links valid?**
A: 24 hours — download immediately after receiving the email.

**Q: Can I schedule automatic exports?**
A: Yes, Pro plan supports weekly/monthly scheduled exports.

**Q: Is my exported data encrypted?**
A: Yes, all exports are AES-256 encrypted ZIP files.
"""
}

# Write articles
print("📝 Creating articles...")
for filename, content in articles.items():
    with open(f"data/articles/{filename}", "w", encoding="utf-8") as f:
        f.write(content)
    print(f"   ✅ {filename}")

# ─────────────────────────────────────────
# TICKETS — Pre-written JSON
# ─────────────────────────────────────────

tickets = [
    {
        "id": "TKT-001",
        "customer_question": "How do I export my data from CloudFlow?",
        "intent": "how_to",
        "resolution": "Guided customer to Dashboard > Workflows > Export. Customer successfully downloaded CSV.",
        "tags": ["export", "data", "csv"],
        "resolved_at": "2025-01-10T10:30:00Z"
    },
    {
        "id": "TKT-002",
        "customer_question": "How do I reset my password? I forgot it.",
        "intent": "how_to",
        "resolution": "Directed customer to cloudflow.io/login > Forgot Password. Reset email sent successfully.",
        "tags": ["password", "reset", "login"],
        "resolved_at": "2025-01-11T09:15:00Z"
    },
    {
        "id": "TKT-003",
        "customer_question": "How do I invite team members to my workspace?",
        "intent": "how_to",
        "resolution": "Guided to Settings > Team > Invite Members. Customer sent invites successfully.",
        "tags": ["team", "invite", "collaboration"],
        "resolved_at": "2025-01-12T14:20:00Z"
    },
    {
        "id": "TKT-004",
        "customer_question": "How do I connect CloudFlow to Slack?",
        "intent": "how_to",
        "resolution": "Directed to Settings > Integrations > Slack. Customer connected workspace successfully.",
        "tags": ["slack", "integration", "setup"],
        "resolved_at": "2025-01-13T11:45:00Z"
    },
    {
        "id": "TKT-005",
        "customer_question": "My API key stopped working after the v2.3 update. Getting ERR_401.",
        "intent": "bug",
        "resolution": "v2.3 requires new API key format. Guided customer to regenerate key in Settings > API Keys.",
        "tags": ["api", "v2.3", "ERR_401", "bug"],
        "resolved_at": "2025-01-14T16:00:00Z"
    },
    {
        "id": "TKT-006",
        "customer_question": "I keep getting ERR_429 when calling the API. My workflows are failing.",
        "intent": "bug",
        "resolution": "Customer exceeded 1000 req/hour rate limit on Pro plan. Advised to implement retry logic with backoff.",
        "tags": ["api", "rate-limit", "ERR_429"],
        "resolved_at": "2025-01-15T13:30:00Z"
    },
    {
        "id": "TKT-007",
        "customer_question": "My workflow automation stopped running. No error shown.",
        "intent": "bug",
        "resolution": "Found workflow was paused due to exceeded monthly run limit. Upgraded customer to Pro plan.",
        "tags": ["workflow", "automation", "limit"],
        "resolved_at": "2025-01-16T10:00:00Z"
    },
    {
        "id": "TKT-008",
        "customer_question": "I was charged twice this month. I need a refund immediately.",
        "intent": "billing",
        "resolution": "Confirmed duplicate charge due to payment retry. Issued full refund — will appear in 3-5 business days.",
        "tags": ["billing", "refund", "duplicate-charge"],
        "resolved_at": "2025-01-17T09:00:00Z"
    },
    {
        "id": "TKT-009",
        "customer_question": "How do I cancel my Pro subscription?",
        "intent": "billing",
        "resolution": "Guided to Settings > Billing > Cancel Plan. Customer cancelled and retains Pro until Feb 1.",
        "tags": ["billing", "cancel", "subscription"],
        "resolved_at": "2025-01-18T15:00:00Z"
    },
    {
        "id": "TKT-010",
        "customer_question": "I need an invoice for my company for the last 3 months.",
        "intent": "billing",
        "resolution": "Directed to Settings > Billing > Invoice History. Customer downloaded all 3 invoices.",
        "tags": ["billing", "invoice", "company"],
        "resolved_at": "2025-01-19T11:00:00Z"
    },
    {
        "id": "TKT-011",
        "customer_question": "This is absolutely unacceptable! My account has been locked for 3 days and nobody is helping me. I am losing business!",
        "intent": "complaint",
        "resolution": "ESCALATED TO HUMAN AGENT. Senior support unlocked account, found 2FA issue. Offered 1 month free as compensation.",
        "tags": ["complaint", "account-locked", "escalated", "urgent"],
        "resolved_at": "2025-01-20T08:00:00Z"
    },
    {
        "id": "TKT-012",
        "customer_question": "I have been billed 5 times for the same month! This is fraud! I want to speak to a manager RIGHT NOW!",
        "intent": "complaint",
        "resolution": "ESCALATED TO HUMAN AGENT. Billing team found payment gateway error. All duplicate charges refunded within 24 hours.",
        "tags": ["complaint", "billing", "escalated", "urgent", "fraud"],
        "resolved_at": "2025-01-21T10:00:00Z"
    },
    {
        "id": "TKT-013",
        "customer_question": "Your service has been down for 2 hours during our product launch. This is completely unacceptable!",
        "intent": "complaint",
        "resolution": "ESCALATED TO HUMAN AGENT. Incident team engaged. Service restored. Customer given 2 months free credit.",
        "tags": ["complaint", "downtime", "escalated", "urgent"],
        "resolved_at": "2025-01-22T14:00:00Z"
    },
    {
        "id": "TKT-014",
        "customer_question": "How do I generate an API key for my production app?",
        "intent": "how_to",
        "resolution": "Guided to Settings > API Keys > Generate New Key. Customer created key with Write permissions.",
        "tags": ["api", "setup", "production"],
        "resolved_at": "2025-01-23T09:30:00Z"
    },
    {
        "id": "TKT-015",
        "customer_question": "I upgraded to Pro but I am still seeing Free plan limits.",
        "intent": "billing",
        "resolution": "Found upgrade payment pending. Manually activated Pro plan. Customer confirmed limits removed.",
        "tags": ["billing", "upgrade", "pro", "limits"],
        "resolved_at": "2025-01-24T16:30:00Z"
    }
]

print("\n📝 Creating tickets.json...")
with open("data/tickets/tickets.json", "w", encoding="utf-8") as f:
    json.dump(tickets, f, indent=2, ensure_ascii=False)
print(f"   ✅ tickets.json with {len(tickets)} tickets!")

print("\n🎉 All data created instantly!")
print("📁 data/articles/ — 5 articles")
print("📁 data/tickets/  — 15 tickets")