#!/usr/bin/env python3
"""Validate the curated catalog without fetching or executing plugin code."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "registry.json").read_text())
assert set(catalog) == {"schema_version", "plugins"}, "Unexpected catalog fields"
assert catalog["schema_version"] == 1
assert isinstance(catalog["plugins"], list) and len(catalog["plugins"]) <= 200
ids, repositories = set(), set()
for plugin in catalog["plugins"]:
    assert set(plugin) == {"id", "name", "description", "repository", "available"}
    assert re.fullmatch(r"[a-z0-9._-]{1,100}", plugin["id"])
    assert isinstance(plugin["name"], str) and 0 < len(plugin["name"].encode()) <= 100
    assert isinstance(plugin["description"], str) and len(plugin["description"].encode()) <= 1000
    assert isinstance(plugin["available"], bool)
    parsed = urlsplit(plugin["repository"])
    assert parsed.scheme == "https" and parsed.netloc == "github.com"
    assert not parsed.query and not parsed.fragment
    assert re.fullmatch(r"/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", parsed.path)
    repository = parsed.path.lower().removesuffix(".git")
    assert plugin["id"] not in ids and repository not in repositories, "Duplicate entry"
    ids.add(plugin["id"])
    repositories.add(repository)
print(f"Validated {len(ids)} official registry entries.")
