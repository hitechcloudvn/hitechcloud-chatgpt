# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.4.2] - 2026-12-29

### Changed

1. Skills re-vendored from hitechcloud-skills v0.4.2: `hitechcloud-vdb-mariadb` links all 33 vDB MariaDB
   repositories through the vdb-mariadb-ecosystem index and a new `references/repositories.md`.

## [0.4.1] - 2026-12-29

### Changed

1. Skills re-vendored from hitechcloud-skills v0.4.1: `hitechcloud-vdb-mariadb` links every
   vdb-mariadb repository that exists today (agent-kit, vector-rag-vi, migrate, slow-query-advisor).

## [0.4.0] - 2026-12-29

### Changed

1. Skills re-vendored from hitechcloud-skills v0.4.0: `hitechcloud-mcp` matches the live customer MCP
   server (461 tools in 13 groups on 2026-12-29: account, User API, registrar, managed DNS, legal,
   eContract, eInvoice, Helpdesk, Pay Connect, eKYC, Private PKI, Status Page, Email Hybrid), states that
   the server speaks Streamable HTTP only (no SSE endpoint; `mcp-remote` bridge for SSE/stdio-only
   clients) and adds token and bridge configuration examples.
2. New skill `hitechcloud-vdb-mariadb`: vDB MariaDB with MariaDB 11.8 LTS, 11.4 LTS and 10.11 LTS,
   MariaDB Vector on 11.8, the official MariaDB AI Plugins (https://ai-plugins.mariadb.org/) and the
   vdb-mariadb-* repositories.
3. `hitechcloud-panel` notes HiTechCloud Panel 4.3.4 as the current release (newest always at
   https://get.panel.hitechcloud.vn/version; installs only from GitHub Releases of hitechcloud-panel-releases).

### Removed

1. Skill `hitechcloud-mcp-admin` (staff guidance is not part of the public skills).

## [0.3.4] - 2026-12-28

### Changed

1. Skills re-vendored from hitechcloud-skills v0.3.4: `hitechcloud-panel` drops the "Download mirror" row;
   HiTechCloud Panel 4.3.4 installs and updates only from GitHub Releases of
   https://github.com/hitechcloudvn/hitechcloud-panel-releases (`panel-v*`, `cli-v*`; newest version at
   https://get.panel.hitechcloud.vn/version) with `bash <(curl -fsSL https://get.panel.hitechcloud.vn)`;
   the private-mirror setting is removed and ClamAV uses the official signature source.

## [0.3.3] - 2026-12-28

### Changed

1. Skills re-vendored from hitechcloud-skills v0.3.3: `hitechcloud-panel` now lists every HiTechCloud Panel
   host under `panel.hitechcloud.vn` (site and docs, installer `get.`, packages
   https://packages.panel.hitechcloud.vn, mirror `mirrors.`, IP lookup `ip.`), the new Ed25519 release key
   `a75d0fef44427f5c` from Panel 4.3.2 (servers on CLI 4.0.1 to 4.3.1 re-run
   `bash <(curl -fsSL https://get.panel.hitechcloud.vn)` once) and the RPM/DEB package repository.

## [0.3.1] - 2026-12-27

### Changed

1. Skills re-vendored from hitechcloud-skills v0.3.1: `hitechcloud-panel` now gives the official install
   command `bash <(curl -fsSL https://get.panel.hitechcloud.vn)` (verifies signature and checksums first).

## [0.3.0] - 2026-12-27

### Changed

1. Skills re-vendored from hitechcloud-skills v0.3.0: 52 skills. New `hitechcloud-panel` (HiTechCloud Panel
   plans and prices, ordering on my.hitechcloud.vn, `hitechcloudcli license <key>`, signed builds in
   hitechcloud-panel-releases); Terraform provider v1.3.1 with GPG-signed releases; OTE sandbox simulated
   calls in `hitechcloud-user-api`; Gmail/Outlook sign-in with HiTechCloud ID in `hitechcloud-mail`;
   Kotlin, Swift and Dart in the SDK skills (from v0.2.2).

## [0.2.0] - 2026-12-27

### Changed

1. Skills re-vendored from hitechcloud-skills v0.2.1: 51 skills (was 9), adding the ecosystem map,
   core and product SDKs, Laravel/Rust/Go/webhooks, reseller modules, Terraform, CLI, HiTechCloud Mail,
   AI client plugins and staff MCP rules; Terraform provider v1.3.0.

## [0.1.1] - 2026-12-27

### Changed

1. Skills re-vendored from hitechcloud-skills v0.1.2 (User API base URLs include `/api`).
2. `scripts/scan_public.py` uses generic rules (no IPv4 literals, no internal or staff-only hosts)
   instead of listing specific addresses.

## [0.1.0] - 2026-12-27

### Added

1. Step-by-step guide (English and Vietnamese) to connect `https://mcp.hitechcloud.vn/mcp` to ChatGPT as a
   custom MCP server with OAuth (CIMD, no client registration needed).
2. Plugin package `plugin/` for the OpenAI plugin directory: Agent Plugins `plugin.json` with listing,
   onboarding skill, five positive and three negative review cases, commerce declaration, release notes
   and a Vietnamese translation; `mcp.json` with `auth.type: oauth` and `client.mode: cimd`; nine Agent
   Skills from hitechcloud-skills v0.1.1; icons.
3. `scripts/check_package.py` (official schemas and submission rules) and `scripts/build_zip.py`
   (reproducible upload ZIP), submission checklist in `docs/`.
4. CI: package checks, ZIP build, live OAuth metadata comparison, skills drift check, public-content scan
   and gitleaks. Releases attach the upload ZIP and SHA256SUMS.

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.3.4...HEAD
[0.3.4]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.3.3...v0.3.4
[0.3.1]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/releases/tag/v0.1.0
