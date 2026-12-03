# Arcus

[![CI](https://img.shields.io/badge/ci-passing-brightgreen)](https://ci.arcus.dev/arcus)
[![PyPI](https://img.shields.io/badge/pypi-2.6.0-blue)](https://pypi.org/project/arcus/)

Arcus is a compact toolkit for building batch data pipelines. It provides a
stage runner, a retry-aware scheduler, and thin adapters for Parquet files and
object storage.

## Installation

```bash
pip install arcus-pipeline==2.6.0
```

## Quick Start

```python
from arcus import Pipeline

pipeline = Pipeline.from_yaml("pipelines/nightly.yaml")
pipeline.run()
```

## Repository Layout

| Path | Contents |
| --- | --- |
| `src/arcus/` | Library source |
| `tests/` | Integration tests |
| `docs/` | Operator documentation |

### 📦 Release Highlights

#### 🚀 Features
- **ingest**: add incremental checkpoint resume
- **api-client**: expose typed pagination cursors
- **core**: add --dry-run flag to run command

#### 🐛 Fixes
- **scheduler**: prevent duplicate retries after worker restart
- **cli**: report exit code 2 for invalid config
- **scheduler**: cap retry budget per worker group

#### ⚡ Performance
- **io**: batch parquet reads in 64 MB chunks

Total: 7 changes

## Contributing

1. Create a topic branch from `main`.
2. Add tests for behaviour changes.
3. Open a pull request against `main`.

## License

Apache-2.0
