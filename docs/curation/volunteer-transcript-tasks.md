# Volunteer transcript triage (I16)

The November 2026 migrations completed the [ten original batches](good-first-issues-draft.md).
Only **25 tracked SRTs in three `Translations/` directories** still need a source decision.
The [September migration map](translation-migration-map.md) records earlier paths and
guesses. Its original 423-file queue predates those migrations.

## Review the remaining files

Paths below are relative to `data/video/activeinferenceinstitute/`. Use the
case-sensitive Git inventory even on a case-insensitive filesystem.

| Item | Files | What needs verification |
| --- | ---: | --- |
| [2021 Symposium with Karl Friston](../../data/video/activeinferenceinstitute/Applied%20Active%20Inference%20Symposium/2021%20Symposium%20with%20Karl%20Friston/Translations/) | 11 | The filenames say “pt. 1 (Education)”. The item lists two part 2 titles and a part 3 title. Establish which recording contains the material before assigning a video ID. |
| [MathStream/MathStream_002](../../data/video/activeinferenceinstitute/MathStream/MathStream_002/Translations/) | 3 | The sole part `RQb6wLWoYok` has an empty title. Check the recording and language for each file. |
| [MathStream/MathStream_003](../../data/video/activeinferenceinstitute/MathStream/MathStream_003/Translations/) | 11 | The sole part `bBE2w_BpuAw` also lacks a title. Check the recording and language for each file. |

```bash
git ls-files -- ':(glob)data/**/Translations/*.srt'
```

Record the source path, proposed video ID and language, evidence for the match,
and any conflicting target in the release manifest. Leave uncertain files in place.
Refer verified corrections to the maintainers for the [generator and release
workflow](../PIPELINE.md). Preserve provenance and existing targets. Generated
metadata and release-hosted SRTs must stay under that workflow.

## Release conflicts

