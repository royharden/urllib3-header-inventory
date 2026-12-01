"""Count synthetic headers without returning or logging their values."""

import json

from urllib3._collections import HTTPHeaderDict

INVALID_INPUT = '{"error":"INVALID_INPUT"}'
ALLOWED_NAMES = frozenset({"x-check", "accept"})


def _validated_headers(pairs: object) -> HTTPHeaderDict:
    """Validate the whole batch before creating the upstream container."""
    if type(pairs) is not list or len(pairs) > 20:
        raise ValueError("INVALID_INPUT")
    validated = []
    for pair in pairs:
        if type(pair) not in (list, tuple) or len(pair) != 2:
            raise ValueError("INVALID_INPUT")
        name, value = pair
        if type(name) is not str or type(value) is not str:
            raise ValueError("INVALID_INPUT")
        if not name.isascii() or not value.isascii():
            raise ValueError("INVALID_INPUT")
        if any(char in name or char in value for char in ("\r", "\n")):
            raise ValueError("INVALID_INPUT")
        if name.lower() not in ALLOWED_NAMES or len(value.encode("ascii")) > 64:
            raise ValueError("INVALID_INPUT")
        validated.append((name, value))
    headers = HTTPHeaderDict()
    for name, value in validated:
        headers.add(name, value)
    return headers


def inventory_json(pairs: object) -> str:
    """Return compact JSON; every rejected input has one fixed response.

    Call only with synthetic in-memory data. No file, network or logging API
    is used. Values remain in the local container only during this call.
    """
    try:
        headers = _validated_headers(pairs)
        result = [
            {"name": name, "count": len(headers.getlist(name))}
            for name in sorted(key.lower() for key in headers)
        ]
        return json.dumps({"headers": result}, separators=(",", ":"))
    except Exception:
        # Never expose exception text, a container repr, or chained exceptions.
        return INVALID_INPUT
