# Security and integration plan

## Before connecting providers
- Create dedicated credentials per integration and store them as Railway environment variables.
- Never commit API keys, OAuth refresh tokens, passwords, webhook secrets, or database URLs.
- Log actor, action, timestamp, approval, and provider result for every consequential operation.
- Apply least-privilege roles. Samuel's account must not have founder-level finance or admin permissions.

## Supabase
Do not connect to the existing AVEN Supabase project in this milestone. When approved, use a dedicated read-only credential limited to specific reporting views/tables. No service-role key, writes, DDL, migrations, seeds, or changes to live data.

## WhatsApp
Use Meta's official WhatsApp Cloud API. App/API coexistence depends on Meta account and number eligibility. Keep personal WhatsApp separate. Do not use unofficial WhatsApp Web automation. Sending remains disabled until onboarding, template/consent checks, and owner approval are implemented.

## Email and AI providers
Gmail OAuth and OpenAI/Anthropic API credentials are not configured. Add explicit scopes, secret storage, spend limits, and audit logs before enabling.

## Approval policy
Require owner approval for customer-facing sends, supplier purchases, unusual pricing, legal commitments, contracts, bank transfers, loans, payment-detail changes, and deletion of financial records. Routine research, internal calculations, and drafts may be automated after testing.
