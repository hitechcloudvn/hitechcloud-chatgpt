#!/usr/bin/env python3
"""Validate the ChatGPT plugin package in plugin/ against the rules for the OpenAI plugin directory.

1. plugin.json against the official Agent Plugins JSON Schema; mcp.json against the Agent Plugins MCP
   schema (per-server `extensions` validated with the 1.1.0 definition, because OpenAI's documented
   1.0.0 format carries `extensions["com.openai"].auth` that the strict 1.0.0 schema does not list).
2. Listing metadata (`extensions["com.openai"].interface`): required fields, limits, icons.
3. Remote MCP auth for public submission: oauth with authorizationUrl, tokenUrl and a client mode;
   no static headers, API keys or secrets (https://developers.openai.com/plugins/deploy/submission).
4. Review material: exactly five positive and three negative test cases, release notes,
   no hooks or app references, onboarding skill exists.
5. Skills: every skills/<name>/SKILL.md has name + description frontmatter matching the folder.

Requires `jsonschema` (pip install jsonschema).
"""

from __future__ import annotations

import json
import re
import struct
import sys
import urllib.request
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugin"
SCHEMA_RE = re.compile(r"^https://agent-plugins\.org/schemas/(\d+\.\d+\.\d+)/(plugin|mcp)\.schema\.json$")
HTTPS_FIELDS = ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL")
errors: list[str] = []
_schemas: dict[str, dict] = {}


