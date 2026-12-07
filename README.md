# n8n AI & Revenue Automation Workflows (12-Blueprint Pack + 2 Free Starters)

Production-structured **n8n v1** workflow JSON blueprints for webhook reliability, B2B lead enrichment, e-commerce competitor price tracking, AI/RAG newsletters, ticket triage, and DevOps/security watchdogs.

- **Interactive Visual Catalog & ROI Calculator:** [https://pabloian92.github.io/n8n-ai-revenue-workflows/](https://pabloian92.github.io/n8n-ai-revenue-workflows/)
- **Unlock All 12 Production Workflows ($39 one-time, MIT License):** [https://pablian.gumroad.com/l/zvzqmv](https://pablian.gumroad.com/l/zvzqmv)

---

## Try 2 Complete Workflows Free Right Now

Both starter workflows in [`free-workflows/`](./free-workflows/) are complete, unmodified n8n v1 JSON files you can import directly via **Workflows -> Import from File**:

1. **[`free-workflows/01_webhook_dlq_idempotency_shield.json`](./free-workflows/01_webhook_dlq_idempotency_shield.json)** — SHA-256 24-hour idempotency ring buffer (zero Redis needed), 3x downstream retry with backoff, Dead Letter Queue persistence, and Telegram failure alerts.
2. **[`free-workflows/06_rss_to_ai_rag_newsletter_engine.json`](./free-workflows/06_rss_to_ai_rag_newsletter_engine.json)** — Multi-feed RSS/Atom aggregation via Apify, cross-run link deduplication, OpenAI / NVIDIA NIM / Ollama briefing synthesis (with deterministic no-LLM markdown fallback), and Dev.to + LinkedIn draft dispatch.

---

## Full 12-Workflow Catalog

| # | Workflow | Category | Resilience Pattern | Availability |
|---|---|---|---|---|
| 01 | **Webhook DLQ & SHA-256 Idempotency Shield** | DevOps / Security | 24h SHA-256 dedupe + Retry x3 + DLQ | **FREE** (`free-workflows/`) |
| 02 | **Apify Shopify Price-Drop Monitor** | E-Commerce | Snapshot diff + Retry x3 + Error alert | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 03 | **Apify WooCommerce Competitor Catalog Tracker** | E-Commerce | SKU/stock/price diff + Retry x3 | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 04 | **Apify B2B Lead Enrichment & ICP CRM Pipeline** | Lead Gen | Domain filter + ICP 0–100 score + DLQ | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 05 | **PDF Invoice Table Extractor & Accounting Pipeline** | Lead Gen | SSRF URL guard + CSV/JSON normalizer | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 06 | **RSS to AI RAG Newsletter & Content Engine** | AI / RAG | Cross-run dedupe + No-LLM fallback | **FREE** (`free-workflows/`) |
| 07 | **LinkedIn Remote Job Radar & Daily Digest** | Lead Gen | Cookie-free Apify + skill scoring + dedupe | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 08 | **Supabase RLS & Schema Drift Security Watchdog** | DevOps / Security | Anon OpenAPI probe + PagerDuty/Slack | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 09 | **AI Support Ticket Triage & Confidence Router** | AI / RAG | >=0.75 confidence gate + keyword fallback | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 10 | **Gumroad Sale Onboarding & License Verification Flow** | DevOps / Security | Seller check + sale dedupe + license API | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 11 | **MikroTik & ISP Outage Watchdog (NOC Dedupe)** | DevOps / Security | 15-min cooldown + OPEN/RESOLVED state | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |
| 12 | **Content Repurposer (Dev.to RSS -> LinkedIn + Comment)** | AI / RAG | Link-free body + first-comment splitter | [Full 12-Pack ($39)](https://pablian.gumroad.com/l/zvzqmv) |

Every paid bundle download (`N8N_AI_Revenue_12_Workflow_Pack_v1.zip`) also includes:
- `SETUP_CHECKLIST.md` — production verification checklist per category
- `env.example` — complete environment variable template (`{{ $env.* }}`)
- `scripts/validate_workflows.py` — automated n8n v1 schema, node-graph, and OpSec validator

---

## Engineering Standards

- **Zero Hardcoded Secrets:** All credentials use n8n environment expressions (`{{ $env.APIFY_TOKEN }}`, `{{ $env.TELEGRAM_BOT_TOKEN }}`, etc.).
- **LLM Agnostic:** Workflows `06`, `09`, and `12` target any OpenAI-compatible `/chat/completions` endpoint (OpenAI, NVIDIA NIM, or self-hosted Ollama) and degrade cleanly to deterministic fallbacks on API errors.
- **Automated Verification:** Run the test suite locally:
  ```bash
  python3 -m unittest discover -s tests -v
  ```

## License

MIT License — see [`LICENSE`](./LICENSE). Independent engineering templates (not affiliated with n8n GmbH, Apify, Supabase, or Gumroad).