The [2026-12-09 inventory](../../data/raw-layers-2026-12-09.tsv) lists **3,136**
translation SRTs. Of these, **600** are variants under `translations/conflicts/`
across 44 items and **2,536** are outside that directory. The release files
and the tracked capital-T files are separate inventories. See the
[raw layer contract](../SCHEMA.md#where-raw-layers-live).

The tables below preserve the original conflict reasons and candidate matches.
Use the manifest's full item path and SHA-256 to locate each variant. Review
language, recording, provenance and differences between versions before proposing
a resolution. A filename or similarity score alone cannot establish the right version.

<details>
<summary>September 2026 conflict analysis for the 600 release-listed variants</summary>

### Series: `Applied Active Inference Symposium`


#### `Applied Active Inference Symposium/2023 Ecosystem Symposium/First_Interval` — 51 quarantined, 1 part(s): `rIemcswLfGg`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Applied Active Inference Symposium/cb8e1524-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).de.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/7fdfe7f3-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).es.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/85ede8b0-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).fr.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/4059a7db-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).it.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/88bd62c7-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).ja.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/d39299ba-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).ko.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/39604978-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).nl.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/a84e2b5a-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).pt.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/4032f645-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).ru.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/1f2c440e-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).zh-Hans.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/fdb11f20-3Symp_1_01_Int1-Sess01-AndreBastos.wav.en(ca).zh-Hant.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/22b68fa8-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).de.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/5edd2362-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).es.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/ec3e6e41-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).fr.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/5931c3da-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).it.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/11dc0afa-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).ja.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/26c02016-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).ko.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/e4494eca-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).nl.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/1af05d01-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).pt.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/ce246005-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).ru.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/19702594-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).zh-Hans.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/0f001468-3Symp_1_02_Int1-Sess02-KeithDuggar.wav.en(ca).zh-Hant.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.28 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/df01d83a-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).de.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/7a1d992c-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).es.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/c635ee05-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).fr.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/814f6da5-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).it.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/49e15ee6-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).ja.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/cefe8b07-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).ko.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/fce13fe8-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).nl.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/6a5f1bb7-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).pt.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/1d2aa9a4-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).ru.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/206d9135-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).zh-Hans.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/ea14b76d-3Symp_1_03_Int1-Sess03-SanjeevNamjoshi.wav.en(ca).zh-Hant.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.27 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/4b51ddb4-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).de.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/de00bfcf-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).es.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/09d59ad1-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).fr.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/e0952a4f-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).it.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/ef8389a0-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).ja.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/02197401-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).ko.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/e77bf855-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).nl.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/864de271-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).pt.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/9adcaac5-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).ru.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/c048c73d-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).zh-Hans.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/0e1928c3-3Symp_1_04_Int1-Sess04-InesHipolito.wav.en(ca).zh-Hant.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.29 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/4b444233-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).de.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/ce28dff5-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).es.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/8cc99aac-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).fr.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/804e893b-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).it.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/c86f0dc3-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).nl.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/c4b828e3-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).pt.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |
| `translations/conflicts/Applied Active Inference Symposium/cbad3087-3Symp_1_05_Int1-Sess05-Aswin Paul.wav.en(ca).ru.srt` | superseded-by-dump | `rIemcswLfGg` (title similarity 0.30 — verify) | `rIemcswLfGg.<bcp47>.<NN-speaker>.srt` — follow the item's existing talkslugs |

### Series: `Courses`


#### `Courses/ActiveInferenceForTheSocialSciences/ActInf_Basics_Lecture` — 11 quarantined, 1 part(s): `BNLnbOFdgc0`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.de.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/af398c54-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.es.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.fr.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/8e0648ac-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.it.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.ja.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.ko.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.nl.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.pt.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.ru.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.zh-Hans.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |
| `translations/conflicts/Courses/3b1f1043-AIFSS-02L_cPxLuwUDTSWYpG6-Z4rflqbxigh9K9-DDzkVzu5J1pA.zh-Hant.srt` | dump-variant | `BNLnbOFdgc0` (title similarity 0.10 — verify) | `BNLnbOFdgc0.<bcp47>.srt` |

#### `Courses/ActiveInferenceForTheSocialSciences/CollectiveBehavior_Discussion` — 16 quarantined, 1 part(s): `2IxxzY2ZDHA`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.de.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.es.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.fr.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.it.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.ja.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.ko.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/5f2557fb-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.m4a.sentences.csv_transcript.de.srt` | superseded-by-dump | `2IxxzY2ZDHA` (title similarity 0.81 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/5f2557fb-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.m4a.sentences.csv_transcript.es.srt` | superseded-by-dump | `2IxxzY2ZDHA` (title similarity 0.81 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/5f2557fb-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.m4a.sentences.csv_transcript.fr.srt` | superseded-by-dump | `2IxxzY2ZDHA` (title similarity 0.81 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/78957c20-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.m4a.sentences.csv_transcript.it.srt` | superseded-by-dump | `2IxxzY2ZDHA` (title similarity 0.81 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/5f2557fb-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.m4a.sentences.csv_transcript.pt.srt` | superseded-by-dump | `2IxxzY2ZDHA` (title similarity 0.81 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.nl.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.pt.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.ru.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.zh-Hans.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |
| `translations/conflicts/Courses/c26a3e9b-Basics2023-05_Collective Behavior Discussion ~ Daniel Friedman ~ Active Inference for the Social Sciences 2023.zh-Hant.srt` | dump-variant | `2IxxzY2ZDHA` (title similarity 0.93 — verify) | `2IxxzY2ZDHA.<bcp47>.srt` |

### Series: `GuestStream`


#### `GuestStream/GuestStream_013` — 2 quarantined, 1 part(s): `eVbWeWEX9dA`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/GuestStream/ddd0da00-ActInfLab GuestStream #013.1 ~ Adam Safron.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `eVbWeWEX9dA` (episode-token match) | `eVbWeWEX9dA.<bcp47>.srt` |
| `translations/conflicts/GuestStream/70e6ff3c-ActInfLab GuestStream #013.1 ~ Adam Safron.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `eVbWeWEX9dA` (episode-token match) | `eVbWeWEX9dA.<bcp47>.srt` |

### Series: `Livestream`


#### `Livestream/LiveStream_001` — 17 quarantined, 1 part(s): `C94WDXAe4EE`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/8d4770e1-Active Inference Podcast #001 “Narrative as active inference.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/cd957bad-Active Inference Podcast #001 “Narrative as active inference.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/002bbbc8-Active Inference Podcast #001 “Narrative as active inference.dut(translated).dut(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/38d5af2e-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/45fb7977-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/fe9955a0-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/a9f4833f-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/19ca8410-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/1925340a-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/10143db5-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/d8d5ca24-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/9181245c-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/55765505-Active Inference Podcast #001 “Narrative as active inference.eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/41b6280e-Active Inference Podcast #001 “Narrative as active inference.jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/a37040c7-Active Inference Podcast #001 “Narrative as active inference.kor(translated).kor(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/c2a6f196-Active Inference Podcast #001 “Narrative as active inference.por(translated).por(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |
| `translations/conflicts/Livestream/016d7c19-Active Inference Podcast #001 “Narrative as active inference.rus(translated).rus(translated).srt` | multiple-versions-no-dump | `C94WDXAe4EE` (title similarity 0.78 — verify) | `C94WDXAe4EE.<bcp47>.srt` |

#### `Livestream/LiveStream_002` — 11 quarantined, 1 part(s): `601-lt_8eVE`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/e8258c5b-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/c3ba044f-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/f9f5c4e4-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/05a6dc68-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/b0f45041-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/5f38a378-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).ko.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/60237afc-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/853abbcf-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/0823f24c-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/59a9c44e-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).zh-Hans.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |
| `translations/conflicts/Livestream/6248fbd2-ActInfLab Livestream #002.1  Is the free-energy principle a formal theory of semantics.eng(transcribed).eng(transcribed).zh-Hant.srt` | superseded-by-dump | `601-lt_8eVE` (episode-token match) | `601-lt_8eVE.<bcp47>.srt` |

#### `Livestream/LiveStream_003` — 6 quarantined, 2 part(s): `mz7L4GD5g-E`, `ijuxHfPDd3U`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/a93082bd-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |
| `translations/conflicts/Livestream/a25a77c9-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |
| `translations/conflicts/Livestream/12bd6499-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |
| `translations/conflicts/Livestream/5b75cbb4-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |
| `translations/conflicts/Livestream/7e79d978-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |
| `translations/conflicts/Livestream/5730d716-ActInfLab Livestream #003.2   A World Unto Itself Human Communication as Active Inference.ger(translated).ger(translated).srt` | superseded-by-dump | `ijuxHfPDd3U` (episode-token match) | `ijuxHfPDd3U.<bcp47>.srt` |

#### `Livestream/LiveStream_004` — 18 quarantined, 2 part(s): `Y6qx6C1tmjs`, `SAc1F1AWRAs`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/f97e19c4-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/6475c8f3-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/54c8620f-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/7c155a61-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/af64500f-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/da25f6ef-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/7d7f6825-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/38772a6c-Active Inference podcast #004.1 “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `Y6qx6C1tmjs` (episode-token match) | `Y6qx6C1tmjs.<bcp47>.srt` |
| `translations/conflicts/Livestream/7191dc52-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/f9cff681-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/842c83ee-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/1adae862-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/5efc20ab-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/2ce589f9-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).ko.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/4a23319c-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/4ef4593d-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/8a52dd1b-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |
| `translations/conflicts/Livestream/db4bcb89-Active Inference podcast #004.2  “Cultural Affordances Scaffolding Local Worlds.eng(transcribed).eng(transcribed).zh-Hans.srt` | superseded-by-dump | `SAc1F1AWRAs` (episode-token match) | `SAc1F1AWRAs.<bcp47>.srt` |

#### `Livestream/LiveStream_005` — 63 quarantined, 3 part(s): `g2n47dPUyNY`, `B6Uqf_T-nec`, `V7yNq_KpHo8`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/f84b8cca-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/3ed2bff7-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/7afadb96-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/293d5741-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/a5d615e9-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/a9cf4afb-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/8afd26f7-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/cabba4b5-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/b9c40344-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/ab1eaacd-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/870dd766-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/f3e46bee-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/d5e4ac2b-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/11274d17-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/b1e3dd3a-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/4fcfac5e-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/ac9abdd7-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/2f56d7e9-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/8334d142-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/79715725-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/575d9073-Active Inference podcast #005.0 Context for  Multiscale integration beyond internalism...  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `g2n47dPUyNY` (episode-token match) | `g2n47dPUyNY.<bcp47>.srt` |
| `translations/conflicts/Livestream/fd2d7569-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/a6c1cee8-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/69889f07-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/17e5afb9-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/026fcb12-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/1404164e-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/f2f197bb-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/4df080e0-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/924dee1e-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/c00a70e0-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/3ef3b0d5-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/d2ff9dc3-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/db177dda-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/12da783c-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/8b5c43a7-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/eabdb8e8-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/82ddf1a0-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/a5691982-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/9d36df8a-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/e6a8ae08-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/7650ef7c-Active Inference podcast #005.1  Multiscale integration beyond internalism...  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `B6Uqf_T-nec` (episode-token match) | `B6Uqf_T-nec.<bcp47>.srt` |
| `translations/conflicts/Livestream/588cde6d-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/e5018fc9-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/81d5fbb1-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/249767d2-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/26cc66f5-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/f8bfe2d7-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/0f49d10f-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/d8b80c30-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/bb43e73a-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/d551425a-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/532b61b2-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/cbe1ff0c-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/de8570a0-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/a151247a-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/555f2558-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/72e0c7ad-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/44cbcf4c-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/b926caaf-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/c5f5ff6b-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/3904dcba-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |
| `translations/conflicts/Livestream/e9925f9f-Active Inference podcast #005.2  Multiscale integration beyond internalism...  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `V7yNq_KpHo8` (episode-token match) | `V7yNq_KpHo8.<bcp47>.srt` |

#### `Livestream/LiveStream_006` — 21 quarantined, 4 part(s): `9IIsoNMRSb8`, `HQadNEGAtbY`, `y4tljwMAWho`, `jHWCQ1dpoK0`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/9091e16c-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0886d3de-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/65f058a5-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.dut(translated).dut(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/f1cf3419-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/644eb6ce-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/e549a3c8-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/858b00d7-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/cae03d6c-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/52004f8a-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/65ae4a22-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/5c1c4373-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/c479093a-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/20d66050-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/f5e74a33-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.fre(translated).fre(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/eb9711eb-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.ger(translated).ger(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0d8a7938-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.ita(translated).ita(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0e5d299c-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/47516e7f-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.kor(translated).kor(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0b41e062-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.por(translated).por(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/d66c54e8-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.rus(translated).rus(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |
| `translations/conflicts/Livestream/5becdcfd-ActInfLab Livestream #006.2  A tale of two densities  (2020) REUPLOAD.spa(translated).spa(translated).srt` | multiple-versions-no-dump | `HQadNEGAtbY` (episode-token ambiguous (2 candidate parts) — verify) | `HQadNEGAtbY.<bcp47>.srt` |

#### `Livestream/LiveStream_007` — 62 quarantined, 3 part(s): `7cJ8dmO3qlY`, `72g62XJ-SpA`, `qf4S9bK5VKQ`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/6242b488-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/01b02189-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/a52a0159-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/5442540b-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/8ce97ebd-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/c661b4ea-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/f180edcb-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/97233e5d-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/ea3a3d4f-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/1b9ccff4-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/469e7adf-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/4bf9ae99-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/eb251271-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/5827c968-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/a718fdeb-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/baf7349b-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/3a7321a4-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/14724911-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/85502f33-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/66560e1a-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/6af3be67-Active Inference podcast #007.0  Variational ecology and the physics of sentient systems  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `7cJ8dmO3qlY` (episode-token match) | `7cJ8dmO3qlY.<bcp47>.srt` |
| `translations/conflicts/Livestream/cbb530ad-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/6156f2b3-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/4aa8de39-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/b932f774-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/f7985e72-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/c960c608-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/d07d3b96-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/e1c7d7a5-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/66484e51-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/804fa3d1-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/bab6fd34-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/4af4f01b-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/321ac6c4-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/68613603-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/1f82db9e-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/27a6fafb-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/ff8f29f4-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/55be38b0-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/bdb19524-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/a7383956-Active Inference podcast #007.1  Variational ecology and the physics of sentient systems  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `72g62XJ-SpA` (episode-token match) | `72g62XJ-SpA.<bcp47>.srt` |
| `translations/conflicts/Livestream/2731e6e1-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/0b6b80ac-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/a1e2564f-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).de.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/e16cb355-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).dut(translated).dut(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/1fbf614e-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).de.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/f8f4c078-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).es.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/7c0ee79e-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).fr.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/60936991-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).it.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/85eaaee0-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ja.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/fc6ceb04-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ko.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/5d830e67-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).nl.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/2d6858d5-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).pt.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/37cac52b-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).ru.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/34b8aa12-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/0b304fac-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).fr.srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/c8c69717-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).ita(translated).ita(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/cd95ff46-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).jpn(translated).jpn(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/52a0b27b-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).kor(translated).kor(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/c4ad96f3-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).por(translated).por(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/353d7290-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).rus(translated).rus(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/99ea30a5-Active Inference podcast #007.2  Variational ecology and the physics of sentient systems  (2019).spa(translated).spa(translated).srt` | rescue-version-conflict:episode-token | `qf4S9bK5VKQ` (episode-token match) | `qf4S9bK5VKQ.<bcp47>.srt` |

#### `Livestream/LiveStream_008` — 63 quarantined, 3 part(s): `kXw1CPRkJCw`, `zG0qP7un91k`, `gv8RuRiZTQA`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/a9767f5b-Active Inference podcast #008.0 “Scaling active inference  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/cf9c5a5f-Active Inference podcast #008.0 “Scaling active inference  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/8dc5befc-Active Inference podcast #008.0 “Scaling active inference  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/b50d6a51-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/adace071-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/3ee95250-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/db8963fd-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/36a67bee-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/0d111a13-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/b45e31a7-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/5a1db8d8-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/3c0b861b-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/a7403ca7-Active Inference podcast #008.0 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/743f4999-Active Inference podcast #008.0 “Scaling active inference  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/e6e474c0-Active Inference podcast #008.0 “Scaling active inference  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/985137fd-Active Inference podcast #008.0 “Scaling active inference  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/6a6bb198-Active Inference podcast #008.0 “Scaling active inference  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/37f43dc1-Active Inference podcast #008.0 “Scaling active inference  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/c6c85035-Active Inference podcast #008.0 “Scaling active inference  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/bae6a316-Active Inference podcast #008.0 “Scaling active inference  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/059bf551-Active Inference podcast #008.0 “Scaling active inference  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `kXw1CPRkJCw` (episode-token match) | `kXw1CPRkJCw.<bcp47>.srt` |
| `translations/conflicts/Livestream/bf039606-Active Inference podcast #008.1 “Scaling active inference  (2019).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/84bea8b1-Active Inference podcast #008.1 “Scaling active inference  (2019).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/9a96ccbf-Active Inference podcast #008.1 “Scaling active inference  (2019).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/c140e6f5-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/6188f792-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/9f0845ff-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/c925b3f8-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/b0e908b8-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/b5853f92-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/4e0c46a2-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/dceec3c5-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/a8beea7d-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/b2f5bfee-Active Inference podcast #008.1 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/ab314a79-Active Inference podcast #008.1 “Scaling active inference  (2019).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/50cb744a-Active Inference podcast #008.1 “Scaling active inference  (2019).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/da92e1f9-Active Inference podcast #008.1 “Scaling active inference  (2019).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/d860d609-Active Inference podcast #008.1 “Scaling active inference  (2019).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/c158bda6-Active Inference podcast #008.1 “Scaling active inference  (2019).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/d09634cc-Active Inference podcast #008.1 “Scaling active inference  (2019).por(translated).por(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/4b85ce4b-Active Inference podcast #008.1 “Scaling active inference  (2019).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/864fd6fb-Active Inference podcast #008.1 “Scaling active inference  (2019).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `zG0qP7un91k` (episode-token match) | `zG0qP7un91k.<bcp47>.srt` |
| `translations/conflicts/Livestream/06d0fffb-Active Inference podcast #008.2 “Scaling active inference  (2019).chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/4d0d3c29-Active Inference podcast #008.2 “Scaling active inference  (2019).chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/929254ad-Active Inference podcast #008.2 “Scaling active inference  (2019).dut(translated).dut(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/b4b36f0a-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).de.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/00f7891b-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).es.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/5a569a1e-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).fr.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/d54b4bc9-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).it.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/05c00928-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ja.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/4d431639-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ko.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/41395a2a-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).nl.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/0f6a8ea8-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).pt.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/9e8086b0-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).ru.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/edd380fa-Active Inference podcast #008.2 “Scaling active inference  (2019).eng(transcribed).eng(transcribed).zh-Hans.srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/9222112d-Active Inference podcast #008.2 “Scaling active inference  (2019).fre(translated).fre(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/05b30570-Active Inference podcast #008.2 “Scaling active inference  (2019).ger(translated).ger(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/471fb4a9-Active Inference podcast #008.2 “Scaling active inference  (2019).ita(translated).ita(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/b1fa461b-Active Inference podcast #008.2 “Scaling active inference  (2019).jpn(translated).jpn(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/e22fc021-Active Inference podcast #008.2 “Scaling active inference  (2019).kor(translated).kor(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/1ee1fc97-Active Inference podcast #008.2 “Scaling active inference  (2019).por(translated).por(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/8f29b6b2-Active Inference podcast #008.2 “Scaling active inference  (2019).rus(translated).rus(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |
| `translations/conflicts/Livestream/a1adaed6-Active Inference podcast #008.2 “Scaling active inference  (2019).spa(translated).spa(translated).srt` | rescue-version-conflict:episode-token | `gv8RuRiZTQA` (episode-token match) | `gv8RuRiZTQA.<bcp47>.srt` |

#### `Livestream/LiveStream_009` — 21 quarantined, 3 part(s): `XnOfWFnN2iI`, `pSWRTkmR8eg`, `XYRKlh2c-ps`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/d07316e6-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/870d0b0e-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/0d00909f-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/17e86f7b-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/5cca6aab-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/ca9cfdfd-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/5045ea25-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/4b8e89c8-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/d8ed26bd-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/d16b1f7f-Active Inference Stream #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/9b3537bb-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/c40d0eac-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/ec796621-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/6c452e81-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/cf3787f5-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/9a9d9db9-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/04bda75f-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/35ed7297-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/1330d7d5-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).por(translated).por(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/4540c8f6-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |
| `translations/conflicts/Livestream/2ebe2d40-Active Inference podcast #009.0 “The Projective Consciousness Model and Phenomenal Selfhood  (2018).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `XnOfWFnN2iI` (episode-token match) | `XnOfWFnN2iI.<bcp47>.srt` |

#### `Livestream/LiveStream_010` — 42 quarantined, 3 part(s): `5DB77oxbABo`, `IGKUS1W25rY`, `3Sg1sAlgQaM`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/d9ca933c-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/fed3bf28-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/4fe379b1-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/1313ff92-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/a1537979-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/d76569b4-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/97c4bc28-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/145dc127-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/9ae46527-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/4949799b-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/389836dc-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/c0274194-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/d9814f45-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/994e42c4-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/bfa880a9-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/1e99adb4-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/3fbfda8f-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/ae124d95-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/a2a2e5e4-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).por(translated).por(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/23ad407b-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/b12b1cc1-ActInfLab Livestream #010.0  A variational approach to scripts  (2020).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `5DB77oxbABo` (episode-token match) | `5DB77oxbABo.<bcp47>.srt` |
| `translations/conflicts/Livestream/0d352347-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/945e7822-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/b9b50a69-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).dut(translated).dut(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0e012d58-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).de.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/346f4355-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).es.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/aa941541-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).fr.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/84c9e227-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).it.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/d8bd5b8a-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ja.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/4b26c280-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ko.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/096404f2-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).nl.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/0ba98ad6-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).pt.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/57bbb778-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).ru.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/44185d38-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).eng(transcribed).eng(transcribed).zh-Hans.srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/55f82364-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).fre(translated).fre(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/baa57ddc-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).ger(translated).ger(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/cbb7451d-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).ita(translated).ita(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/6f2d6706-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).jpn(translated).jpn(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/d02d8787-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).kor(translated).kor(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/8a9c0c8c-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).por(translated).por(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/ad9a58b5-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).rus(translated).rus(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |
| `translations/conflicts/Livestream/4520eb73-ActInfLab Livestream #010.2  A variational approach to scripts  (2020).spa(translated).spa(translated).srt` | multiple-versions-no-dump | `IGKUS1W25rY` (episode-token match) | `IGKUS1W25rY.<bcp47>.srt` |

#### `Livestream/LiveStream_011` — 2 quarantined, 3 part(s): `HSu9sDa6-BQ`, `xCqavxpiw44`, `gx9yAF607ko`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/77f62f5a-ActInfLab Livestream #011.1  Sophisticated Affective Inference Simulating Anticipatory  (2020).chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `xCqavxpiw44` (episode-token match) | `xCqavxpiw44.<bcp47>.srt` |
| `translations/conflicts/Livestream/65e910fb-ActInfLab Livestream #011.1  Sophisticated Affective Inference Simulating Anticipatory  (2020).chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `xCqavxpiw44` (episode-token match) | `xCqavxpiw44.<bcp47>.srt` |

#### `Livestream/LiveStream_013` — 6 quarantined, 3 part(s): `8dPps0qLrp4`, `QG2gOoX4XdA`, `PyyHd4P8dbs`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/6faa5ec9-ActInfLab Livestream #013.0  Cybernetic Big Five Theory with the Free Energy Principle.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `8dPps0qLrp4` (episode-token match) | `8dPps0qLrp4.<bcp47>.srt` |
| `translations/conflicts/Livestream/a043d495-ActInfLab Livestream #013.0  Cybernetic Big Five Theory with the Free Energy Principle.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `8dPps0qLrp4` (episode-token match) | `8dPps0qLrp4.<bcp47>.srt` |
| `translations/conflicts/Livestream/8525161d-ActInfLab Livestream #013.1  Cybernetic Big Five Theory with the Free Energy Principle....chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `QG2gOoX4XdA` (episode-token match) | `QG2gOoX4XdA.<bcp47>.srt` |
| `translations/conflicts/Livestream/71e37330-ActInfLab Livestream #013.1  Cybernetic Big Five Theory with the Free Energy Principle....chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `QG2gOoX4XdA` (episode-token match) | `QG2gOoX4XdA.<bcp47>.srt` |
| `translations/conflicts/Livestream/cf9c2564-ActInfLab Livestream #013.2  Cybernetic Big Five Theory with the Free Energy Principle.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `PyyHd4P8dbs` (episode-token match) | `PyyHd4P8dbs.<bcp47>.srt` |
| `translations/conflicts/Livestream/5ca570be-ActInfLab Livestream #013.2  Cybernetic Big Five Theory with the Free Energy Principle.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `PyyHd4P8dbs` (episode-token match) | `PyyHd4P8dbs.<bcp47>.srt` |

#### `Livestream/LiveStream_014` — 6 quarantined, 3 part(s): `Uheml5XRCWk`, `gQQyd8Hd3AA`, `4Mu8lDqzBog`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/d85d9b1b-ActInfLab Livestream #014.0 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `Uheml5XRCWk` (episode-token match) | `Uheml5XRCWk.<bcp47>.srt` |
| `translations/conflicts/Livestream/a32693ff-ActInfLab Livestream #014.0 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `Uheml5XRCWk` (episode-token match) | `Uheml5XRCWk.<bcp47>.srt` |
| `translations/conflicts/Livestream/8e30875e-ActInfLab Livestream #014.1 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `gQQyd8Hd3AA` (episode-token match) | `gQQyd8Hd3AA.<bcp47>.srt` |
| `translations/conflicts/Livestream/35517ab1-ActInfLab Livestream #014.1 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `gQQyd8Hd3AA` (episode-token match) | `gQQyd8Hd3AA.<bcp47>.srt` |
| `translations/conflicts/Livestream/c7bed6e4-ActInfLab Livestream #014.2 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `4Mu8lDqzBog` (episode-token match) | `4Mu8lDqzBog.<bcp47>.srt` |
| `translations/conflicts/Livestream/f7b4e100-ActInfLab Livestream #014.2 ~ The Math is not the Territory Navigating the Free Energy Principle.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `4Mu8lDqzBog` (episode-token match) | `4Mu8lDqzBog.<bcp47>.srt` |

#### `Livestream/LiveStream_015` — 6 quarantined, 3 part(s): `6Z-6p1XPn8A`, `5VPKmVoRvRY`, `iJp_Tm6Ej68`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/572c1da7-ActInfLab Livestream #015.0 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `6Z-6p1XPn8A` (episode-token match) | `6Z-6p1XPn8A.<bcp47>.srt` |
| `translations/conflicts/Livestream/30d3bea7-ActInfLab Livestream #015.0 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `6Z-6p1XPn8A` (episode-token match) | `6Z-6p1XPn8A.<bcp47>.srt` |
| `translations/conflicts/Livestream/766debe9-ActInfLab Livestream #015.1 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated) (2).chi(translated).srt` | rescue-dest-occupied | `5VPKmVoRvRY` (episode-token match) | `5VPKmVoRvRY.<bcp47>.srt` |
| `translations/conflicts/Livestream/d908e605-ActInfLab Livestream #015.1 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated).chi(translated).srt` | rescue-dest-occupied | `5VPKmVoRvRY` (episode-token match) | `5VPKmVoRvRY.<bcp47>.srt` |
| `translations/conflicts/Livestream/39d17d81-ActInfLab Livestream #015.2 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated) (2).chi(translated).srt` | rescue-dest-occupied | `iJp_Tm6Ej68` (episode-token match) | `iJp_Tm6Ej68.<bcp47>.srt` |
| `translations/conflicts/Livestream/8400397e-ActInfLab Livestream #015.2 ~ “Free-Energy Principle, Computationalism and Realism a Tragedy.chi(translated).chi(translated).srt` | rescue-dest-occupied | `iJp_Tm6Ej68` (episode-token match) | `iJp_Tm6Ej68.<bcp47>.srt` |

#### `Livestream/LiveStream_016` — 4 quarantined, 3 part(s): `i13aBAWuJxk`, `P6LiF4gTfUo`, `93lAa-xEmHY`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/1fbccdfc-ActInfLab Livestream #016.0 “Neural correlates of consciousness under the FEP.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `i13aBAWuJxk` (episode-token match) | `i13aBAWuJxk.<bcp47>.srt` |
| `translations/conflicts/Livestream/28d3a41d-ActInfLab Livestream #016.0 “Neural correlates of consciousness under the FEP.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `i13aBAWuJxk` (episode-token match) | `i13aBAWuJxk.<bcp47>.srt` |
| `translations/conflicts/Livestream/dd03d7b3-ActInfLab Livestream #016.1 “Neural correlates of consciousness under the FEP.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `P6LiF4gTfUo` (episode-token match) | `P6LiF4gTfUo.<bcp47>.srt` |
| `translations/conflicts/Livestream/72a5e866-ActInfLab Livestream #016.1 “Neural correlates of consciousness under the FEP.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `P6LiF4gTfUo` (episode-token match) | `P6LiF4gTfUo.<bcp47>.srt` |

#### `Livestream/LiveStream_017` — 4 quarantined, 3 part(s): `o7sJ-5vFJGk`, `ldg2An-tEIE`, `zF-EUnA-di4`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/dfed8f1c-ActInfLab Livestream #017.0 ~ Information flow in context-dependent hierarchical Bayesian inference.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `o7sJ-5vFJGk` (episode-token match) | `o7sJ-5vFJGk.<bcp47>.srt` |
| `translations/conflicts/Livestream/0ee3981e-ActInfLab Livestream #017.0 ~ Information flow in context-dependent hierarchical Bayesian inference.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `o7sJ-5vFJGk` (episode-token match) | `o7sJ-5vFJGk.<bcp47>.srt` |
| `translations/conflicts/Livestream/d1a70994-ActInfLab Livestream #017.1 ~ Information flow in context-dependent hierarchical Bayesian inference.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `ldg2An-tEIE` (episode-token match) | `ldg2An-tEIE.<bcp47>.srt` |
| `translations/conflicts/Livestream/57aeac9d-ActInfLab Livestream #017.1 ~ Information flow in context-dependent hierarchical Bayesian inference.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `ldg2An-tEIE` (episode-token match) | `ldg2An-tEIE.<bcp47>.srt` |

#### `Livestream/LiveStream_018` — 6 quarantined, 3 part(s): `1z1MHiHiYuM`, `Y8Y4f-SEcsI`, `3iQBiClVHuo`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/d7b7c7eb-ActInfLab Livestream #018.0 ~ The predictive global neuronal workspace A formal act inf model.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `1z1MHiHiYuM` (episode-token match) | `1z1MHiHiYuM.<bcp47>.srt` |
| `translations/conflicts/Livestream/1e41dac7-ActInfLab Livestream #018.0 ~ The predictive global neuronal workspace A formal act inf model.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `1z1MHiHiYuM` (episode-token match) | `1z1MHiHiYuM.<bcp47>.srt` |
| `translations/conflicts/Livestream/cec743cc-ActInfLab Livestream #018.1 ~ The predictive global neuronal workspace A formal act inf model.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `Y8Y4f-SEcsI` (episode-token match) | `Y8Y4f-SEcsI.<bcp47>.srt` |
| `translations/conflicts/Livestream/a6c08020-ActInfLab Livestream #018.1 ~ The predictive global neuronal workspace A formal act inf model.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `Y8Y4f-SEcsI` (episode-token match) | `Y8Y4f-SEcsI.<bcp47>.srt` |
| `translations/conflicts/Livestream/4aea81bf-ActInfLab Livestream #018.2 ~ The predictive global neuronal workspace A formal act inf model.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `3iQBiClVHuo` (episode-token match) | `3iQBiClVHuo.<bcp47>.srt` |
| `translations/conflicts/Livestream/c278a10c-ActInfLab Livestream #018.2 ~ The predictive global neuronal workspace A formal act inf model.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `3iQBiClVHuo` (episode-token match) | `3iQBiClVHuo.<bcp47>.srt` |

#### `Livestream/LiveStream_019` — 6 quarantined, 3 part(s): `1FbOzAJ8CRQ`, `SMQvRspIzpQ`, `z_hArARMQ20`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/6eaf536e-ActInfLab Livestream #019.0 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `1FbOzAJ8CRQ` (episode-token match) | `1FbOzAJ8CRQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/70bdf664-ActInfLab Livestream #019.0 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `1FbOzAJ8CRQ` (episode-token match) | `1FbOzAJ8CRQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/ec8d945f-ActInfLab Livestream #019.1 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `SMQvRspIzpQ` (episode-token match) | `SMQvRspIzpQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/3ba2020f-ActInfLab Livestream #019.1 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `SMQvRspIzpQ` (episode-token match) | `SMQvRspIzpQ.<bcp47>.srt` |
| `translations/conflicts/Livestream/fe69490f-ActInfLab Livestream #019.2 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `z_hArARMQ20` (episode-token match) | `z_hArARMQ20.<bcp47>.srt` |
| `translations/conflicts/Livestream/8b36e885-ActInfLab Livestream #019.2 ~ Deeply Felt Affect The Emergence of Valence in Deep Active Inference.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `z_hArARMQ20` (episode-token match) | `z_hArARMQ20.<bcp47>.srt` |

#### `Livestream/LiveStream_020` — 6 quarantined, 3 part(s): `1VTviUyntt8`, `szCSh8pVEa4`, `q3qBepJf3vA`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/da41c0e7-ActInfLab Livestream #020.0 ~ The Emperor’s New Markov Blankets.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `1VTviUyntt8` (episode-token match) | `1VTviUyntt8.<bcp47>.srt` |
| `translations/conflicts/Livestream/143d2a58-ActInfLab Livestream #020.0 ~ The Emperor’s New Markov Blankets.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `1VTviUyntt8` (episode-token match) | `1VTviUyntt8.<bcp47>.srt` |
| `translations/conflicts/Livestream/5a57fb25-ActInfLab Livestream #020.1 ~ The Emperor’s New Markov Blankets (full upload).chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `szCSh8pVEa4` (episode-token match) | `szCSh8pVEa4.<bcp47>.srt` |
| `translations/conflicts/Livestream/7082330f-ActInfLab Livestream #020.1 ~ The Emperor’s New Markov Blankets (full upload).chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `szCSh8pVEa4` (episode-token match) | `szCSh8pVEa4.<bcp47>.srt` |
| `translations/conflicts/Livestream/7535d433-ActInfLab Livestream #020.2 ~ The Emperor’s New Markov Blankets.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `q3qBepJf3vA` (episode-token match) | `q3qBepJf3vA.<bcp47>.srt` |
| `translations/conflicts/Livestream/e137951b-ActInfLab Livestream #020.2 ~ The Emperor’s New Markov Blankets.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `q3qBepJf3vA` (episode-token match) | `q3qBepJf3vA.<bcp47>.srt` |

#### `Livestream/LiveStream_021` — 4 quarantined, 6 part(s): `z9ZCjd2rqGY`, `MlvyehPDQXg`, `idO34jucRIw`, `PakWPvu07OM`, `mbEqoCV16q4`, `i5WwQ4WXGNo`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/e80cd77c-ActInfLab Livestream #021.04 ~ John Boik.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `PakWPvu07OM` (episode-token match) | `PakWPvu07OM.<bcp47>.srt` |
| `translations/conflicts/Livestream/d238a7ef-ActInfLab Livestream #021.04 ~ John Boik.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `PakWPvu07OM` (episode-token match) | `PakWPvu07OM.<bcp47>.srt` |
| `translations/conflicts/Livestream/2635055c-ActInfLab Livestream #021.2 ~ John Boik.ger(translated) (2).ger(translated).srt` | multiple-versions-no-dump | `i5WwQ4WXGNo` (episode-token ambiguous (2 candidate parts) — verify) | `i5WwQ4WXGNo.<bcp47>.srt` |
| `translations/conflicts/Livestream/6d06ce25-ActInfLab Livestream #021.2 ~ John Boik.ger(translated).ger(translated).srt` | multiple-versions-no-dump | `i5WwQ4WXGNo` (episode-token ambiguous (2 candidate parts) — verify) | `i5WwQ4WXGNo.<bcp47>.srt` |

#### `Livestream/LiveStream_023` — 2 quarantined, 3 part(s): `8JrGE02KzuY`, `PgzQrHSu1CU`, `bjYUbKlfHUo`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/ff2fea04-ActInfLab Livestream #023.2 ~   Embodied skillful performance where the action is.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `bjYUbKlfHUo` (episode-token match) | `bjYUbKlfHUo.<bcp47>.srt` |
| `translations/conflicts/Livestream/8822193e-ActInfLab Livestream #023.2 ~   Embodied skillful performance where the action is.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `bjYUbKlfHUo` (episode-token match) | `bjYUbKlfHUo.<bcp47>.srt` |

#### `Livestream/LiveStream_024` — 6 quarantined, 3 part(s): `Fx7xWUU1MlI`, `a089q9RaI14`, `lqxl8w_JGek`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/5c4684a0-ActInfLab Livestream #024.0 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `Fx7xWUU1MlI` (episode-token match) | `Fx7xWUU1MlI.<bcp47>.srt` |
| `translations/conflicts/Livestream/c96c1ccc-ActInfLab Livestream #024.0 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `Fx7xWUU1MlI` (episode-token match) | `Fx7xWUU1MlI.<bcp47>.srt` |
| `translations/conflicts/Livestream/5e85c8c8-ActInfLab Livestream #024.1 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated) (2).chi(translated).srt` | rescue-dest-occupied | `a089q9RaI14` (episode-token match) | `a089q9RaI14.<bcp47>.srt` |
| `translations/conflicts/Livestream/b50c165e-ActInfLab Livestream #024.1 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated).chi(translated).srt` | rescue-dest-occupied | `a089q9RaI14` (episode-token match) | `a089q9RaI14.<bcp47>.srt` |
| `translations/conflicts/Livestream/e92f4e01-ActInfLab Livestream #024.2 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `lqxl8w_JGek` (episode-token match) | `lqxl8w_JGek.<bcp47>.srt` |
| `translations/conflicts/Livestream/153ebc8b-ActInfLab Livestream #024.2 ~  An empirical evaluation of active inference in multi-armed bandits.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `lqxl8w_JGek` (episode-token match) | `lqxl8w_JGek.<bcp47>.srt` |

#### `Livestream/LiveStream_025` — 2 quarantined, 3 part(s): `4JfGs_m5QHo`, `v0oJvbVuAF0`, `XSYxOt8CRDI`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/e071f27e-ActInfLab Livestream #025.1 ~  The Computational Boundary of a Self.chi(translated) (2).chi(translated).srt` | rescue-dest-occupied | `v0oJvbVuAF0` (episode-token match) | `v0oJvbVuAF0.<bcp47>.srt` |
| `translations/conflicts/Livestream/4969b94d-ActInfLab Livestream #025.1 ~  The Computational Boundary of a Self.chi(translated).chi(translated).srt` | rescue-dest-occupied | `v0oJvbVuAF0` (episode-token match) | `v0oJvbVuAF0.<bcp47>.srt` |

#### `Livestream/LiveStream_026` — 2 quarantined, 3 part(s): `eZlG_J7sPj4`, `1rHz3Ir5v9c`, `SH2v6joMD4k`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/30572852-ActInfLab Livestream #026.1 ~ “Bayesian Mechanics for Stationary Processes”.chi(translated) (2).chi(translated).srt` | rescue-version-conflict:episode-token | `1rHz3Ir5v9c` (episode-token match) | `1rHz3Ir5v9c.<bcp47>.srt` |
| `translations/conflicts/Livestream/e89f67b6-ActInfLab Livestream #026.1 ~ “Bayesian Mechanics for Stationary Processes”.chi(translated).chi(translated).srt` | rescue-version-conflict:episode-token | `1rHz3Ir5v9c` (episode-token match) | `1rHz3Ir5v9c.<bcp47>.srt` |

#### `Livestream/LiveStream_029` — 6 quarantined, 3 part(s): `SNbfAkOokAI`, `Z0fpX5Lpp0Y`, `Z4S5JVoeGBw`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/3f7c9e55-ActInf Livestream #029.0 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `SNbfAkOokAI` (episode-token match) | `SNbfAkOokAI.<bcp47>.srt` |
| `translations/conflicts/Livestream/09cee538-ActInf Livestream #029.0 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `SNbfAkOokAI` (episode-token match) | `SNbfAkOokAI.<bcp47>.srt` |
| `translations/conflicts/Livestream/a12afd3e-ActInf Livestream #029.1 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `Z0fpX5Lpp0Y` (episode-token match) | `Z0fpX5Lpp0Y.<bcp47>.srt` |
| `translations/conflicts/Livestream/abd6e7bb-ActInf Livestream #029.1 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `Z0fpX5Lpp0Y` (episode-token match) | `Z0fpX5Lpp0Y.<bcp47>.srt` |
| `translations/conflicts/Livestream/587ca8bb-ActInf Livestream #029.2 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `Z4S5JVoeGBw` (episode-token match) | `Z4S5JVoeGBw.<bcp47>.srt` |
| `translations/conflicts/Livestream/d4e841aa-ActInf Livestream #029.2 ~ “Active Inferants An Active Inference Framework for Ant Colony Behavior”.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `Z4S5JVoeGBw` (episode-token match) | `Z4S5JVoeGBw.<bcp47>.srt` |

#### `Livestream/LiveStream_030` — 6 quarantined, 3 part(s): `N3WUpVH8-D8`, `5H164LqEwiA`, `VXLNOfkH5Rg`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/25865d3c-ActInf Livestream #030.0 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `N3WUpVH8-D8` (episode-token match) | `N3WUpVH8-D8.<bcp47>.srt` |
| `translations/conflicts/Livestream/dcd5f02d-ActInf Livestream #030.0 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated).chi(translated).srt` | multiple-versions-no-dump | `N3WUpVH8-D8` (episode-token match) | `N3WUpVH8-D8.<bcp47>.srt` |
| `translations/conflicts/Livestream/3b3a4aa3-ActInf Livestream #030.1 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated) (2).chi(translated).srt` | rescue-dest-occupied | `5H164LqEwiA` (episode-token match) | `5H164LqEwiA.<bcp47>.srt` |
| `translations/conflicts/Livestream/707a1c39-ActInf Livestream #030.1 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated).chi(translated).srt` | rescue-dest-occupied | `5H164LqEwiA` (episode-token match) | `5H164LqEwiA.<bcp47>.srt` |
| `translations/conflicts/Livestream/a5bcb5f9-ActInf Livestream #030.2 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `VXLNOfkH5Rg` (episode-token match) | `VXLNOfkH5Rg.<bcp47>.srt` |
| `translations/conflicts/Livestream/a907d754-ActInf Livestream #030.2 ~ “How to count biological minds symbiosis, the free energy principle....chi(translated).chi(translated).srt` | multiple-versions-no-dump | `VXLNOfkH5Rg` (episode-token match) | `VXLNOfkH5Rg.<bcp47>.srt` |

#### `Livestream/LiveStream_040` — 2 quarantined, 3 part(s): `-qZYxSbJ38E`, `NkJKl_yF274`, `Cgo-0UU848M`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/f3763cb4-ActInf Livestream #040.2 ~  A free energy principle for generic quantum systems.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `Cgo-0UU848M` (episode-token match) | `Cgo-0UU848M.<bcp47>.srt` |
| `translations/conflicts/Livestream/786b0e0b-ActInf Livestream #040.2 ~  A free energy principle for generic quantum systems.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `Cgo-0UU848M` (episode-token match) | `Cgo-0UU848M.<bcp47>.srt` |

#### `Livestream/LiveStream_045` — 2 quarantined, 3 part(s): `9MQQKaKEXs0`, `V0l9fOJgbtc`, `S5-jXzhiG18`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/f129deab-ActInf Livestream #045.0 ~  The free energy principle made simpler but not too simple.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `9MQQKaKEXs0` (episode-token match) | `9MQQKaKEXs0.<bcp47>.srt` |
| `translations/conflicts/Livestream/fcff4b17-ActInf Livestream #045.0 ~  The free energy principle made simpler but not too simple.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `9MQQKaKEXs0` (episode-token match) | `9MQQKaKEXs0.<bcp47>.srt` |

#### `Livestream/LiveStream_046` — 4 quarantined, 3 part(s): `skcKoCcAQJI`, `JPsdk7pVa1I`, `7_YNInrALU8`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/Livestream/9aa038e0-ActInf Livestream #046.0 ~  Active inference models do not contradict folk psychology.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `skcKoCcAQJI` (episode-token match) | `skcKoCcAQJI.<bcp47>.srt` |
| `translations/conflicts/Livestream/b3d6c710-ActInf Livestream #046.0 ~  Active inference models do not contradict folk psychology.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `skcKoCcAQJI` (episode-token match) | `skcKoCcAQJI.<bcp47>.srt` |
| `translations/conflicts/Livestream/5768c8a4-ActInf Livestream #046.2 ~  Active inference models do not contradict folk psychology.chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `7_YNInrALU8` (episode-token match) | `7_YNInrALU8.<bcp47>.srt` |
| `translations/conflicts/Livestream/2da9e88f-ActInf Livestream #046.2 ~  Active inference models do not contradict folk psychology.chi(translated).chi(translated).srt` | multiple-versions-no-dump | `7_YNInrALU8` (episode-token match) | `7_YNInrALU8.<bcp47>.srt` |

### Series: `MathStream`


#### `MathStream/MathStream_001` — 19 quarantined, 1 part(s): `1HKjMeEGLyY`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/MathStream/7af94266-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.chi(translated-Simp).chi(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/2bb7cc34-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.chi(translated-Trad) (2).chi(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/caaceba0-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.dut(translated).dut(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/751d61bb-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.fre(translated).fre(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/ab517ece-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.ger(translated).ger(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/b440981e-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.ita(translated).ita(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/793e65a9-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.jpn(translated).jpn(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/6416e6d1-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.kor(translated).kor(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/47d58756-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.por(translated).por(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/f1e88ca2-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.rus(translated).rus(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/d3728931-ActInfLab Livestream MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.spa(translated).spa(translated).srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/dea7707f-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/972d4767-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/f3dc6da4-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/2175a887-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/239c5a10-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/d1d8dd0d-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/55f4df08-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |
| `translations/conflicts/MathStream/f475dc88-ActInfLab MathStream #001.1 ~ Shanna Dobson ~  Emergent Time and Chromatic Types.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `1HKjMeEGLyY` (sole part of the item) | `1HKjMeEGLyY.<bcp47>.srt` |

### Series: `ModelStream`


#### `ModelStream/ModelStream_002` — 22 quarantined, 1 part(s): `UDm0lriAIJw`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/ModelStream/76fc9cf4-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.chi(translated) (2).chi(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/4301b443-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.chi(translated).chi(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/43c783e7-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.dut(translated).dut(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/13413bad-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.fre(translated).fre(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/13f8b914-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.ger(translated).ger(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/e4de4610-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.ita(translated).ita(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/7b54bab1-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.jpn(translated).jpn(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/eef2daec-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.kor(translated).kor(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/d8778594-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.por(translated).por(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/79ab18ab-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.rus(translated).rus(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/48c87648-ActInfLab ModelStream #002.1 ~ Noor Sajid & Philip Ball.spa(translated).spa(translated).srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/e105d18d-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/939c75f7-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/f6e85bb9-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/2882e126-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/9659649e-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/fd85c4cc-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).ko.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/ca9073fc-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/62db4f43-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/72573846-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/693f2328-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).zh-Hans.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/c7d41259-ActInfLab ModelStream #002.1 ~ Noor Sajid _ Philip Ball.eng(transcribed).eng(transcribed).zh-Hant.srt` | superseded-by-dump | `UDm0lriAIJw` (episode-token match) | `UDm0lriAIJw.<bcp47>.srt` |

#### `ModelStream/ModelStream_003` — 22 quarantined, 1 part(s): `G-S-kq42evw`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/ModelStream/647c9947-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.chi(translated) (2).chi(translated).srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/c7deff9a-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.chi(translated).chi(translated).srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/ada81fe4-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.de.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/cbe82196-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.es.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/b702afc2-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.fr.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/ebe98963-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.it.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/b6e58876-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.ja.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/9edf844a-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.kor(translated).kor(translated).srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/3ba55c39-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.nl.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/13ef3e33-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.pt.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/d9c422b8-ActInfLab ModelStream #003.1 ~ Ozan Catal & Tim Verbelen.ru.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/0e512948-ActInfLab ModelStream #003.1 ~ Ozan Catal _ Tim Verbelen.eng(transcribed).eng(transcribed).ko.srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/bc3abb6f-ActInfLab ModelStream #003.1 ~ Ozan Catal _ Tim Verbelen.eng(transcribed).eng(transcribed).zh-Hans.srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/aa9788dc-ActInfLab ModelStream #003.1 ~ Ozan Catal _ Tim Verbelen.eng(transcribed).eng(transcribed).zh-Hant.srt` | superseded-by-dump | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/b80b84f2-ActInfLab ModelStream #003.1.de.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/24235497-ActInfLab ModelStream #003.1.es.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/36c118e1-ActInfLab ModelStream #003.1.fr.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/6b31523d-ActInfLab ModelStream #003.1.it.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/bc42d553-ActInfLab ModelStream #003.1.ja.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/52786855-ActInfLab ModelStream #003.1.nl.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/79826bcf-ActInfLab ModelStream #003.1.pt.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |
| `translations/conflicts/ModelStream/3c442bb5-ActInfLab ModelStream #003.1.ru.srt` | multiple-dump-versions | `G-S-kq42evw` (episode-token match) | `G-S-kq42evw.<bcp47>.srt` |

#### `ModelStream/ModelStream_004` — 22 quarantined, 1 part(s): `uePR4DQv0yI`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/ModelStream/a0d985c8-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.chi(translated) (2).chi(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/a86573ac-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.chi(translated).chi(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/afc76b60-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.dut(translated).dut(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/2340b129-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).de.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/40f7e5da-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).es.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/ebb81924-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).fr.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/37e29d64-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).it.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/130b54f8-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).ja.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/57e2371d-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).ko.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/6cba54e3-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).nl.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/54eaa120-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).pt.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/cba19b42-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).ru.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/d10a5610-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).zh-Hans.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/37b8af8f-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.eng(transcribed).eng(transcribed).zh-Hant.srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/9d98c2d5-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.fre(translated).fre(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/f9b753a6-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.ger(translated).ger(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/cbcb5650-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.ita(translated).ita(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/98c4032c-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.jpn(translated).jpn(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/b5020658-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.kor(translated).kor(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/1a4514e6-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.por(translated).por(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/e8336659-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.rus(translated).rus(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |
| `translations/conflicts/ModelStream/8a4b5670-ActInfLab ModelStream #004.1 ~  Implementing Active Inference by Message Passing in a Factor Graph.spa(translated).spa(translated).srt` | superseded-by-dump | `uePR4DQv0yI` (episode-token match) | `uePR4DQv0yI.<bcp47>.srt` |

#### `ModelStream/ModelStream_007` — 1 quarantined, 3 part(s): `dBAx-VDVcPQ`, `skf3sOM-7WI`, `uX8iSoDR83g`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/ModelStream/137bb013-Active Inference ModelStream #007.1 ~ Conor Heins & Daphne Demekas ~ pymdp.es (1).srt` | superseded-by-dump | `skf3sOM-7WI` (episode-token match) | `skf3sOM-7WI.<bcp47>.srt` |

### Series: `MorphStream`


#### `MorphStream/MorphStream_001` — 22 quarantined, 1 part(s): `MzYmdBaJIYc`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.de.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/3738c204-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.es.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.fr.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.it.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ja.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ko.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.nl.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.pt.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ru.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.zh-Hans.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-Transcripts_Captions__mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.zh-Hant.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.de.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.es.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.fr.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.it.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ja.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ko.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.nl.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.pt.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.ru.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.zh-Hans.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |
| `translations/conflicts/MorphStream/cc831bf5-mph001-1_ActInf MorphStream 001.1 ~ David Kappel and Sarah Hamburg.m4a.zh-Hant.srt` | superseded-by-dump | `MzYmdBaJIYc` (episode-token match) | `MzYmdBaJIYc.<bcp47>.srt` |

### Series: `TextbookGroup`


#### `TextbookGroup/ParrPezzuloFriston2022/Cohort_1/Meeting_003` — 2 quarantined, 1 part(s): `8OT2EC-l0N4`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/TextbookGroup/d41d8cd9-ActInf Textbook Group ~ Cohort 1 ~ Meeting 3 (Appendix A + Appendix B + 2nd hour discussion).chi(translated) (2).chi(translated).srt` | multiple-versions-no-dump | `8OT2EC-l0N4` (episode-token match) | `8OT2EC-l0N4.<bcp47>.srt` |
| `translations/conflicts/TextbookGroup/aba8d12d-ActInf Textbook Group ~ Cohort 1 ~ Meeting 3 (Appendix A + Appendix B + 2nd hour discussion).chi(translated).chi(translated).srt` | multiple-versions-no-dump | `8OT2EC-l0N4` (episode-token match) | `8OT2EC-l0N4.<bcp47>.srt` |

#### `TextbookGroup/ParrPezzuloFriston2022/Cohort_1/Meeting_004` — 1 quarantined, 1 part(s): `Z7Z29pu6NnY`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/TextbookGroup/d41d8cd9-ActInf Textbook Group ~ Cohort 1 ~ Meeting 4 (Chapter 2 pt. 1).chi(translated).chi(translated).srt` | byte-identical-extra | `Z7Z29pu6NnY` (episode-token match) | `Z7Z29pu6NnY.<bcp47>.srt` |

#### `TextbookGroup/ParrPezzuloFriston2022/Cohort_1/Meeting_005` — 1 quarantined, 1 part(s): `JJaQ0F81Ucs`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/TextbookGroup/d41d8cd9-ActInf Textbook Group ~ Cohort 1 ~ Meeting 5 (Chapter 2 pt. 2).chi(translated).chi(translated).srt` | byte-identical-extra | `JJaQ0F81Ucs` (episode-token match) | `JJaQ0F81Ucs.<bcp47>.srt` |

#### `TextbookGroup/ParrPezzuloFriston2022/Cohort_1/Meeting_006` — 1 quarantined, 1 part(s): `MXbknE8EZp0`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/TextbookGroup/d41d8cd9-ActInf Textbook Group ~ Cohort 1 ~ Meeting 6 (Chapter 3 pt. 1).chi(translated).chi(translated).srt` | byte-identical-extra | `MXbknE8EZp0` (episode-token match) | `MXbknE8EZp0.<bcp47>.srt` |

#### `TextbookGroup/ParrPezzuloFriston2022/Cohort_1/Meeting_007` — 1 quarantined, 1 part(s): `AKeKLERgmQA`

| On-disk copy (in `translations/conflicts/<Series>/`) | Reason | Likely part | Target naming |
|---|---|---|---|
| `translations/conflicts/TextbookGroup/d41d8cd9-ActInf Textbook Group ~ Cohort 1 ~ Meeting 7 (Chapter 3 pt. 2).chi(translated).chi(translated).srt` | byte-identical-extra | `AKeKLERgmQA` (episode-token match) | `AKeKLERgmQA.<bcp47>.srt` |

</details>
