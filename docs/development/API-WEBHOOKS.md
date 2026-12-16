# Public API and Webhooks

## Endpoints (draft)
- GET /api/v1/assets
- GET /api/v1/reports/{id}
- POST /api/v1/webhooks

## Webhook events
- scan.completed
- drift.detected
- authorization.expired

## Next steps
1. Implement versioned REST views.
2. Add webhook delivery with signing.
3. Document authentication (token or mTLS).
