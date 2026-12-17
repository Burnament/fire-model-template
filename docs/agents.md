# Agent guide

**Repository:** `Burnament/fire-model-template`

**Responsibility:** The minimal shared starter for future repositories. Preserve generic contracts and agent-readiness scaffolding; do not impersonate a real fire model.

Start with the root `AGENTS.md` and `PROMPT_LOG.jsonl`. Inspect Git status before
editing, preserve unrelated work, make traceable changes, run the relevant checks
and record limitations. The [organization agent hub](https://burnament.github.io/public_dashboard/agents/)
links the repo map, public directions and authoritative subsites.

## Structured public prompt log

Each nonblank line of `PROMPT_LOG.jsonl` is one version-1 JSON record with:

- `schema_version`: `1.0.0`; `id`: unique within this repo; `timestamp`: ISO 8601 with timezone.
- `agent`: tool or agent name; `model`: a known model name or `null` when unavailable.
- `category`: `documentation`, `software`, `testing`, `visual-design`, `orchestration` or `research`.
- `prompt_summary`: sanitized description of the request; `output_summary`: actual work or effect.
- `artifact_paths`: repository-relative paths, with no absolute private paths or traversal.
- `validation`: `status` (`passed`, `failed`, `pending`, `not-run`), `commands` and `summary`.
- `outcome`: `completed`, `partial` or `failed`; `human_review`: `pending`, `approved`, `rejected` or `not-recorded`.

Summaries are not raw transcripts. Never include secrets, personal data, confidential
source material or restricted datasets. Keep unknown model identity and resource
usage unknown. Do not claim tests, benefit or human approval without evidence.
Append new corrections and follow-up outcomes rather than overwriting earlier records.

The administration repo provides `automation/org.py validate --root PATH` and
`automation/org.py record --root PATH --entry ENTRY.json`. Validation runs centrally
and the admin collector turns public logs into dated, source-pinned transparency
summaries and plots. Publishing a log makes that sanitized record public.

## Handoff

Record what changed, why, what passed or failed, remaining gaps and the appropriate
next owner. Model execution stays with model repos; orchestration/acceptance with
administration; statistics with analytics; public presentation with `public_dashboard`.
A cross-repository implementation should include a separate record in each affected
repo. Logs start at protocol adoption; missing earlier history is not evidence of no AI use.

## Data and template adoption

Use [the data commons](data-commons.md) for sources, requirements and bounded access. Follow [template adoption](template-setup.md) for explicit identity/readiness and shared-workflow rollout. Leave scientific capability and execution status unknown until supported by model-specific artifacts.
