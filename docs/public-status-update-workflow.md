# Public project-status update workflow

Use this checklist when a verified milestone materially changes the project's public status.

## Update set

1. Add a dated milestone note under `docs/milestones/` with the source/release identity, test method, result, sample size, limitations, and remaining gate.
2. Update the README's short status table and roadmap. Keep detailed logs and long historical sequences in milestone documents.
3. Add a concise entry to `CHANGELOG.md` that points to the new milestone note.
4. Update GitHub issue #3 with a short summary and link to the documentation PR or report. Use issue #4 for Quantus-specific evidence when appropriate.
5. Keep the documentation change in a reviewable PR. Do not edit `main` directly; merge only after review.

## Evidence labels

For every result, state whether it is CPU, GPU, simulation, routed implementation, or physical hardware. Name the exact candidate/release when relevant. Include the tested workload and sample count. Distinguish local verifier/peer/RegressionNet acceptance from public pool shares and canonical block acceptance. Label projections as estimates and include their assumptions.

## Public-safety review

Before requesting review, confirm:

- The Project Sidecar logo remains first in the README.
- Links and dates resolve; README status agrees with the milestone and changelog.
- There are no credentials, machine-local paths, private hostnames, raw logs, restricted source, native binaries, or unapproved bitstreams.
- Compile compatibility, simulation, routed timing, silicon qualification, public acceptance, and redistribution permission remain separate claims.
- No install or mining command is presented as supported unless the exact release has cleared its documented gates.

Update the homepage for a material evidence or readiness change, not for every intermediate experiment. Preserve old milestone pages and state which newer evidence supersedes them.
