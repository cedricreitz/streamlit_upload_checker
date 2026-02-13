"""Provides functions to validate constraints defined in odc file"""

import polars as pl
import pandera.polars as pa
from pandera import Check


import pandera.polars as pa
from pandera import Check


def dcs_to_pandera_schema(contract: dict) -> pa.DataFrameSchema:
    fields = contract["schema"]["fields"]
    schema_fields = {}
    df_checks = []

    # --- field-level constraints ---
    for f in fields:
        name = f["name"]
        constraints = f.get("constraints", {})

        checks = []

        if "enum" in constraints:
            checks.append(Check.isin(constraints["enum"]))

        if "pattern" in constraints:
            checks.append(Check.str_matches(constraints["pattern"]))

        if "minimum" in constraints:
            checks.append(Check.ge(constraints["minimum"]))

        if "maximum" in constraints:
            checks.append(Check.le(constraints["maximum"]))

        schema_fields[name] = pa.Field(
            nullable=not constraints.get("required", False),
            unique=constraints.get("unique", False),
            checks=checks,
        )

    # schema-level constraints
    # multi-part pk uniqueness check
    schema_constraints = contract["schema"].get("constraints", {})
    for unique_cols in schema_constraints.get("unique", []):
        df_checks.append(composite_unique_check(unique_cols))

    return pa.DataFrameSchema(schema_fields, checks=df_checks)



def composite_unique_check(columns):
    def _check(df):
        return df.select(columns).n_unique() == df.height

    return Check(_check, name=f"unique_{'_'.join(columns)}")


def validate(df, contract):
    schema = dcs_to_pandera_schema(contract)
    return schema.validate(df)
