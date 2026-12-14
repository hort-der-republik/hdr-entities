import json
import os

from config import JSON_FOLDER


def replace_linked_field(source_data: dict, seed_file: str, field_name: str) -> dict:
    """
    Replace linked field references with full data from seed file.

    Args:
        source_data: The main data dictionary to modify
        seed_file: Path to the JSON file containing the linked data
        field_name: Name of the linked field

    Returns:
        Modified source_data with linked fields replaced
    """
    with open(seed_file, "r") as f:
        seed_data = json.load(f)

    for key, value in source_data.items():
        if field_name not in value:
            continue

        old_values = value[field_name]
        new_values = []
        for x in old_values:
            new_values.append(seed_data[f"{x['id']}"])
        value[field_name] = new_values

    return source_data


def link_tables(source_name: str, links: list[tuple[str, str]]) -> None:
    source_file = os.path.join(JSON_FOLDER, source_name)
    with open(source_file, "r") as f:
        source_data = json.load(f)

    for seed_name, field_name in links:
        seed_file = os.path.join(JSON_FOLDER, seed_name)
        source_data = replace_linked_field(source_data, seed_file, field_name)

    with open(source_file, "w") as f:
        json.dump(source_data, f, ensure_ascii=False, indent=4)


# ! Order is important !
link_tables(
    "sub_dossiers.json",
    [
        ("sub_dossier_provenances.json", "sub_dossier_provenance"),
    ],
)
link_tables(
    "carriers.json",
    [
        ("sub_dossiers.json", "sub_dossier"),
    ],
)
link_tables(
    "facs.json",
    [
        # ("sub_dossiers.json", "sub_dossier"),
        ("carriers.json", "carrier"),
        ("carrier_classes.json", "carrier_class"),
        ("works.json", "work"),
    ],
)
