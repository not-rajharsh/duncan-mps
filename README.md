# duncan-mps

**Guard your dependencies before they get in.**

Duncan is a Malicious Package Scanner (MPS) for PyPI. It is named after Duncan Idaho from *Dune*, who gave his life protecting Paul Atreides.

> 🚧 **Early development.** Duncan can download and unpack a package, but it **does not analyse code yet**. A successful run does not mean a package is safe.

## What works today

- Downloads a specific release from PyPI without installing it (source archive preferred)
- Verifies the file against the SHA-256 hash published by PyPI
- Extracts `.tar.gz`, `.zip` and `.whl` archives
- Rejects path escapes, links, more than 5,000 entries or over 200 MB unpacked

## Quick start

Requires Python 3.12 or newer.

```bash
git clone https://github.com/<your-username>/duncan-mps.git
cd duncan-mps
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
python -m pip install -e .
duncan requests 2.32.3
```

Files are saved to `downloads/` and unpacked into `extracted/<name>-<version>/`. Do not run or import anything from these folders.

| Exit code | Meaning |
|---|---|
| 0 | Downloaded and extracted |
| 1 | Not found, or the package could not be checked |
| 2 | Wrong arguments |

## Roadmap

- [x] Package lookup and verified download
- [x] Safe extraction
- [x] Command line interface
- [ ] Static analysis of package code
- [ ] Detection of new risky behaviour between versions
- [ ] Verdicts: allow, review or block
- [ ] GitHub Action
- [ ] Optional AI explanations

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Some tests call the real PyPI, so they need an internet connection.

## Use of AI

I am building Duncan as a learning project, with an AI assistant for guidance, code review and some code and documentation.

## Limitations

No scanner catches everything. Treat Duncan as one layer of defence.