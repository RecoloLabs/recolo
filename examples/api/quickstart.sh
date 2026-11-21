#!/usr/bin/env bash
# Call the Recolo API directly — for machines without the recolo CLI.
# Every request needs an API key in X-API-KEY; issue one in the console or via
# POST /v1/workspaces/me/keys. See https://recolo.sh/docs for the full reference.
set -euo pipefail

: "${RECOLO_API_URL:?set RECOLO_API_URL, e.g. https://api.recolo.sh}"
: "${RECOLO_API_KEY:?set RECOLO_API_KEY, a rec_... key}"

header=(-H "X-API-KEY: $RECOLO_API_KEY" -H "Content-Type: application/json")

# Verify the key and see what workspace it resolves to.
curl -fsS "${header[@]}" "$RECOLO_API_URL/v1/status" | jq

# Create an agent.
curl -fsS -X POST "${header[@]}" "$RECOLO_API_URL/v1/agents" -d '{
  "name": "soc-analyst",
  "purpose": "Triage alerts",
  "team": "detection"
}' | jq

# Write one memory line into the agent's day log.
curl -fsS -X POST "${header[@]}" "$RECOLO_API_URL/v1/agents/soc-analyst/remember" -d '{
  "note": "Escalated the ticket to platform",
  "section": "todo",
  "origin": "owner"
}' | jq

# Search every file of every agent in the workspace.
curl -fsS "${header[@]}" "$RECOLO_API_URL/v1/search?q=playbook" | jq