def fail(msg: str) -> None:
    errors.append(msg)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def load(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{rel(path)}: invalid JSON ({err})")
        return None


def schema(url: str) -> dict:
    if url not in _schemas:
        req = urllib.request.Request(url, headers={"User-Agent": "hitechcloud-plugin-check"})
        with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 (fixed https host)
            _schemas[url] = json.loads(resp.read())
    return _schemas[url]


def validate_schema(path: Path, data: dict, kind: str) -> None:
    url = data.get("$schema", "")
    m = SCHEMA_RE.match(url)
    if not m or m.group(2) != kind:
        fail(f"{rel(path)}: $schema must be an Agent Plugins {kind} schema URL, got {url!r}")
        return
    validator = jsonschema.Draft202012Validator(schema(url))
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        where = "/".join(str(p) for p in err.path) or "(root)"
        fail(f"{rel(path)}: {where}: {err.message}")


def png_size(path: Path) -> tuple[int, int] | None:
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def check_asset(plugin_dir: Path, value: str, field: str) -> None:
    if not value.startswith("./"):
        fail(f"{field}: path must start with ./ ({value})")
        return
    path = (plugin_dir / value).resolve()
    if plugin_dir.resolve() not in path.parents or not path.is_file():
        fail(f"{field}: {value} does not exist inside the plugin")
        return
    size = png_size(path)
    if size and (size[0] != size[1] or size[0] < 48):
        fail(f"{field}: {value} must be square and at least 48x48 (is {size[0]}x{size[1]})")


def check_interface(plugin_dir: Path, iface: dict) -> None:
    limits = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
    for key, limit in limits.items():
        value = iface.get(key)
        if not isinstance(value, str) or not value.strip():
            fail(f"interface.{key} is required")
        elif len(value) > limit:
            fail(f"interface.{key} is longer than {limit} characters")
    if not iface.get("category"):
        fail("interface.category is required")
    for key in HTTPS_FIELDS:
        if not str(iface.get(key, "")).startswith("https://"):
            fail(f"interface.{key} must be an https URL")
    prompts = iface.get("defaultPrompt", [])
    prompts = [prompts] if isinstance(prompts, str) else prompts
    if len(prompts) > 3 or any(len(p) > 128 for p in prompts):
        fail("interface.defaultPrompt: at most 3 prompts of at most 128 characters")
    for key in ("brandColor", "brandColorDark"):
        if key in iface and not re.fullmatch(r"#[0-9A-Fa-f]{6}", iface[key]):
            fail(f"interface.{key} must be #RRGGBB")
    for key in ("composerIcon", "logo", "composerIconDark", "logoDark"):
        if key in iface:
            check_asset(plugin_dir, iface[key], f"interface.{key}")
    for key in ("composerIcon", "logo"):
        if key not in iface:
            fail(f"interface.{key} is required for Codex packages")


def check_skills(plugin_dir: Path) -> int:
    count = 0
    for skill in sorted((plugin_dir / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        fields = dict(re.findall(r"^(name|description):\s*(.+)$", m.group(1), re.M)) if m else {}
        if fields.get("name") != skill.parent.name or not fields.get("description"):
            fail(f"{rel(skill)}: frontmatter needs name == folder name and a description")
        count += 1
    return count


def check_auth(name: str, server: dict) -> None:
    auth = server.get("extensions", {}).get("com.openai", {}).get("auth")
    where = f"mcp.json: {name}"
    if not isinstance(auth, dict):
        fail(f"{where}: extensions['com.openai'].auth is required for public submission")
        return
    if auth.get("type") not in {"oauth", "mixed"}:
        fail(f"{where}: auth.type must be oauth (the server requires sign-in)")
    for key in ("authorizationUrl", "tokenUrl"):
        if not str(auth.get(key, "")).startswith("https://"):
            fail(f"{where}: auth.{key} must be an https URL")
    client = auth.get("client", {})
    mode = client.get("mode")
    if mode not in {"provided", "dcr", "cimd"}:
        fail(f"{where}: auth.client.mode must be provided, dcr or cimd")
    if mode in {"dcr", "cimd"} and set(client) != {"mode"}:
        fail(f"{where}: for dcr and cimd the client object holds only mode")
    if mode == "dcr" and not str(auth.get("registrationUrl", "")).startswith("https://"):
        fail(f"{where}: auth.registrationUrl is required for dcr")
    if mode == "provided" and not client.get("clientId"):
        fail(f"{where}: auth.client.clientId is required for provided")
    for key in ("clientSecret", "client_secret", "privateKey"):
        if key in client or key in auth:
            fail(f"{where}: never put {key} in the package")


def check_review(openai: dict) -> None:
    for key in ("apps", "hooks"):
        if key in openai:
            fail(f"plugin.json: extensions['com.openai'].{key} cannot be submitted")
    review = openai.get("review", {})
    cases = review.get("test_cases", {})
    positive, negative = cases.get("positive", []), cases.get("negative", [])
    if len(positive) != 5 or len(negative) != 3:
        fail(f"review.test_cases: need exactly 5 positive and 3 negative (have {len(positive)}/{len(negative)})")
    for case in positive:
        for key in ("description", "prompt", "tools_triggered", "expected_behavior"):
            if not case.get(key):
                fail(f"review positive case {case.get('description', '?')!r}: {key} is required")
    for case in negative:
        for key in ("description", "prompt"):
            if not case.get(key):
                fail(f"review negative case: {key} is required")
    for banned in ("test_credentials", "reviewer_instructions"):
        if banned in review:
            fail(f"review.{banned} is rejected in ZIP metadata; enter it in the dashboard")
    publication = openai.get("publication", {})
    if not publication.get("release_notes"):
        fail("publication.release_notes is required for MCP review")
    for locale, text in (publication.get("translations") or {}).items():
        if text.get("subtitle") and len(text["subtitle"]) > 30:
            fail(f"publication.translations.{locale}.subtitle is longer than 30 characters")
        if text.get("description") and len(text["description"]) > 4000:
            fail(f"publication.translations.{locale}.description is longer than 4000 characters")
    skill = openai.get("onboardingSkill")
    if skill and not (PLUGIN_DIR / skill).is_file():
        fail(f"onboardingSkill {skill} does not exist")


def main() -> int:
    manifest = load(PLUGIN_DIR / "plugin.json") or {}
    validate_schema(PLUGIN_DIR / "plugin.json", manifest, "plugin")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        fail("plugin.json: version must be semantic (x.y.z)")
    if (ROOT / "VERSION").read_text().strip() != manifest.get("version"):
        fail("VERSION and plugin.json version differ")
    if len(manifest.get("keywords", [])) > 25:
        fail("plugin.json: at most 25 keywords")
    openai = manifest.get("extensions", {}).get("com.openai", {})
    check_interface(PLUGIN_DIR, openai.get("interface", {}))
    check_review(openai)

    mcp_path = PLUGIN_DIR / "mcp.json"
    mcp = load(mcp_path) or {}
    stripped = json.loads(json.dumps(mcp))
    ext_schema = schema("https://agent-plugins.org/schemas/1.1.0/mcp.schema.json")["$defs"]["extensions"]
    for name, server in stripped.get("mcpServers", {}).items():
        ext = server.pop("extensions", None)
        if ext is not None:
            for err in jsonschema.Draft202012Validator(ext_schema).iter_errors(ext):
                fail(f"mcp.json: {name}.extensions: {err.message}")
    validate_schema(mcp_path, stripped, "mcp")
    servers = mcp.get("mcpServers", {})
    if len(servers) != 1:
        fail("mcp.json: declare exactly one remote MCP server (only one can be connected per plugin)")
    for name, server in servers.items():
        if server.get("type") != "streamable-http" or not str(server.get("url", "")).startswith("https://"):
            fail(f"mcp.json: {name} must be a streamable-http server with an https url")
        if server.get("headers"):
            fail(f"mcp.json: {name}: public submissions do not support static headers")
        check_auth(name, server)
    if (PLUGIN_DIR / "hooks").exists() or (PLUGIN_DIR / ".app.json").exists():
        fail("plugin/: hooks and .app.json cannot be submitted")
    print(f"plugin: {check_skills(PLUGIN_DIR)} skills")

    for msg in errors:
        print(f"ERROR: {msg}", file=sys.stderr)
    if errors:
        return 1
    print("ChatGPT plugin package checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
