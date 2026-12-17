# Pack-owned acceptance and dependency provenance

Use this boundary when a runtime probe combines a pack's integration with other
mods. This is a verification policy, not a claim about a particular mod's API or
permission to change dependencies.

## Choose the contract before the scenario

- Name the behavior the project owns: for example, a recipe change, unlock path,
  research trigger or compatibility hook. State the observable assertion and
  which dependency versions/configurations are required to exercise it.
- Separate that assertion from a dependency's own gameplay. An unlock check does
  not automatically require re-certifying an upstream vehicle or satellite system.
  If the explicit acceptance contract requires that behavior, retain the requirement
  or obtain an authorized scope decision; do not silently narrow it to save time.
- Assign cross-lane combinations to the integration owner while retaining each
  lane's own runtime acceptance. A focused failing witness diagnoses a repair;
  it does not replace the required final matrix.

## Preserve the distinction between diagnostics and acceptance

1. Stage the supported, unmodified dependency inputs. Record archive content
   hashes, versions, enabled-mod set, settings, engine and project/harness revision.
   For directory mods, record a reproducible file-content manifest or equivalent
   immutable identity. A matching filename, declared version or symlink destination
   alone does not establish unchanged contents; resolve the actual input and compare
   it against the recorded source identity. Preserve that identity with the result.
2. If a dependency prevents startup or the required scenario, retain the exact
   failure, failing phase and inputs. Identify whether the instrument itself is
   invalid before attributing the failure to the dependency. Report an external
   blocker when it cannot be fixed within the authorized project scope.
3. Do not patch dependency copies just to get a green acceptance result. If separate
   authorization permits a diagnostic patch, isolate and label the modified copy,
   retain its diff and before/after hashes, and mark every dependent result
   **diagnostic only**. Never reuse that run's mods directory as though it contained
   the original dependencies. A genuine upstream fix or an authorized project-owned
   compatibility hook is a new candidate requiring the relevant checks again.
4. After changing project code, harness setup, dependency bytes or configuration,
   identify the new candidate. Re-run the smallest faithful failing witness, then
   the required matrix only when authorized. For a diagnostic, report pending
   coverage and stop. Reuse earlier results only when their
   tested inputs and assertions remain applicable; say exactly what was reused.
   A passing sibling lane does not retroactively validate another lane's old runs.

## Keep setup shortcuts visible

A seeded player, prebuilt surface, supplied items or forced research state can be a
useful test fixture. Record each shortcut and the assertion it bypasses. A fixture
that directly grants a prerequisite can test downstream behavior, but cannot prove
that the prerequisite is reachable through ordinary play. Distinguish:

| Evidence | What it can establish |
| --- | --- |
| Static/data-stage checks | Declared structure and load compatibility for recorded inputs. |
| Synthetic runtime seam | The asserted integration behavior under the stated setup. |
| Progression scenario | The exercised player path, with every bypass stated. |
| Patched dependency experiment | A diagnostic hypothesis, not compatibility with the original input. |

Do not invent a fresh-playthrough obligation when the contract only requires a
runtime seam. Conversely, do not rename a seeded seam a fresh progression test.

## Handoff checklist

Record the exact candidate, dependency identities and modifications (including
explicitly none), settings, harness revision, scenario/setup shortcuts, assertions,
exit status, durable log/result locators and evidence level. List remaining
acceptance gaps and the owner/decision needed to resolve them. Keep superseded
failures and patched experiments identifiable rather than rewriting them as passes.

A reviewer should be able to answer: **Which input actually ran, which behavior
was observed, and which claim remains untested?** If the record cannot answer,
report the limitation instead of accepting a summary or reused success count.

## Review cases and limits

Use these synthetic cases to review the policy; they are not Factorio executions:

- Identical mod names/versions but different archive bytes: different input, not
  evidence of original-dependency compatibility.
- Symlink to a shared archive whose bytes changed since an earlier run: invalidate
  identity-based reuse; the stable path is insufficient.
- Dependency patched only for diagnosis: retain the experiment, exclude it from
  acceptance until the required unmodified/new authorized candidate is tested.
- Research granted during setup: downstream trigger checks may be valid; natural
  research reachability is not established by that run.
- Focused witness passes after a repair: expand only within approved scope. Never
  close the broader acceptance contract with that one witness.
- Earlier lane passed with modified inputs, later sibling passed with original
  inputs: report both provenance records, not a retroactive clean pass for the lane.

This independently authored workflow derives from test-provenance and scope
review. It adds no release-specific Factorio API claims or game assets. The
[API reference](api-preflight.md) covers the separate version-sensitive lookup
procedure. Package validation checks format and links; it does not prove runtime
behavior or that a given project's acceptance contract is adequate.
