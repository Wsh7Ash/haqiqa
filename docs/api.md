# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `POST /v1/investigations`
- `POST /v1/artifacts/import-fixture`
- `POST /v1/artifacts/{id}/extract-entities`
- `POST /v1/entities/{id}/validate`
- `POST /v1/claims`
- `POST /v1/claims/{id}/review`
- `POST /v1/export-packages`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
