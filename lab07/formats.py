def csv_to_records(text: str) -> list[dict]:
    lines = text.strip().splitlines()

    if not lines:
        return []

    headers = [header.strip() for header in lines[0].split(",")]
    records = []

    for line in lines[1:]:
        if not line.strip():
            continue

        values = [value.strip() for value in line.split(",")]
        records.append(dict(zip(headers, values)))

    return records

def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_key = None

    for line in lines:
        line = line.split("#")[0].strip()

        if not line:
            continue

        if line.startswith("- "):
            if current_key is not None:
                value = line[2:].strip()
                settings[current_key].append(convert_value(value))
            continue

        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()

            if value == "":
                settings[key] = []
                current_key = key
            else:
                settings[key] = convert_value(value)
                current_key = None

    return settings

def convert_value(value: str):
    if value.lower() in ("true", "yes"):
        return True

    if value.lower() in ("false", "no"):
        return False

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value.replace(",", "."))
    except ValueError:
        pass

    return value

def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []

    for row in rows:
        row_key = row.get(key)
        additional = extra.get(row_key, {})

        merged = additional.copy()
        merged.update(row)

        result.append(merged)

    return result


_JSON_ESCAPES = {
    '"': '\\"',
    "\\": "\\\\",
    "\b": "\\b",
    "\f": "\\f",
    "\n": "\\n",
    "\r": "\\r",
    "\t": "\\t",
}

_JSON_SPECIAL_FLOATS = {
    "nan": "NaN",
    "inf": "Infinity",
    "-inf": "-Infinity",
}


def _quote_json_string(value: str) -> str:
    parts = ['"']

    for char in value:
        if char in _JSON_ESCAPES:
            parts.append(_JSON_ESCAPES[char])
        elif ord(char) < 32:
            parts.append(f"\\u{ord(char):04x}")
        else:
            parts.append(char)

    parts.append('"')
    return "".join(parts)


def _encode_json_scalar(value) -> str:
    if isinstance(value, str):
        return _quote_json_string(value)
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, int):
        return int.__repr__(value)
    if isinstance(value, float):
        number = float.__repr__(value)
        return _JSON_SPECIAL_FLOATS.get(number, number)

    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def _encode_json(value, depth: int, active_ids: set[int]) -> str:
    if not isinstance(value, (dict, list, tuple)):
        return _encode_json_scalar(value)

    container_id = id(value)
    if container_id in active_ids:
        raise ValueError("Circular reference detected")

    active_ids.add(container_id)
    try:
        if isinstance(value, dict):
            opening, closing = "{", "}"
            items = []
            for key, item in sorted(value.items()):
                if isinstance(key, str):
                    quoted_key = _quote_json_string(key)
                else:
                    quoted_key = _quote_json_string(_encode_json_scalar(key))
                encoded_item = _encode_json(item, depth + 1, active_ids)
                items.append(f"{quoted_key}: {encoded_item}")
        else:
            opening, closing = "[", "]"
            items = [_encode_json(item, depth + 1, active_ids) for item in value]
    finally:
        active_ids.remove(container_id)

    if not items:
        return opening + closing

    indent = "  " * depth
    item_indent = indent + "  "
    body = (",\n" + item_indent).join(items)
    return f"{opening}\n{item_indent}{body}\n{indent}{closing}"


def records_to_json(records: list[dict]) -> str:
    return _encode_json(records, 0, set())
