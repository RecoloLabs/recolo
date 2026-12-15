#!/usr/bin/env bash
# Run with a write-scoped API key and an unused billing-service agent name.
set -euo pipefail

command -v curl >/dev/null || { printf 'curl is required\n' >&2; exit 1; }
command -v jq >/dev/null || { printf 'jq is required\n' >&2; exit 1; }

: "${RECOLO_API_KEY:?set RECOLO_API_KEY to a workspace key}"
api=https://api.recolo.sh
headers=(-H "X-API-KEY: $RECOLO_API_KEY" -H "Content-Type: application/json")

curl -fsS "${headers[@]}" "$api/v1/agents" -d '{
  "name": "billing-service",
  "purpose": "Maintain billing and charge retries"
}' | jq

curl -fsS "${headers[@]}" "$api/v1/agents/billing-service/memory" -d '{
  "text": "Keep billing-service free of new packages. Each one needs a security review.",
  "section": "decisions",
  "origin": "owner"
}' | jq

curl -fsS --get "${headers[@]}" \
  --data-urlencode 'q=billing-service packages' \
  --data-urlencode 'agent=billing-service' "$api/v1/search/memories" | jq
