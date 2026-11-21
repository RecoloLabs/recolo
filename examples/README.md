# Examples

Starting points, not generated config. Adjust before use; every file here is safe to read in full.

| Directory | What it shows |
| --- | --- |
| [`capture/`](./capture/) | The hooks `recolo claude` writes into Claude Code's `settings.json` to forward a session |
| [`api/`](./api/) | Shell scripts that call the Recolo API directly, for machines without the CLI |
| [`config/`](./config/) | The config file shape for `~/.recolo/config.yaml` and `~/.recolo/.recolo.yaml` |
| [`ci/`](./ci/) | A GitHub Actions workflow that reads agents from CI |

The API reference with every endpoint, field, and limit lives at [recolo.sh/docs](https://recolo.sh/docs). Anything the CLI can do is also available over plain HTTP with an `X-API-KEY` header.
