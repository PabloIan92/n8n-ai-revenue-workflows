# n8n AI & Revenue Automation Workflows: 12 Production Blueprints + 2 Free Starters

Stop debugging brittle n8n workflows that silently drop leads on HTTP 429s, duplicate webhooks, or LLM timeouts. This repository gives automation engineers, agencies, and DevOps teams **2 complete free n8n v1 starter workflows** right now, backed by an automated schema/OpSec validator and an optional **12-workflow production pack (`$39` one-time, MIT License)**.

- **Try Now (Interactive Catalog & ROI Calculator):** [https://pabloian92.github.io/n8n-ai-revenue-workflows/](https://pabloian92.github.io/n8n-ai-revenue-workflows/)
- **Get the Kit (All 12 Production Workflows, `$39` one-time):** [https://pablian.gumroad.com/l/zvzqmv](https://pablian.gumroad.com/l/zvzqmv)
- **Automated Verification:** 4/4 repository tests passing in `0.04s` + 12/12 workflow blueprints schema-validated

## Quickstart: Import 2 Complete Workflows Free in 2 Minutes

Clone the repo, run the local test suite, and import either complete workflow in [`free-workflows/`](./free-workflows/) via **Workflows -> Import from File**:

```bash
git clone https://github.com/PabloIan92/n8n-ai-revenue-workflows.git
cd n8n-ai-revenue-workflows
python3 -m unittest discover -s tests -v
```

Verified test output (`4/4` passing in `0.042s`):

```text
$ python3 -m unittest discover -s tests -v
test_paid_pack_all_12_valid_and_synced_when_present ... ok
test_readme_opsec_clean ... ok
test_storefront_html_csp_and_integrity ... ok
test_two_free_starter_workflows_valid ... ok
Ran 4 tests in 0.042s - OK
```

Sample schema validation output from the included `scripts/validate_workflows.py` gate:

```text
[PASS] 01_webhook_dlq_idempotency_shield.json (11 nodes) - Webhook DLQ & SHA-256 Idempotency Shield
[PASS] 06_rss_to_ai_rag_newsletter_engine.json (12 nodes) - RSS to AI RAG Newsletter & Content Engine
Summary: 12/12 PASS, 0 FAIL
```

### Included Free Starter Workflows (MIT License)

1. **[`free-workflows/01_webhook_dlq_idempotency_shield.json`](./free-workflows/01_webhook_dlq_idempotency_shield.json):** SHA-256 24-hour idempotency ring buffer (zero Redis needed), 3x downstream retry with backoff, Dead Letter Queue persistence, and Telegram failure alerts.
2. **[`free-workflows/06_rss_to_ai_rag_newsletter_engine.json`](./free-workflows/06_rss_to_ai_rag_newsletter_engine.json):** Multi-feed RSS/Atom aggregation via Apify, cross-run link deduplication, OpenAI / NVIDIA NIM / Ollama briefing synthesis (with deterministic no-LLM markdown fallback), and Dev.to + LinkedIn draft dispatch.

## Full 12-Workflow Catalog & Transparent Pricing

The 2 starter workflows are `$0` (free & open-source). Upgrading to the full **12-Workflow Pack (`$39` one-time, zero recurring fees)** saves ~15 to 25 engineering hours of retry, DLQ, and fallback wiring across four operational tracks:

| # | Workflow Blueprint | Category | Resilience Pattern | Pricing / Access |
| :--- | :--- | :--- | :--- | :--- |
| 01 | **Webhook DLQ & SHA-256 Idempotency Shield** | DevOps / Security | 24h SHA-256 dedupe + Retry x3 + DLQ | **FREE (`$0`)** (`free-workflows/`) |
| 02 | **Apify Shopify Price-Drop Monitor** | E-Commerce | Snapshot diff + Retry x3 + Error alert | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 03 | **Apify WooCommerce Competitor Catalog Tracker** | E-Commerce | SKU/stock/price diff + Retry x3 | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 04 | **Apify B2B Lead Enrichment & ICP CRM Pipeline** | Lead Gen | Domain filter + ICP 0-100 score + DLQ | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 05 | **PDF Invoice Table Extractor & Accounting Pipeline** | Lead Gen / Finance | SSRF URL guard + CSV/JSON normalizer | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 06 | **RSS to AI RAG Newsletter & Content Engine** | AI / RAG | Cross-run dedupe + No-LLM fallback | **FREE (`$0`)** (`free-workflows/`) |
| 07 | **LinkedIn Remote Job Radar & Daily Digest** | Lead Gen | Cookie-free Apify + skill scoring + dedupe | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 08 | **Supabase RLS & Schema Drift Security Watchdog** | DevOps / Security | Anon OpenAPI probe + PagerDuty/Slack | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 09 | **AI Support Ticket Triage & Confidence Router** | AI / RAG | >=0.75 confidence gate + keyword fallback | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 10 | **Gumroad Sale Onboarding & License Verification Flow** | Revenue Ops | Seller check + sale dedupe + license API | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 11 | **MikroTik & ISP Outage Watchdog (NOC Dedupe)** | DevOps / Security | 15-min cooldown + OPEN/RESOLVED state | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 12 | **Content Repurposer (Dev.to RSS -> LinkedIn + Comment)** | AI / RAG | Link-free body + first-comment splitter | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |

Every paid download (`N8N_AI_Revenue_12_Workflow_Pack_v1.zip`) also includes `SETUP_CHECKLIST.md`, `env.example` (`{{ $env.* }}`), and `scripts/validate_workflows.py`.

## Security, Privacy & Engineering Standards

- **Zero-Credentials & Zero Hardcoded Secrets:** Every workflow uses n8n environment expressions (`{{ $env.APIFY_TOKEN }}`, `{{ $env.TELEGRAM_BOT_TOKEN }}`) with zero embedded API keys.
- **SSRF Protection & Local-First Validation:** Workflow 05 enforces HTTPS-only SSRF URL validation, and `scripts/validate_workflows.py` runs completely offline with no data stored remotely.
- **LLM Agnostic & Fault-Tolerant:** Workflows `06`, `09`, and `12` work with any OpenAI-compatible `/chat/completions` endpoint (OpenAI, NVIDIA NIM, or self-hosted Ollama) and fall back cleanly to deterministic rules when an LLM times out.

## FAQ

### Does this work on both self-hosted n8n and n8n Cloud?
Yes. Every file is standard n8n v1 JSON with zero custom community nodes required. Import via **Workflows -> Import from File** and map your environment variables from `env.example`.

### Can agencies deploy these workflows across client accounts?
Yes. The MIT License covers unlimited personal, internal, and client deployments with no per-seat or recurring license fees.

### Do I have to pay for Apify to test the workflows?
Apify includes a free monthly credit tier (`$5/mo` on Apify's free plan) that covers testing all Apify-connected workflows (`$0.001` to `$0.01` per Pay-Per-Event run), and workflows `01`, `08`, `09`, `10`, `11`, and `12` run with zero Apify calls.

## License

MIT License. See [`LICENSE`](./LICENSE). Independent engineering templates (not affiliated with n8n GmbH, Apify, Supabase, or Gumroad).
