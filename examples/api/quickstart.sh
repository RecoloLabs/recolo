#!/usr/bin/env bash
# Call the Recolo API directly, without the recolo CLI.
# Create a write-scoped key in the console. The example creates recall-worker
# and saves one long-term decision. Use a fresh example agent name if it exists.
set -euo pipefail

command -v curl >/dev/null || { printf 'curl is required\n' >&2; exit 1; }
command -v jq >/dev/null || { printf 'jq is required\n' >&2; exit 1; }

: "${RECOLO_API_URL:?set RECOLO_API_URL, e.g. https://api.recolo.sh}"
: "${RECOLO_API_KEY:?set RECOLO_API_KEY, a rec_... key}"

header=(-H "X-API-KEY: $RECOLO_API_KEY" -H "Content-Type: application/json")

# Verify the key and see what workspace it resolves to.
curl -fsS "${header[@]}" "$RECOLO_API_URL/v1/status" | jq

# Create an agent.
curl -fsS -X POST "${header[@]}" "$RECOLO_API_URL/v1/agents" -d '{
  "name": "recall-worker",
  "purpose": "Build delivery workers"
}' | jq

# Save the same decision used in the CLI walkthrough.
curl -fsS -X POST "${header[@]}" "$RECOLO_API_URL/v1/agents/recall-worker/remember" -d '{
  "note": "Keep retries outside the request handler.",
  "long_term": true,
  "section": "decisions",
  "origin": "owner"
}' | jq

# Search every file of every agent in the workspace.
curl -fsS --get "${header[@]}" --data-urlencode 'q=request handler' "$RECOLO_API_URL/v1/search" | jq
