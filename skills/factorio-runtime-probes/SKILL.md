---
name: factorio-runtime-probes
description: Use when writing or reviewing Factorio runtime test probes. Preflight version-specific LuaObject access, retain reproducible harnesses, and separate probe failures from mod failures.
license: MIT
compatibility: Factorio runtime documentation and an authorized isolated test installation; Python 3 for the documentation lookup example.
metadata:
  version: "1.1.0"
---

# Factorio runtime probes

Use for disposable test mods, scenario scripts and headless runtime assertions,
especially when a probe fails before it can measure the behavior under test.
This is not a mod-development tutorial or permission to access player saves,
download paid assets, change credentials, or weaken acceptance checks.

## Procedure

Before choosing scenarios, name the project-owned behavior and distinguish a
focused retry witness from final acceptance. Pack integration does not implicitly
authorize debugging or changing upstream gameplay. Read the
[pack acceptance boundary](references/pack-acceptance.md) when upstream mods,
patched diagnostic copies or seeded progression are involved.

1. **Identify the exact engine and inputs.** Record the executable version,
   enabled mod IDs/versions, startup settings and tested source revision or
   content hashes. Separate base/headless availability from Space Age content
   availability. Use an isolated config, mods directory and disposable save;
   never infer isolation from a new mods directory alone.
2. **Check the probe's API before running a matrix.** Read the matching engine's
   runtime documentation for every LuaObject member the probe will access.
   Verify the class, inherited members, method arguments, return values and
   entity-type restrictions. A name in prototype documentation is not proof
   that the same property exists on a runtime entity. A member on LuaEntity
   does not imply it is valid for every entity type. Do not treat LuaObjects
   like ordinary tables whose unknown fields necessarily return nil.
3. **Project documentation, not entire pages.** Prefer the version-matched
   `runtime-api.json` class/member entry and its parent chain. Extract the exact
   member's conditions and related types; use the HTML page when necessary.
   Avoid broad regular expressions over minified HTML followed by a line limit:
   one line may contain most of the page. See the [lookup example](references/api-preflight.md).
4. **Save a reusable harness before expanding it.** Keep probe source, invocation,
   parser tests and evidence outside paths removed by test cleanup. Parameterize
   engine/mod inputs and scenario selection rather than resending a large inline
   program on every retry. A handoff must identify the harness and input revision,
   not only paste a success summary. If repository tests are out of scope, retain
   the harness as an authorized task artifact instead of changing the project.
5. **Smoke-test the instrument first.** Create the actual entity type in one
   disposable scenario and exercise each measurement access. Check fixture
   parsing separately against saved representative output. A parser returning
   zero matches while the log visibly contains matches is a probe failure, not
   evidence that the game lacks those dependencies. Preserve unexpected errors;
   do not convert an exception into a successful zero/false measurement.
6. **Classify and repair failures narrowly.** Distinguish invalid LuaObject access,
   harness parsing/setup errors, missing real dependencies and product behavior
   failures. Patch the probe when it is wrong; do not change production behavior
   to satisfy a broken instrument. Re-run the failing witness after the patch,
   then stop for a diagnostic-only request. Run the required matrix only for
   authorized acceptance. List unrun checks. Record intervening changes
   so a necessary re-test is not mistaken for an unchanged retry loop.
7. **Verify behavior, not just structure.** Prototype properties can support a
   structural assertion but do not replace runtime evidence. For an electric
   transfer integration, separately test stopped transfer without power,
   transfer with power, and the required fluid/energy behavior. For an authorized compatibility
   matrix include the absent optional mod, supported default, explicit overrides
   and absent/renamed settings. Apply compatibility edits only after positively recognizing the
   supported mode; an unknown setting must not silently activate the integration.
8. **Separate evidence levels in the handoff.** Distinguish JSON/static checks,
   data-stage startup, a synthetic fixture, and a real upstream-mod runtime test.
   A mock using an upstream mod's name/version is still a mock. When archives are
   unavailable, report the exact missing input rather than certify compatibility.
   If later real-input tests supersede that blocker, link the new evidence and
   versions explicitly rather than rewriting the earlier result as real testing.

## Verification and failure handling

- Before launch, choose a fresh run ID, empty output location, expected scenario
  IDs and assertions, and a bounded deadline. Require a clean engine exit **and**
  exactly one explicit terminal pass per requested scenario for that run, after
  all expected assertions ran. Treat timeouts, missing/duplicate/stale results,
  or conflicting errors as failures of verification. Test the parser with each
  negative case. Never infer a pass from silence or the process exit code alone.
- Capture the full engine log in a durable file; return an exit code, relevant
  bounded failure excerpt, scenario ID and log locator. Preserve the engine's
  nonzero status even when a formatting or summary command succeeds afterward.
- Preserve the failed probe and input identity until the repair is verified.
  A reviewer may reuse its setup but must inspect the assertions and independently
  execute the required checks; reuse is not automatic approval.
- Treat a missing documentation member as a reason to inspect inheritance and
  the exact release, not to guess a replacement. A successful lookup proves only
  documented membership, not that an access works for the selected entity type.
- If a native run cannot be performed, state that limitation. Do not substitute
  synthetic output, broadly catch exceptions to force a pass, or edit the player's
  installation to make a disposable test work.

## Sources and validation boundary

The [source and lookup reference](references/api-preflight.md) records official
API documentation and the tested lookup scope. This package is independently
authored workflow guidance; it redistributes no game assets or private logs.
The workflow does not claim that every Factorio release exposes the same API.
