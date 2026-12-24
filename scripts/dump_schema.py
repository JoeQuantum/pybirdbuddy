"""Refresh the public schema and provenance without account credentials."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from urllib.request import Request, urlopen

from graphql import assert_valid_schema, build_client_schema, get_introspection_query

from birdbuddy.const import BB_URL

_FIXTURES = Path(__file__).resolve().parents[1] / "tests" / "fixtures"


def main() -> None:
    """Only replace the pinned fixture after validating a complete response."""
    query = get_introspection_query(
        specified_by_url=True,
        directive_is_repeatable=True,
        schema_description=True,
        input_value_deprecation=True,
    )
    request = Request(
        BB_URL,
        data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=30) as response:
        raw = response.read()
    payload = json.loads(raw)
    if payload.get("errors"):
        msg = "Introspection reported errors"
        raise ValueError(msg)
    data = payload["data"]
    schema = build_client_schema(data)
    assert_valid_schema(schema)
    roots = (schema.query_type, schema.mutation_type, schema.subscription_type)
    if not all(roots):
        msg = "Missing operation root in introspection"
        raise ValueError(msg)
    fixture = (json.dumps(data, indent=2) + "\n").encode()
    provenance = {
        "endpoint": BB_URL,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "authenticated": False,
        "request_type": "read-only GraphQL introspection",
        "type_count": len(data["__schema"]["types"]),
        "operation_counts": {root.name: len(root.fields) for root in roots if root},
        "sha256": sha256(fixture).hexdigest(),
        "source_response_sha256": sha256(raw).hexdigest(),
    }
    (_FIXTURES / "schema.json").write_bytes(fixture)
    (_FIXTURES / "schema-provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
