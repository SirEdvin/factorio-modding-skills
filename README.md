# Factorio Modding Skills

A home for reviewed, version-aware agent skills about Factorio mod development.

Packages are reviewed through pull requests; a feature-branch package is not
a default-branch release. Inspect the selected revision before installing.

## Scope

Packages cover Factorio mod-development workflows, testing, and
release hygiene. Technical guidance must be grounded in authoritative sources
for explicit game/API versions and verified against disposable fixtures where
possible. Each package states its own verification and compatibility limits.
It ships no mods, game assets, invented technical skills, or personal runtime
skill copies.

Domain-independent procedures belong in
[agent-skills](https://github.com/SirEdvin/agent-skills). Minecraft-specific
material belongs in
[minecraft-modding-skills](https://github.com/SirEdvin/minecraft-modding-skills).

## Skills

| Package | Use for |
|---|---|
| [factorio-runtime-probes](skills/factorio-runtime-probes/SKILL.md) | Preflight version-specific LuaObject accesses, retain reusable test harnesses, and distinguish probe failures from mod failures. |

## Layout

```text
skills/                  # Independent skills/<name>/SKILL.md packages
scripts/                 # Repository validator and synthetic regression tests
.github/workflows/       # Read-only validation CI
CONTRIBUTING.md           # Authoring, provenance, validation, and PR policy
LICENSE                  # MIT
```

Packages are discovered directly from their directories; no grouping manifest is required.

## Discovery and installation

Select `factorio-runtime-probes` from the catalog. Default-branch commands below
require that the package PR has been merged. For pre-merge review, list a local
checkout with `npx skills add . --list --full-depth`, or use an immutable GitHub
commit URL rather than assuming a slash-containing branch URL resolves correctly.
Choose the intended agent/profile; installation modifies that target.

With [Hermes](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills):

```sh
hermes skills inspect SirEdvin/factorio-modding-skills/skills/factorio-runtime-probes
hermes skills install SirEdvin/factorio-modding-skills/skills/factorio-runtime-probes
```

Optional Hermes tap registration and discovery
(registration changes local tap configuration):

```sh
hermes skills tap add SirEdvin/factorio-modding-skills
hermes skills search factorio-runtime-probes
```

With the [skills CLI](https://github.com/vercel-labs/skills), list before installing
and select an agent/scope interactively rather than installing to every agent:

```sh
npx skills add SirEdvin/factorio-modding-skills --list --full-depth
npx skills add SirEdvin/factorio-modding-skills --skill factorio-runtime-probes
```

Review the CLI version before executing downloaded tooling. Multi-file packages
must be installed from a repository package path, not a raw `SKILL.md` URL.
Listing is not installation. No runtime installation or gameplay verification
is implied by successful discovery; consult the package's validation boundary.

## Validate

Use Python 3.12 or newer. From the repository root, create an isolated environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m pip check
.venv/bin/python -m unittest discover -s scripts -p 'test_*.py' -v
.venv/bin/python -m unittest discover -s skills/factorio-runtime-probes/scripts -p 'test_*.py' -v
.venv/bin/python scripts/validate_skills.py
git diff --check
```

On Windows use `.venv\Scripts\python.exe` instead of `.venv/bin/python`.
If your shell injects `PYTHONPATH` or `PYTHONHOME`, unset them for these commands
so the environment cannot accidentally reuse unrelated installed dependencies.

The standalone structural validator accepts an empty scaffold. The separate
catalog test requires a populated checkout, and CI also runs the helper suite.
An empty scaffold passed to the validator prints `OK: 0 skill packages (empty scaffold)` and succeeds.
In a populated repository it validates every direct
package directory using pinned [skills-ref](https://pypi.org/project/skills-ref/)
and additional package-boundary checks. It rejects incomplete packages instead
of treating them as an empty repository. CI tests Python 3.12 and 3.14.

Structural checks cover frontmatter, naming, raw string metadata, symlinks, alternate
entrypoints, and package-local CommonMark links in Markdown files. They do not
execute skill scripts, test domain APIs, fetch external URLs, inspect raw HTML
or inline-code paths, validate anchor names, or perform a security audit.
See [CONTRIBUTING.md](CONTRIBUTING.md) for the exact authoring and review contract.

## Contributions and PR policy

The initial scaffold commit is the sole direct-to-default-branch bootstrap
exception. **All future improvements go through a feature branch and pull
request. Agents and automation must never merge PRs or enable auto-merge.**
A maintainer reviews evidence and explicitly decides whether to merge. This
policy is documented here; it is not a claim of configured branch protection.

Do not copy personal skills or publish private paths, secrets, account data,
or transcripts. Keep contributions portable, attributable, source-grounded,
and independently installable. Read [CONTRIBUTING.md](CONTRIBUTING.md) before
making changes.

## License and conventions

[MIT](LICENSE), matching the existing
[Minecraft skill library](https://github.com/SirEdvin/minecraft-modding-skills).
The `skills/<name>/SKILL.md` layout, portable metadata, package independence,
and PR-evidence conventions follow that public library. This repository starts
with newly authored scaffolding, not imported skill content. Dependencies retain
their own licenses; future third-party material needs explicit provenance and
compatible licensing.
