# Security architecture and threat model

**Status: requirements milestone; not a security certification.** This document defines mandatory design and qualification requirements for future networked, distributed, and remotely managed Sidecar features. No implementation or qualification claim follows from listing a control here.

This milestone is a release gate before enabling public distributed management. It is not a new gate for the immediate local Linux Pearl beta, which remains the P0 release priority and must retain its own fail-closed package and installation requirements.

## Security objectives

Sidecar must minimize risk to users' computers, credentials, data, and networks while coordinating authorized heterogeneous devices. The system must remain secure when the network is hostile, a worker or coordinator is compromised, or a workload provider is malicious. Discovery is informational and never authorizes execution.

## Assets and trust boundaries

Protect:

- Device identity, enrollment credentials, private keys, tokens, and update-signing trust.
- Job contracts, freshness data, leases, workload inputs, outputs, and verifier decisions.
- User files, wallet secrets, credentials, unrelated network devices, and host configuration.
- CPU, GPU, FPGA, memory, storage, network capacity, power, and thermal headroom.
- Audit records and any telemetry that could reveal device, user, or network information.

Trust boundaries include the local coordinator-to-worker channel, discovery-to-enrollment transition, worker-to-workload-provider process boundary, verifier-to-result acceptance boundary, privileged setup/update actions, dashboard control plane, and any optional external telemetry destination. LAN membership, discovery responses, shared subnets, and prior successful jobs are not trust credentials.

## Threat actors and scenarios

| Threat | Required defenses and qualification evidence |
| --- | --- |
| Compromised worker returns forged, stale, duplicated, or cross-job results | Bind versioned jobs and results to authenticated device identity, unique lease, generation, target, and freshness data. Reject replay, expiry, duplicate, and wrong-context results. Independently verify each accepted result. Test a compromised worker that sends arbitrary bytes and validly signed but stale responses. |
| Compromised coordinator enrolls devices, steals credentials, or assigns unsafe work | Require user-approved enrollment on each device, explicit least-privilege workload permissions, bounded resource leases, local safety enforcement, audit records, and a local emergency stop. Test coordinator compromise without allowing arbitrary commands or bypass of worker-local policy. |
| Unauthorized enrollment or spoofed discovery | Use opt-in discovery limited to user-authorized network scopes. Discovery never grants access. Require explicit approval, unique device identity, and mutual authentication before any job or inventory access. Test spoofed, replayed, and unsolicited enrollment messages. |
| Credential theft, interception, or peer impersonation | Use maintained cryptographic libraries and established mutually authenticated encrypted protocols. Protect keys with OS-supported credential storage and least privilege. Support credential rotation and prompt revocation. Test expired, revoked, mismatched, and stolen-credential cases. Do not invent cryptographic protocols. |
| Replay, downgrade, malformed, oversized, or reordered messages | Version and authenticate protocol envelopes; bind nonces, sequence/generation, lease, expiry, peer identity, and algorithm/provider identity. Enforce strict size, parsing, timeout, and state-machine limits. Fuzz parsers and exercise downgrade, replay, fragmentation, duplicate, and reordering cases. |
| Malicious or compromised workload provider, including external AI/paid-compute inputs | Isolate provider processes with narrow filesystem, device, network, syscall, and resource permissions. Do not expose user files, wallet secrets, coordinator credentials, or unrelated devices. Test hostile inputs, escape attempts, resource exhaustion, and stop behavior in an authorized sandbox. |
| Dependency compromise or malicious software update | Pin and audit dependencies, produce source/build provenance, sign releases and update metadata, verify signatures before installation/update, and define rollback/revocation. Test tampering, wrong signer, downgrade, partial update, and recovery. |
| Firewall or host-security weakening | Never disable firewalls automatically, configure UPnP, open broad inbound ports, disable endpoint protection, or add broad security exclusions. Require a documented, narrow, user-approved exception only if a future feature demonstrates that it is necessary. Test the default installation with inbound access blocked. |
| Privacy leakage through logs or telemetry | Keep telemetry local by default. Require explicit consent before external reporting. Sanitize credentials, wallet data, IPs, machine identifiers, personal paths, and private workload contents from logs. Test redaction with seeded secrets and verify opt-out behavior. |
| Resource abuse or unsafe recovery | Let users set device and workload limits. Enforce thermal protection, bounded memory/CPU/GPU use, leases, cancellation, and an emergency stop locally. Verify that worker loss, coordinator loss, malformed jobs, and update failure return devices to a safe idle state. |

