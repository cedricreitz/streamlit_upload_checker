"""These functions provide options to add dynamic runtime checks to the static data contract file."""


def add_runtime_enum_constraint(contract: dict, column: str, value: str):
    for field in contract["schema"]["fields"]:
        if field["name"] == column:
            field.setdefault("constraints", {})
            field["constraints"]["enum"] = [value]
            return
    raise ValueError(f"Column '{column}' not found in contract")
