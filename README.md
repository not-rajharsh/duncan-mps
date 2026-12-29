# duncan-mps

**Guard your dependencies before they get in.**

In *Dune*, Duncan Idaho gives his life protecting Paul Atreides. **duncan-mps** (Malicious Package Scanner) takes its name from him and stands guard between your project and the code you're about to trust.

A single poisoned update can steal your API keys, tokens, and passwords. Duncan is being built to inspect PyPI packages without installing or running them, and to answer one question: *what changed, and should you worry?*

## Planned Features

- Static analysis of package code and metadata
- Version-to-version detection of new risky behaviour
- Clear verdicts: `allow`, `review`, or `block`
- GitHub Action to stop risky dependencies in pull requests
- Optional AI explanations of flagged code

> [!NOTE]
> 🚧 In active development. No scanner catches everything, so treat Duncan as one layer of defence.
