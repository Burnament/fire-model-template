# Adopt the model template

This starter separates working interchange tools from an unimplemented native model.
`config/model.json` declares identity, source pins, capabilities and readiness. No
capability or engine run is claimed by default. Keep `examples/run.json` synthetic.

## Set up the repository

Create a repository from the template, then preview identity changes:

```sh
python automation/configure_model.py --model-id your-model --name "Your Model"
```

Add `--apply` to write the reviewed file list. Optional `--engine-url` records the
canonical upstream source URL; `--commons-commit` records a real reviewed full SHA
of `Burnament/data_supply`. Missing pins remain `null`, never zero-filled fictional
provenance. The helper refuses repeated initialization, unsafe slugs and credentialed
URLs. It updates package-independent repository/site/agent identity, leaving synthetic
fixtures, shared schemas, history and unrelated configuration intact.

Rename the distribution in `pyproject.toml` when adding a native adapter. Set the
site description and complete [the model guide](model.md). Keep generic contract
code distinct from engine-specific code under `src/`. No simulator installation is
implied by the default container or the Python contract package.

## Readiness gates

| Gate | Evidence needed before declaring it complete |
| --- | --- |
| Shared tooling | Contract tests, prompt-log validation and strict site build |
| Data inputs | Reviewed commons pin, immutable scenario/selection receipts, native transformations, units and rights |
| Native engine | Pinned code/executable/container, build/access terms and deterministic upstream reference case |
| Output adapter | Arrival/burned-cell/consumption definition, time origin, metre CRS, holes, clipping and small extraction checks |
| Tournament | Administration registration and pinned request, verified receipt/acceptance, durable evidence |
| Benchmark | Locked analytics campaign, matched events/replicates, correct observation support and no future-label leakage |

Mark only measured gates in `config/model.json`; add source artifacts and dates to
the model guide. A test pass does not establish scientific accuracy or human approval.
Record supported physics/configurations with evidence rather than inferring them from
an engine name. Partial adapters and missing data must remain visible.

## CI/CD adoption order

Shared workflows live in administration: `repository-check.yml`, `deploy-pages.yml`,
`model-container.yml`, and `model-worker.yml`. The template has thin callers for all
four. Publish/review the admin definitions **before** adopting new callers downstream.
The source change alone is not a hosted Actions run. `@main` follows the current
organization convention; freeze each shared reference to a reviewed admin SHA for a
campaign and record the version. Local wrappers retain repository trigger/Pages ownership.

The worker still implements the existing **normalize** request contract, not native
simulation. It rejects a moved repository/ref, validates the correlation ID, passes
request data through environment variables and returns an expiring artifact. Register
only real model workers with admin. A scoped cross-repository token belongs in admin,
not the model repo. Enable Pages with GitHub Actions, branch protection and dependency
alerts as repository settings; this template does not assert those settings are active.

## Daily agent workflow

Read `AGENTS.md`, `docs/agents.md`, existing prompt logs and Git status. Preserve local
work. Make a small change, synchronize docs, run relevant checks, append a sanitized
`PROMPT_LOG.jsonl` record and report unverified claims. Keep inherited template log
entries as historical records; new model entries begin after adoption and identify
the actual affected repository. Never erase history to imply different validation.

## Before the first model PR

- Set model/site/package identity and complete the model guide.
- Pin source/data versions and explain native conversions and licensing gaps.
- Preserve the synthetic fixture and add a tiny engine case only when expected behavior is known.
- Run `pytest`, `mkdocs build --strict` and the admin prompt-log validator.
- Describe readiness, remaining gaps and actual evidence in the PR.

No automatic template-history merges, cloud provisioning, registry publication, bulk
data downloads or engine execution are enabled by adopting this starter.
