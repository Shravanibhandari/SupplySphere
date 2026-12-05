# Assessment coverage (not completion certification)
1. Partial frontend: core records and workflow; missing dedicated warehouse/supplier portal/dispatch dashboards.
2. Partial APIs: suppliers, purchase, receipt, inventory, BOM read, orders, reservations, quality release, dispatch.
3. Partial database: stock, ledger, BOM, batches; missing warehouse/bin, BOM versions, unit conversions and raw lot tracking.
4. Partial RBAC: demo shared password, JWT roles; missing resource scope, refresh/revocation, approval limits and adjustment audit.
5. Partial MRP: fixed reorder threshold; missing demand forecast, capacity and BOM-driven planning.
6. Not implemented: separate operations analytics.
7. Partial workflow: transactional reservation, consumption, quality hold and dispatch; no measured inspection.
8. Not implemented: external sandbox, barcode, CSV/EDI.
9. Partial Docker stack: five services, DB health check; Redis unused, no workers or analytics service.
10. Git instructions only; configure branch protection and reviews in your repository.
11. CI workflow included; execution not verified, no deployment/security scan.
12. Basic workflow and Python tests included; concurrency, duplicate receipt and conversion tests still needed.
13. API documentation incomplete; FastAPI automatic OpenAPI only.
14. Not deployed; local ports bound to loopback. HTTPS, backups, monitoring and restore evidence required.
15. Basic invalid transition/shortage handling; full incident drills and evidence required.
