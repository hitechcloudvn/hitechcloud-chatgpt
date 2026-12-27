# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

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

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-chatgpt/releases/tag/v0.1.0
