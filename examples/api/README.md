# API quickstart

[`quickstart.sh`](./quickstart.sh) creates the sample agent `billing-service`, stores a dependency decision, and finds it with a memory search. It uses the same example as the [CLI quickstart](../../docs/getting-started.md).

Run it from this directory in a sample workspace where the agent name is available. You'll need Bash, curl, jq, and a write-scoped API key from the [Recolo console](https://docs.recolo.sh/settings/api-keys).

```bash
read -r -s -p "Recolo API key: " RECOLO_API_KEY
export RECOLO_API_KEY
printf '\n'
./quickstart.sh
```

The final response contains the decision in the search results. See the [API reference](https://docs.recolo.sh/api-reference/overview) for other endpoints.
