"""Parquet and object storage adapters."""

from __future__ import annotations

from typing import Iterator

BATCH_ROWS = 4096


def iter_batches(path: str, batch_rows: int = BATCH_ROWS) -> Iterator[object]:
    """Yield row groups from a Parquet file."""
    import pyarrow.parquet as pq

    parquet_file = pq.ParquetFile(path)
    for batch in parquet_file.iter_batches(batch_size=batch_rows):
        yield batch
