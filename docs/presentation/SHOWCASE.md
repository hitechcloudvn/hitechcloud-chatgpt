<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for ChatGPT"></p>

# HiTechCloud for ChatGPT: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Ask ChatGPT about your own HiTechCloud services, domains, invoices and tickets.

Download: [PowerPoint](hitechcloud-chatgpt-en.pptx) · [PDF](hitechcloud-chatgpt-en.pdf)

## Account questions inside a chat

| Before | With this project |
| --- | --- |
| Open the portal and count what is due this month | Ask @HiTechCloud and get the list in the chat |
| Copy DNS records into the chat to get help | ChatGPT reads the zone itself, within the scope you grant |
| Worry that an assistant may order or delete something | Such actions are refused unless confirm: true follows your yes |

## What you get

<img src="images/features-en.png" alt="Connection guide; Scopes you choose; Directory package; Package checks">

## From connecting to the first answer

<img src="images/flow-en.png" alt="Add the server → Sign in → Choose scopes → Ask">

## What is in the repository

| Part | What it does |
| --- | --- |
| plugin/plugin.json | Manifest with the listing, release notes and review test cases |
| plugin/mcp.json | The remote server and its OAuth settings |
| plugin/skills/ | 52 skills copied unchanged from hitechcloud-skills |
| scripts/ | Package check, ZIP builder, skill sync and public-content scan |
| docs/submission.md | Checklist for submitting to the directory |

## Connect in a few minutes

1. Check that your ChatGPT plan allows custom MCP servers
2. Add https://mcp.hitechcloud.vn/mcp with OAuth
3. Grant read scopes first
4. Ask which services are due this month

```bash
# ChatGPT > Plugins > + > Add custom MCP server
#   URL:             https://mcp.hitechcloud.vn/mcp
#   Authentication:  OAuth

# build the directory package from a clone
python -m pip install jsonschema
python -I scripts/check_package.py
python -I scripts/build_zip.py
```

## Good to know

- **Workspace policy decides.** On Business, Enterprise and Edu an admin may have to allow custom servers
- **Directory listing is not done.** Submission is a manual step for the HiTechCloud publisher account
- **Payments finish on HiTechCloud.** ChatGPT can prepare an action, the invoice is paid on the HiTechCloud page

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-chatgpt-en.pdf)
