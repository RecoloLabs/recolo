# Contributing to Recolo

You can help by reporting a reproducible bug, sharing a workflow, or improving the docs, examples, and skills in this repository. The Recolo CLI is proprietary. See the [license](./LICENSE.md) for how to use the repository materials.

## Questions and workflows

Use [Discussions](https://github.com/RecoloLabs/recolo/discussions) for setup questions and to share how you use Recolo. For a feature request, describe what you're trying to accomplish and where the current behavior gets in the way. [Feature request form](https://github.com/RecoloLabs/recolo/issues/new?template=feature_request.yml)

## Report a bug

Search [existing issues](https://github.com/RecoloLabs/recolo/issues) before filing a report. Run `recolo bug` to open a prefilled report, or use the [issue forms](https://github.com/RecoloLabs/recolo/issues/new/choose).

Include your OS and architecture, `recolo --version`, steps to reproduce the issue, and what you expected to happen. Attach reviewed `recolo check --details` output. If the CLI could not start, include the installer output or startup error. For capture problems, include the coding tool and its version.

Remove API keys, private names, local paths, and transcript content from anything you post. Report security findings privately. [Security policy](./SECURITY.md)

## Send a pull request

Pull requests for documentation, examples, and skills are welcome. Use supported commands and sample data, and show the reader how to verify the result. For a proposed change to installers or the release format, start with an issue so we can review the effect on existing installations.

Run the relevant checks and include the result in your pull request.

```bash
python3 -m unittest discover -s tests
bash -n install.sh
```
