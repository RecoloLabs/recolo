# API quickstart

[`quickstart.sh`](./quickstart.sh) verifies a key, creates the example agent `recall-worker`, saves the walkthrough's retry decision, and finds it through workspace search. It needs Bash, curl, jq, and a write-scoped API key. It writes to your workspace; use an unused example agent name.

```bash
export RECOLO_API_URL=https://api.recolo.sh
read -r -s -p "Recolo API key: " RECOLO_API_KEY
export RECOLO_API_KEY
printf '\n'
./quickstart.sh
```

First [sign up and create a key](../../docs/getting-started.md#create-an-account-and-api-key). Keys are scoped: `read` for GETs, `capture` for session writes, `write` for everything. Send the key in `X-API-KEY`, never in a URL. Full reference: [recolo.sh/docs](https://recolo.sh/docs).
