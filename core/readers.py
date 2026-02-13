"""These functions provide abstraction so polars reader functions can be called using only parameters"""

import polars as pl

READERS = {
    "csv": pl.read_csv,
    "parquet": pl.read_parquet,
    "json": pl.read_json,
    "xls": pl.read_excel,
    "xlsx": pl.read_excel,
    "excel": pl.read_excel,
}


def read_any(file, format: str, **kwargs):
    format = format.lower()

    try:
        reader = READERS[format]
    except KeyError:
        raise ValueError(f"Unsupported format: {format}")

    return reader(file, **kwargs)


def read_auto(file, format: str, **kwargs):
    if format.lower() == "csv":
        kwargs.setdefault("infer_schema", False)

    return read_any(file, format, **kwargs)


def read_from_contract(file, contract: dict):
    fmt = contract.get("format", {})
    ftype = fmt.get("type", "csv").lower()

    kwargs = {}

    # make sure to map DCS standards to polars reader params so they can be easily passed throug
    if ftype == "csv":
        kwargs["separator"] = fmt.get("delimiter", ",")
        kwargs["has_header"] = fmt.get("header", True)
        kwargs["encoding"] = fmt.get("encoding", "utf8")

    if ftype in ("xls", "xlsx", "excel"):
        kwargs["sheet_name"] = fmt.get("sheet", None)

    return read_auto(file, ftype, **kwargs)
