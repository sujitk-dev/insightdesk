# API Keys in CloudFlow v2.3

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
