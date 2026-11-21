# API quickstart

[`quickstart.sh`](./quickstart.sh) — four curl calls that verify a key, create an agent, write one memory line, and search the workspace. The CLI wraps these; anything it does is reachable without it.

```bash
export RECOLO_API_URL=https://api.recolo.sh
export RECOLO_API_KEY=rec_...
./quickstart.sh
```

Keys are scoped: `read` for GETs, `capture` for session writes, `write` for everything. Send the key in `X-API-KEY`, never in a URL. Full reference: [recolo.sh/docs](https://recolo.sh/docs).
