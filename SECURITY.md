# Security policy

## Project status

Project Sidecar published a Linux source prerelease on December 6, 2026. Its signed index expired December 13. Wait for an update to the [verification notice](docs/release-verification.md) before installing. Network discovery, distributed workers, remote management, and external workload execution are not generally available. Documentation of these plans is not evidence that they are implemented or secure.

## Reporting a vulnerability

Please report suspected security vulnerabilities privately. If GitHub private vulnerability reporting is enabled for this repository, use **Security → Advisories → Report a vulnerability**:

https://github.com/Zombiekilla25/project-sidecar/security/advisories/new

If that private reporting path is unavailable, contact the repository maintainer through the maintainer's GitHub profile and request a private disclosure channel. Do not post exploit details, credentials, personal data, or unredacted logs in a public issue or pull request.

Before this policy is treated as operational, maintainers should verify private reporting is enabled or publish a monitored private security contact and update this file.

A useful report includes the affected commit or release, affected component, a concise impact description, and safe reproduction steps. Remove secrets, wallet data, private keys, host identifiers, and unrelated personal information. Do not access systems or data without authorization, disrupt services, or test against production devices or networks.

The project will coordinate a fix and disclosure with the reporter. No fixed response or remediation deadline is promised while the project is in development. Supported release versions and security-update periods will be stated with a future public release.

## Release integrity

Use only release artifacts published by the project through its approved release channel. Verify the published checksum and signature when provided. Do not install an internal candidate or enable network features that have not passed their release gates.
