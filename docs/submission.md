# Submitting HiTechCloud to the OpenAI plugin directory

Reference: https://developers.openai.com/plugins/deploy/submission and
https://developers.openai.com/plugins/plugin-guidelines. This is done by the HiTechCloud publisher
account; nothing here is automated.

| Step | Owner action | Where the package helps |
|---|---|---|
| 1. Identity | Organization owner (or a member with **Apps Management Write**) completes **business verification** for HiTechCloud in platform.openai.com organization settings | `developerName` in `plugin.json` must match the verified identity |
| 2. Upload | platform.openai.com/plugins → **Upload new or existing plugin** → choose the identity → upload `hitechcloud-chatgpt-<version>.zip` from the GitHub Release | ZIP has `plugin.json` at the root, `mcp.json`, skills, icons |
| 3. Metadata & Skills | Wait for checks; if there are findings, **Copy issues**, fix the package in this repo, release, re-upload | `scripts/check_package.py` already enforces the documented limits |
| 4. Connect MCP | **MCPs** → **Connect**: URL `https://mcp.hitechcloud.vn/mcp`, OAuth (CIMD). Complete **domain verification**: serve the exact challenge token as plain text at `https://mcp.hitechcloud.vn/.well-known/openai-apps-challenge` (or on `hitechcloud.vn`), then authorize with a test account | `mcp.json` declares `authorizationUrl`, `tokenUrl`, `client.mode: cimd` |
| 5. Review details | Enter **reviewer credentials** in the dashboard only: a dedicated HiTechCloud test customer with sample services, a test domain with a DNS zone, an unpaid sample invoice and a ticket; it must sign in **without MFA, email/SMS codes or magic links** | Five positive and three negative test cases and release notes are imported from `plugin.json` |
| 6. Demo video | Record the eight test cases with the test account and add the URL (dashboard, or `review.demo_recording_url` in `plugin.json`) | |
| 7. Submit | **Submit for review**, accept the attestations; feedback arrives by email | |
| 8. Publish | After approval choose when to publish; the listing appears in ChatGPT and Codex | |

Notes:

1. The listing URLs (`websiteURL`, `supportURL`, `privacyPolicyURL`, `termsOfServiceURL`) must be
   reachable by OpenAI's checker. hitechcloud.vn sits behind a WAF that can answer 403 to non-browser
   clients; allow OpenAI's fetcher if the metadata check reports them unreachable.
2. ChatGPT redirects to `https://chatgpt.com/connector_platform_oauth_redirect` (stable redirect, because
   the server returns RFC 9207 `iss`) and uses `https://chatgpt.com/oauth/client.json` as its CIMD client
   ID. The HiTechCloud authorization server accepts https redirects of registered/CIMD clients, so no
   allow-list change is needed.
3. Tool changes on the server are rescanned automatically after publication; changes to skills or
   metadata need a new ZIP and review.
4. Keep `review` free of credentials: `test_credentials` and `reviewer_instructions` are rejected in ZIP
   metadata.
