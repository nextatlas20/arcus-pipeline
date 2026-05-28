# Usage

Arcus pipelines are described by a YAML document with a `name` and a list of
`stages`. Run a pipeline with:

```bash
arcus run pipelines/nightly.yaml
```

## Stages

Each stage is a mapping with `name`, `kind`, and an optional `depends_on` list.
The scheduler resolves stages into waves and executes them in dependency order.
