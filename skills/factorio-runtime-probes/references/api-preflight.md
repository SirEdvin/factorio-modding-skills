# API preflight and provenance

## Read one exact runtime member

Obtain the runtime documentation shipped with the engine under test, or a
matching release from the official documentation site. Record both
`application_version` (game release) and `api_version` (JSON schema version).
Do not confuse those version numbers. A moving `latest` URL is not a permanent
release pin.

From this package root, with `RUNTIME_API` set to the exact documentation file:

```sh
python3 scripts/lookup_member.py "$RUNTIME_API" LuaEntity name
python3 scripts/lookup_member.py "$RUNTIME_API" LuaEntity valid
python3 scripts/lookup_member.py "$RUNTIME_API" LuaInventory index --kind attribute
python3 scripts/lookup_member.py "$RUNTIME_API" LuaInventory index --kind operator
python3 scripts/lookup_member.py "$RUNTIME_API" LuaInventory length --kind operator
python3 scripts/lookup_member.py "$RUNTIME_API" LuaSurface create_entity --max-bytes 80000
```

The [lookup helper](../scripts/lookup_member.py) supports runtime JSON format 6,
walks the declared parent chain, and returns the complete selected member,
including any parameter/return/description fields. It performs no network or
engine operations. Its default 12,000-byte output budget fails explicitly rather
than truncating the contract; raise `--max-bytes` deliberately for a long entry.
Unknown classes/members, wrong stage/schema and inheritance cycles fail nonzero.
It is not a full JSON-schema validator and loads the document in memory.

By default only attributes and methods are searched, nearest class first.
Select `--kind method`, `--kind attribute` or `--kind operator` explicitly for
ambiguous names. On [LuaInventory](https://lua-api.factorio.com/2.1.25/classes/LuaInventory.html),
`index` as an attribute identifies the inventory; the operator accesses a slot.
The last example deliberately raises the UTF-8 budget for a large contract;
store it locally and inspect selected fields. The budget includes the newline.

Inspect the returned description, parameter types, optionality, restrictions and
referenced concepts before using the member. Documentation membership is not
proof of applicability to a particular entity type. If the member is absent,
check release identity and the desired runtime/prototype distinction before
changing the probe. Do not copy a replacement solely because its name is similar.

Run the synthetic helper tests from the package root:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

The [test fixtures](../scripts/test_lookup_member.py) exercise lookup/inheritance,
missing names, wrong schema/stage, cycles and UTF-8 output budgets. They are
invented documentation fixtures, not a simulation of Factorio gameplay.

## Versioned observation and limits

The lookup example was exercised against the Factorio **2.1.25** runtime JSON,
format **6**. In that document both `LuaEntity.name` and `LuaEntity.valid`
are declared directly; parent traversal is covered separately by synthetic
fixtures. This is a documentation-lookup check, not an engine behavior test.
Neither the package validator nor the helper tests certify an arbitrary mod,
probe, save or third-party integration. Re-check the installed engine's docs on
version changes, and separately smoke-test native accesses in the disposable
scenario described in the main workflow.

## Authoritative sources

- [Factorio Runtime JSON Format](https://lua-api.factorio.com/latest/auxiliary/json-docs-runtime.html): document metadata, classes, attributes, methods and parent relationships.
- [Factorio runtime JSON](https://lua-api.factorio.com/latest/runtime-api.json): machine-readable source; select the matching engine release rather than assuming latest.
- [LuaEntity](https://lua-api.factorio.com/latest/classes/LuaEntity.html): runtime entity contract and member-specific restrictions.
- [Data lifecycle](https://lua-api.factorio.com/latest/auxiliary/data-lifecycle.html): distinction between settings/prototype/runtime stages.

The local documentation used for the lookup identifies release 2.1.25. The
live `latest/runtime-api.json` subsequently returned 2.1.26 (still format 6),
illustrating why the links are discovery URLs, not immutable evidence for the
installed release. This package was independently
written from API contracts and generalized testing failures. No upstream prose,
private transcripts, local skill copies, game assets or mod source are imported.
