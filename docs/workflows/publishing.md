# Publishing — the group contract

Nine repositories produce, describe, publish and analyse the Institute's video and
document record. They coordinate one GNN pin and carry nine different
implementations of everything else. This page is the contract between them: which
repository owns which concern, what a record's identity is, and the one step each
member takes to stop carrying its own copy of a solved problem.

`./run.sh identity` checks the schema-declared record relationships and local
artifact agreement described below, using
[`record-identity.schema.json`](record-identity.schema.json) and
[`scripts/gate/identity.py`](../../scripts/gate/identity.py).
It is not a general JSON Schema validator, channel-freshness check, hosted-CI
receipt, scientific qualification or authenticated upstream release.

## Evidence rule

Documentation here is a view over source-owned facts, not a second place to keep them.

| Claim | Authoritative source |
| --- | --- |
| A record's identity fields and their grammar | [`record-identity.schema.json`](record-identity.schema.json) — `x-identity` |
| A member's gate command and arms | that member's gate entry point, listed below |
| Pin revisions | each member's `.github/gnn-pin.json` and `.github/journal-utilities-pin.json` |
| Arm wall time | this repository's [`_generated/gate-timings.md`](../_generated/gate-timings.md); never a number in prose |
| What a repository currently contains | the repository, read on the day of the claim; dated measurements below say when |

## Members

One active copy per repository. The gate command is the *only* documented way to run a
member's checks; a command that is not an arm of that entry point is not part of the gate.
Standalone manuscript recipes may use the pinned Template renderer outside the gate.

