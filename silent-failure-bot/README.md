# Silent-Failure Diagnostic Bot (Shopify / e-commerce)

Prospects upload an order/product export. The bot audits it deterministically (duplicate keys, null spikes, mixed types/dates/units), writes a grounded executive brief with Gemini (metrics only, never rows), and queues it for **your approval** before any email goes out.

```
intake form -> n8n webhook -> suppression + rate limits -> FastAPI /audit -> /synthesize (Gemini)
            -> Postgres -> Slack approval page -> [you click Approve] -> report email -> CRM status
```

- Contracts: `docs/00-contracts.md`
- n8n import + node guide: `docs/n8n-setup.md`
- **On n8n Cloud** (blocks `$env`): `docs/n8n-cloud.md` and `n8n/silent-failure-pipeline.cloud.workflow.json`
- Deploy, smoke tests, failure drills: `docs/runbook.md`
- Pre-launch checklist: `docs/qa-checklist.md`

## Run the tests (no keys needed)

```bash
pip install -r backend/requirements-dev.txt
pytest -q            # 77 tests
```

## Run the API locally

```bash
cd backend && AUDIT_API_KEY=dev REDACTION_SECRET=dev IDEMPOTENCY_DB_PATH=/tmp/idem.sqlite uvicorn app.main:app --port 8000
python3 tests/fixtures.py /tmp/fx
curl -X POST localhost:8000/audit -H "X-API-Key: dev" -H "Idempotency-Key: demo-0001-aaa" -F "file=@/tmp/fx/dirty.csv;type=text/csv"
```

Without `GEMINI_API_KEY`, `/synthesize` returns the deterministic template (`meta.source = "fallback"`).