## Mandatory architecture

Future network-capable features must:

- Be secure by default and use zero-trust assumptions between devices.
- Operate local-first without requiring a public inbound Internet service.
- Make discovery opt-in and constrain it to explicitly authorized network scopes.
- Require explicit user-approved enrollment; never execute on an unenrolled device.
- Assign each device a unique identity and use mutually authenticated encrypted connections, with credential rotation and revocation.
- Apply least privilege to services and narrowly scope workload permissions.
- Provide no unrestricted remote shell, arbitrary remote command API, or automatic credential discovery.
- Never automatically disable a firewall, configure UPnP, or weaken system-wide security.
- Use versioned, authenticated job contracts with freshness, expiry, and replay protection.
- Sign software releases and verify updates before applying them.
- Store credentials using protected platform facilities and keep audit logs sanitized.
- Enforce user-controlled resource limits, thermal safeguards, graceful cancellation, and local emergency stop.
- Isolate externally supplied AI, paid-compute, and other untrusted workloads from personal files, wallet secrets, and unrelated network devices.
- Keep telemetry local unless the user explicitly consents to external reporting.

## Compatibility review of current public design records

This is a bounded review of the current public repository documentation and GitHub milestones, not an audit of private worktrees or a whole-system security assessment.

| Area | Public evidence reviewed | Compatibility assessment |
| --- | --- | --- |
| Mutual TLS / encrypted peer identity | The distributed proving milestone (#13) requires authenticated enrolled workers, but the public record reviewed does not specify or demonstrate mutual TLS, identity issuance, rotation, revocation, or adversarial tests. | Requirement remains open; do not claim mTLS is implemented or qualified. |
| HMAC or other message authentication | No public protocol specification or end-to-end test evidence was found in the reviewed documents/issues establishing key management, message scope, freshness, or replay defense. | Not enough evidence to assess compatibility. Prefer the mutually authenticated channel and a versioned authenticated contract; review any HMAC use as a component, not as a replacement for peer identity. |
| Worker enrollment and discovery | Issue #14 describes opt-in discovery and explicit enrollment but is closed with unchecked acceptance items. | Requirements align in part; closed issue state does not establish implementation. Reconcile or replace tracking before development. |
| Job leases and freshness | The public safety model documents generation-bound, fresh renewal for the FPGA runtime. This is useful precedent but is not evidence that distributed network-worker leases bind peer identity, workload, expiry, replay state, and results end to end. | Reuse the explicit ownership/freshness concepts only after protocol-specific review and adversarial qualification. |
| Proof/result verification | Existing mining and FPGA records require reference comparison or independent proof verification. The distributed proving milestone (#13) also requires independent verification. | Correctness verification is necessary but does not authenticate a worker, protect the channel, isolate workloads, or secure updates. Qualify the whole result lifecycle. |
| Dashboard / remote management | Issue #19 describes read-only-first monitoring and later authenticated controls, but is closed with unchecked acceptance items. | Keep remote controls disabled until the worker, authorization, audit, recovery, and security-review gates pass. |

The current public materials therefore do not establish an integrated secure distributed-management implementation. Existing component tests, local fixtures, or mining proof checks cannot be used to declare the complete platform secure.

## Required security qualification before network management

Before enabling distributed execution, worker enrollment, or dashboard controls:

1. Publish reviewed protocol and data-flow specifications, including identity issuance, rotation, revocation, job/result binding, downgrade behavior, and threat boundaries.
2. Complete component reviews for channel authentication, enrollment, lease state, workload isolation, update integrity, and telemetry consent.
3. Run adversarial tests in controlled, authorized environments against compromised coordinators/workers, stolen/revoked credentials, unauthorized enrollment, replay, malformed messages, hostile providers, dependency tampering, malicious updates, and recovery failures.
4. Demonstrate least-privilege execution, local safety enforcement, no-public-inbound operation, explicit emergency stop, and safe idle restoration.
5. Obtain an independent security review; track and resolve findings before enabling public distributed management.
6. Publish the supported security contact, response process, release-signing and update-verification instructions before public network feature release.

The local Linux Pearl beta remains independent of this future network-security qualification. Do not add network-management features to the beta solely to satisfy this milestone.