| Repository | Gate entry point | Arms | Docs index | Manuscript command | GNN pin |
| --- | --- | --- | --- | --- | --- |
| ActiveInferenceJournal (lead) | `./run.sh <arm>` | `lint docs identity fast full gnn all bench` | `docs/documentation-index.md` | [Pinned Template stages 03 and 04](../manuscript/README.md#render-and-validate) | `.github/gnn-pin.json` |
| Journal_Utilities | `uv run python run.py gate <arm>` | `lint format types test test-full docs gnn` | `docs/documentation-index.md` | [Pinned Template stages 03 and 04](https://github.com/ActiveInferenceInstitute/Journal_Utilities/blob/main/docs/manuscript/README.md#render-and-validate) | member copy |
| institute_website | `./run.sh <arm>` | `lint fast full docs gnn build browser` | `docs/documentation-index.md` | none | member copy |
| ISSS | `./run.sh <arm>` | `lint test test-cov docs gnn ci timings` | `docs/documentation-index.md` | none | member copy |
| Knowledge-Engineering | `python .github/scripts/gate.py <arm>` | `links python notebooks checkpoints archive tests gnn fast full timings` | `docs/documentation-index.md` | none | member copy |
| Research-Discovery-Engine | `./run.sh <arm>` | `fast build website docs gnn lint types metrics all strict` | `Docs/documentation-index.md` | none | member copy |
| act_inf_metaanalysis | `./run.sh <arm>` | `lint types test-fast test-full docs gnn render all bench` | `docs/documentation-index.md` | `./run.sh render` → `uv run python scripts/15_render_publication.py --output-root .render-check` | member copy |
| ATLAS | `./gate <arm>` | `setup lint docs fast test gnn measure` | `docs/documentation-index.md` | none | member copy |
| Garden-of-Iris | `python scripts/gate.py <arm>` | `syntax docs fast tests models gnn` | `docs/documentation-index.md` | none | member copy |

Two of those arms are admitted red and must stay named as such: Research-Discovery-Engine
`lint` and `types` are excluded from its blocking `all`, and are documented in its
`Docs/RUN_GUIDE.md`. A red arm that is quietly dropped is worse than a documented one.

On 2026-11-12 all nine repositories carried the same `v5.0.3` pin at
`8f293d9ba810e6eda5c09842d9c7ed9ffa5f92c1`. The lead pin now names
`v6.0.0` at `fe5f9cc0d717e71e3855e0029843da4cc98ef3d4`. The digest
below identifies its exact bytes. Each member advances in its own change
by taking those bytes and the associated digest from the accepted lead
revision, then running its local source and GNN conformance gates.
The lead's move does not advance the eight member copies.

## The record and its identity

A record is one item folder in this corpus: `data/<type>/<source>/…/<series>/<item>/`
with a canonical `metadata.json`. Everything else — transcripts, captions,
translations, derived pages, graph nodes, publication snapshots — hangs off that
record by one of the keys below.

Canonical home: **this repository**,
[`record-identity.schema.json`](record-identity.schema.json), schema_version
`record-identity/v1`. The human-readable description of the folder and the
transcript layers is [`../SCHEMA.md`](../SCHEMA.md); that page is prose over this
schema, not a second definition of it.

| Namespace | Key | Owner | Carrier | Rule |
| --- | --- | --- | --- | --- |
| `item` | item id | this repository | `metadata.json` `item`; `INDEX.json` `path` | equals the item directory name |
| `video` | 11-character YouTube id | this repository records; YouTube assigns | `metadata.json` `parts[].video_id`; `INDEX.json` `parts[]` | `^[A-Za-z0-9_-]{11}$` |
| `session` | `<video_id>_sessNN` | this repository | `metadata.json` `sessions[].session_name`; `transcript.json` blocks | the leading 11 characters are a part's `video_id`, `NN` is a positive ordinal zero-padded to at least two digits (`01`–`99`, `100+`) |
| `session upload` | optional standalone video id | this repository | `metadata.json` `sessions[].video_id` | a separate upload link, not required to equal a part ID |
| `paper` | `doi:`/`arxiv:`/`s2:`/`openalex:`/`title:` id | act_inf_metaanalysis | `output/data/corpus.jsonl` `paper_id`; this repository's `metadata.json` `doi` | prefix decides the scheme |
| `doc` | `document_name` | ISSS | `archived_documents/metadata.json` `document_name` | the basename of the source URL |
| `pub` | DOI + version | act_inf_metaanalysis | `manuscript/config.yaml` `doi` + `version` | one deposited publication |

Join rules, in the order a consumer should apply them:

1. **Video content**: join on `video`. `video_id` is the only key every video
   producer writes and every video consumer can obtain. institute_website's
   `scripts/sync_video_transcripts.py` is the reference consumer: it reads this
   repository's `INDEX.json`, derives the id from `parts[].url` and matches it
   against its own `youtubeId`.
2. **Documents**: join on `paper`. A DOI is the only thing ISSS, Knowledge-Engineering,
   Research-Discovery-Engine and act_inf_metaanalysis all hold.
3. **Publications**: join on `pub`, never on a PDF filename or a directory name.
4. **Item ids are local.** `GuestStream_094` means nothing outside this corpus.
   A cross-repository reference carries the path (`<type>/<source>/…/<item>`) or the
   `video_id`, never the bare item id.

### `duplicate_of` is a path, with the source prefix removed

Measured 2026-11-12: 34 records carry `duplicate_of`, and all 34 resolve uniquely when
the first three path components (`data/<type>/<source>/`) are dropped from the record
path. The value is therefore **not** an `INDEX.json` path and **not** a bare item id.
A consumer that concatenates `duplicate_of` onto an `INDEX.json` path gets a path that
does not exist; a consumer that matches it as a suffix gets the right record.
When `duplicate_of` is present in INDEX, its optional projection must agree
with metadata and resolve to an admitted indexed record under the same source
prefix. Identity checking adds no cycle, self-reference or video-equality policy.

### What carries no identity

The identity of a record is `metadata.json`. Two folders hold files whose names look
like identity and are not:

- `captions/` — names are verbatim source names. Measured 2026-11-12: 624 files, 421
  starting `youtube_captions`, the rest human video titles. Never derive a record id
  from a caption filename.
- `translations/` — 249 distinct name prefixes, most but not all of them video ids.
  Resolve the record through `metadata.json` first.

An `INDEX.json`-only consumer is safe: `path`, `series`, `item`, `parts` and
`has_transcript` are enough to address a record and to find its transcript.

## Shared concerns and their canonical home

A shared concern can have several deployed implementations. The table records
which members carry each concern and where to check it.

| Concern | Copies | Evidence | Canonical home |
| --- | --- | --- | --- |
| Gate entry point and arm registry | 9 | `run.sh:7` → `scripts/gate/cli.py:19-26` (this repo); `run.py:641-655` (JU); `run.sh:38-48` (ISSS); `run.sh:4` → `scripts/gates.mjs:6-18` (website); `.github/scripts/gate.py:67-78` (KE); `run.sh:46-108` (RDE); `scripts/gate.py:28-48` (act_inf); `gate:27-38` (ATLAS); `scripts/gate.py:76-101` (Garden) | this repository: [`../../scripts/gate/cli.py`](../../scripts/gate/cli.py) |
| Relative-link and anchor checker | 9 | `scripts/gate/arm_docs.py:110-150`; `scripts/check_docs_links.py` (JU); `scripts/check_docs.py:81-93` (ISSS); `package.json:17` (website); `.github/scripts/archive_checks.py:59-83` (KE); `scripts/check_docs_links.py` (RDE); `scripts/docs_qa.py:44-63` (ATLAS); `scripts/check_docs.py:81-93` (act_inf); `scripts/check_markdown_links.py:81-100` (Garden) | this repository: [`../../scripts/gate/arm_docs.py`](../../scripts/gate/arm_docs.py) |
| Docs-index coverage rule | 4 | `arm_docs.py:153-172`; `check_docs_links.py:86-96` (JU); `check_docs.py:97-111` (act_inf); `scripts/measure_gates.py:59-66` (website). ISSS, KE, RDE, ATLAS, Garden check no coverage at all. | this repository: [`../../scripts/gate/arm_docs.py`](../../scripts/gate/arm_docs.py) |
| Arm measurement → generated Markdown | 9 | `arm_bench.py`; `run.py:809-912` (JU); `scripts/gate_report.py:176-185` (ISSS); `scripts/gate.py:159-203` (act_inf); `scripts/gate_metrics.py:215-216` (RDE); `scripts/gate_metrics.py:277,290` (ATLAS); `.github/scripts/gate.py:208-232` (KE); `scripts/gate.py:373-418` (Garden); `scripts/measure_gates.py:110-111` (website) | this repository: [`../../scripts/gate/arm_bench.py`](../../scripts/gate/arm_bench.py) |
| GNN pin | 9 files, 9 wrappers | published lead pin and dated member observations (above); wrappers: `arm_gnn.py`, `scripts/gnn_conformance.py` (JU, ISSS, ATLAS), `scripts/check_gnn_conformance.py` (website, Garden), `scripts/gnn_conformance.py` (RDE), `scripts/gnn_conformance.py` (act_inf) | this repository: [`../../.github/GNN.md`](../../.github/GNN.md) + [`../../.github/gnn-pin.json`](../../.github/gnn-pin.json) |
| Record identity grammar | 1 lead, 5 active member copies | [Profile comparison](#record-identity-profiles-and-migration-boundaries) and [`record-identity.schema.json`](record-identity.schema.json) | this repository |
| Journal schema prose, mirrored by hand | 2 | [`../SCHEMA.md`](../SCHEMA.md) and Journal_Utilities `docs/reference/JOURNAL_SCHEMA.md`, declared mirrored and measured 2026-11-12 at 183 differing lines | this repository: [`../SCHEMA.md`](../SCHEMA.md) |

The last row is the reason this contract exists. A declared mirror with no drift test
drifted. The replacement is a schema with a recorded digest, and a check that fails
when the digest and the file disagree.

## The drift test

The contract records each pinned artifact's sha256 next to its name, one `name  sha256`
line per copy. `./run.sh identity` recomputes every one, so an edited artifact with a stale
digest fails this repository's gate:

```text
record-identity.schema.json  e3c6068b72a80ed0b4551dac47a1c08bc55c0cfcbff14fd0c67d6b91c8d48600
identity.py  a7258f6a92e95437091332de222066f4bdf89f78df16dc82867f29d751654100
identity_selftest.py  8021a807d62ece306e4076ca5b418f6c11356967f553f749f80eb0be3f1577cf
arm_docs.py  70919e929cc87735fe8171e2a39c2074d16469bb47caa2d1bc61b5aa537da264
docs_selftest.py  03ee84444a3eceb1042898f69279ea7096ae02be278227e9f15e097fba1da635
gnn-pin.json  631d26d649fb4003600c09342897c41023081b20b61773de881c1c4dd1dc62b9
```

A member verifies its own copy with the same module and the same rule:

```bash
python3 scripts/gate/identity.py --verify-copy docs/workflows/record-identity.schema.json
python3 scripts/gate/identity.py --verify-copy scripts/gate/identity.py
```

That reads the digest recorded in the local `docs/workflows/publishing.md`-equivalent and
compares it to the file. A copy that has drifted, or a digest that was updated without
the file, fails. The lead repository runs exactly this command as part of `./run.sh
identity`, so the path members use is exercised by the lead's gate rather than assumed to
work.
These digests bind source artifacts, not their Git provenance. An adopting
owner must select an actual immutable producer revision and update selected
copies and their digest contract together; a dirty base revision cannot
identify new working-tree bytes. `--verify-copy`
checks exactly the caller-selected file against its local contract: it does not
fetch or authenticate a producer, establish freshness, or validate a member's
research corpus.

Knowledge-Engineering's archive consumer verifies copies, not a fabricated local
Journal corpus. Garden-of-Iris retains its own Markdown inventory, adapter and
generated-facts check. Its direct `check_links()`/`check_docs_index()` path needs
the selected `arm_docs.py` and existing dependencies. The native docs arm
also needs the matching `arm_bench.py`, `cli.py`, timing receipts and
`docs_selftest.py`. Adopting the new identity
arm/selftests requires the coherent identity module, selftest and matching
schema. No member copies or pins are changed by lead source qualification.

## Record identity profiles and migration boundaries

The [versioned manifest](identity-profiles.json) identifies the producer commit
and full SHA-256 digests of each checker, schema, selftest and historical
contract. Both schemas declare `record-identity/v1`. Specify the profile as well
as this label when comparing results. The session suffix is the digits after
`_sess`. Each row gives expected results on the same eight one-part records.

| Profile | Session suffix grammar | Corpus checker accepts among 00, 01, 99, 100, 001 | Wrong session video, inconsistent INDEX parts, stale transcript flag |
| --- | --- | --- | --- |
| [legacy](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/tree/d8ec888a8f3051a66bed9af047ee4b206050bdce) | 00–99 in two digits | All five | Accepts all three |
| [projected](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/tree/0211cf8c2f804671fc0edf69b150b06e37f08902) | 01–99 in two digits, then 100 onward without leading zeros | 01, 99, 100 | Rejects each with a specific diagnostic |

The legacy checker omits these projection checks. In particular, its acceptance
of 100 gives no evidence that the legacy regex allows 100. Neither checker
implements general JSON Schema validation.

The lead runs `./run.sh identity` and `./run.sh docs` even on shallow clones.
The identity arm checks the real corpus and pins the lead schema by content in
[arm_identity.py](../../scripts/gate/arm_identity.py). The reader and its
selftest still match the projected profile. The lead schema accepts JSON null
for `category` and `episode` while retaining both required keys and the same
`x-identity` grammar. The projected release predates this correction and keeps
its original schema digest. Neither historical profile identifies the new lead
bytes. A member update needs a separate immutable producer commit and review.

For an offline comparison of the two historical profiles, use the
[historical replay](../../scripts/gate/identity_profiles.py) from the lead
checkout with both commits already present.

```bash
python3 -IB scripts/gate/identity_profiles.py
python3 -IB scripts/gate/identity_profiles.py --copy ../ATLAS --profile legacy
```

The first command verifies Git blobs against the manifest before running either
reader on a temporary record with a transcript file. It swaps each schema,
checker and selftest in both directions. Even when the local digest check
passes after recomputation, the profile check must reject all six combinations.
The second command only reads a consumer's checker, schema and any included
selftest. It never runs consumer code or requires a corpus. Exit 3 means a
producer object is unavailable, 4 means an artifact or manifest mismatch, and
1 means a replay or I/O failure. A successful comparison describes only these
probes and the selected immutable bytes.

### Member decisions at the compatibility review

Retain the following deployed readers pending review by each repository owner.
An advance should change its immutable producer reference, checker, schema,
any selftest and local digest block together. Run both the profile comparison
and the member's native checks before adopting. Review new producer commits
with a separate profile entry and replay outcomes, preserving the existing
rows and updating the reviewed manifest hash in the replay script.

| Member | Decision | Local checks to preserve |
| --- | --- | --- |
| ATLAS | Retain legacy copy | `./gate docs` |
| Garden-of-Iris | Retain legacy copy and docs adapter | `python scripts/gate.py docs` including generated facts |
| Journal_Utilities | Retain legacy copy | `uv run --frozen python run.py gate lint format types test docs` |
| Knowledge-Engineering | Retain legacy copy for archives | `python .github/scripts/gate.py fast` and the archive arm with links, Python, notebooks and checkpoints |
| act_inf_metaanalysis | Retain legacy copy | `./run.sh docs` |
| institute_website | No copied reader assumed | Keep its transcript consumer independent |

Preserve the original [ISSS](https://github.com/ActiveInferenceInstitute/ISSS/tree/7374891d7d3fd07a8122370d1b65d01b295ce1a2)
and [Research-Discovery-Engine](https://github.com/ActiveInferenceInstitute/Research-Discovery-Engine/tree/948b34c7615273f8c2342fdefe874844ece660c2)
archives, including release evidence and their separate GNN pins. The latter
uses `Docs/` and its archived digest declaration differs from the GNN pin
file. Preserve both historical values for readers reproducing those results.

## Migration step for every member

For active members choosing to migrate a shared concern, point at the canonical
source and pin it by digest. Keep archived repositories at their recorded revisions.

1. Record the four facts this page lists for you (gate command, docs index path, manuscript
   command, pin) in your `.aii/config.yaml` under `tasks:` — one task per documented arm
   command, so the sidecar cannot claim a command the gate does not have. Five members
   (Journal_Utilities, ISSS, Knowledge-Engineering, Research-Discovery-Engine,
   act_inf_metaanalysis) list a `docs:` path that does not exist — `docs/INTEGRATION.md` in
   all five, and `docs/AGENTS.md` in the last two; fix those paths in the same edit. This
   repository's own sidecar had the same `docs/INTEGRATION.md` entry and lost it when this
   page landed.
2. For the concerns you keep locally (all five at present), copy the canonical file and
   add the digest check. The block above is a list of `name  sha256` lines and takes any
   artifact kind the contract pins — `.json`, `.py`, `.mjs`, `.sh` — so pin the Python
   modules too, not just the schema:
   - `scripts/gate/identity.py` takes no configuration; it reads the schema.
   - add `<file>  <sha256>` for every copy you keep to your contract copy, and run
     `python3 scripts/gate/identity.py --verify-copy <your copy>` from your gate.
     Identity real-file selftests exercise matching and independently diverged
     copies plus corpus/schema/path relationships; docs selftests exercise actual
     Markdown anchors, masked links and index reachability.
3. Replace a prose mirror with a pointer. Journal_Utilities' `docs/reference/JOURNAL_SCHEMA.md` and
   this repository's [`../SCHEMA.md`](../SCHEMA.md) must not both define the schema; the
   mirror keeps its "How the pipeline writes this" chapters and links here for identity.
4. Do not adopt an arm you cannot run offline. `identity` is stdlib-only by design; a
   member whose interpreter lacks a JSON Schema validator does not need one — the module
   enforces the `x-identity` block directly.

Where a member's own gate already proves something this contract mentions, keep that and
do not duplicate it. This identity arm admits corpus-derived paths inside the
selected root before content reads; INDEX series/item/ordered part IDs and the
optional duplicate marker agree with metadata, the Boolean transcript flag
matches its regular artifact, and each schema-parsed session name belongs to a
part. Series ancestry stops at the corpus boundary. Contained symlinks and an
explicit symlinked root remain supported; this is not descriptor-level defense
against an adversarial concurrent writer. The pinned Journal-Utilities
`validate_journal.py` remains responsible for raw transcript blocks, URL
agreement, canonical-video uniqueness and manifest reconciliation. Caption and
translation filenames carry no inferred identity.

## Optional draft 2020-12 validation

The standard-library identity checker enforces the `x-identity` contract.
The schema also declares `category` and `episode` as required properties
whose values can each be a string or JSON null. With `jsonschema` available,
`python3 -B scripts/gate/schema_selftest.py` validates a real record and
checks that omitted keys and numeric values fail. To check another record
with a local draft 2020-12 validator, run this from the repository root.

```bash
python3 -B - path/to/metadata.json <<'PYTHON'
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

schema = json.loads(Path("docs/workflows/record-identity.schema.json").read_bytes())
Draft202012Validator.check_schema(schema)
Draft202012Validator(schema).validate(json.loads(Path(sys.argv[1]).read_bytes()))
PYTHON
```

## Keeping this page honest

`./run.sh identity` fails for an invalid/incomplete schema contract, missing or
ambiguous artifacts, escaping discovered artifact paths, stale digests, or
real-file selftest failures. Corpus admission rejects unsafe/escaping INDEX,
record, metadata and transcript paths before content reads. It reconciles
metadata/path identity, the complete required INDEX projection and ordered
parts, strict Boolean transcript presence, optional session membership and
optional source-relative duplicate targets. The schema version remains
`record-identity/v1`; legitimate null category/episode values and empty parts
without sessions/transcripts remain supported. `./run.sh docs` checks links,
anchors, index coverage and isolated real-Markdown regressions. Neither arm
establishes immutable delivery or substitutes for the remaining producer/GNN
and member-owned acceptance.
