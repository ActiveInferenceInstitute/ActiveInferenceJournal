---
name: aii-trace-research-claim
description: "Audit a quantitative claim, theorem, figure, or reported count by following it from a versioned paper to its supporting data, code, declaration, or primary source."
---


# Trace a research claim to its evidence

Start with the exact statement, figure label, or table cell. Record its manuscript version, citation, page or heading, units, conditions, and the population or model to which it refers. Rewrite the claim as something the cited evidence could support or contradict.

## Follow the evidence

1. Open the corresponding versioned source. Find the claim key, code or data producer, and rendered output. Use exact commit paths and artifact digests where available. Record the named model or dataset, runtime, seed, and scope when the claim depends on measurements.
2. Classify support by what you inspected. A published statement verifies attribution. A retained result supports the reported run. A new controlled execution tests reproducibility at the selected revision. A native proof compilation supports the exact declaration under its imported assumptions. Cite the strongest evidence you actually obtained.
3. Check denominator, units, inputs, selection or preprocessing, and assumptions. For a visual result, follow the figure registry to its data and generator and compare what the figure displays with what the caption claims.
4. Inspect contradictions and missing links separately. A missing receipt is an unresolved evidence link. A contradictory reported value warrants a comparison under the exact same conditions and an issue scoped to the discrepancy.

## Write the audit result

Report the claim, exact source edition, evidence type, locator, checked conditions, and a plain-language assessment. Point to the first unresolved link when evidence is partial. A recommendation to rerun the result belongs in the next step, with the `aii-reproduce-artifact` if appropriate.

## Follow one claim through a source boundary

For a figure-caption claim, identify the caption's exact wording, then the registered figure or output and the input run behind its visible data. A matching registered artifact establishes what produced that figure. Check the measured population, units and comparison against the caption before deciding what it supports.

Return a chain with a locator at each step, an explicit label for the evidence you inspected and the first missing or conflicting link. If the registry resolves a figure but the input run is absent, preserve the established figure identity and leave the numerical claim unresolved.

## First check

Trace one quoted figure caption to its registered output and input run. Return the caption locator, experiment scope, and strongest wording justified by the retained run. If the data and generator match but the caption extends the denominator to a wider population, preserve the derivation finding and narrow the claim to the observed population.

## Choose a reference

- [Upstream evidence records by project](references/upstream-receipts.md). Look up claim, formal-proof, finite-calculation, or deposited study records in the source projects.

## Inputs

- Exact claim text or figure identifier
- Public manuscript edition and supporting source

## Expected outputs

- Versioned source-to-claim evidence trail
- Assessment of support, scope, and unresolved links

## Sources

- <https://github.com/ActiveInferenceInstitute/Active_Skillference/blob/8d43314db5930f038a5e6cce377ec5884559c514/docs/guides/quickstart.md>
- <https://github.com/ActiveInferenceInstitute/fep_formal/blob/2c013aaf8797791644d837c5d8396e446cf7b529/ISA.md>
- <https://github.com/ActiveInferenceInstitute/fep_formal/blob/2c013aaf8797791644d837c5d8396e446cf7b529/docs/design/gnn-bridge/README.md>
- <https://github.com/ActiveInferenceInstitute/FEP_Evolution/blob/d17fa377da6127a43fcd21a81638bbfe37209493/README.md>
- <https://github.com/ActiveInferenceInstitute/FieldShifter/blob/8ec2501ba25c100b8163cd53c2376c3b4da65789/RIGHTS.md>
