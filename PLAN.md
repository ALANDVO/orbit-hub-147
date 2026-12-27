# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

txguard-health-check

## Roadmap

### txguard-health-check — TxGuard Health Check Endpoint

Status: done

Acceptance:
- GET /health returns 200 with JSON { "status": "ok" }
- GET /txguard/status returns 200 with basic TxGuard integration status

Implementation: `app/api.py: FastAPI app with health and status endpoints`

Tests: `tests/test_health.py: pytest tests basic endpoints`

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
