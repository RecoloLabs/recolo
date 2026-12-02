# Contributing to Recolo

Help other developers get a useful first result. Reproducible bugs, missing workflows, documentation fixes, and small examples are welcome here.

This repository contains the CLI's documentation, installers, release notes, examples, skills, and issue tracker. The product source is not published. The [license](./LICENSE.md) describes the applicable terms.

## Report a bug

Search [existing issues](https://github.com/RecoloLabs/recolo/issues) first, then use the [bug report form](https://github.com/RecoloLabs/recolo/issues/new/choose). Include:

- Your `recolo --version` output and operating system/architecture.
- The command and the smallest steps that reproduce the problem.
- What you expected and what happened.
- Reviewed `recolo doctor` output. Capture issues also need the coding tool and its version.

Remove API keys, private workspace names, prompts, and transcript content. Security findings belong in [private reporting](./SECURITY.md).

## Suggest a workflow

Describe the task you are trying to finish and where the current CLI gets in the way. A concrete command example helps. Use the feature request form so related requests stay together.

## Improve docs or examples

Keep changes focused. Use supported commands, explicit prerequisites, and example names. A useful example states what it reads or changes and how to check the result. Do not include credentials or real captured sessions.

Please open an issue before proposing a broad installer or release-format change. Existing installs depend on stable archive names. Product-source changes and license changes are outside this repository's contribution scope.

For local checks:

```bash
python3 -m unittest discover -s tests
python3 scripts/release.py notes --version 0.1.0
bash -n install.sh
```

The first check covers public release and documentation contracts. CI also parses Windows installation and YAML files. Release availability changes only after verified assets are published.
