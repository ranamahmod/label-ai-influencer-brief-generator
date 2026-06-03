"""
Label AI Influencer Brief Generator
Generates a complete influencer campaign brief from campaign_inputs.json,
saves it as a markdown file, logs it to Google Sheets, and records locally.
"""

from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any

import anthropic
import gspread
from dotenv import load_dotenv
from google.oauth2.service_account import Credentials

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID", "")
GOOGLE_CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")

MODEL = "claude-sonnet-4-6"
LOG_FILE = Path("briefs_log.json")
OUTPUT_DIR = Path("output")
BRIEF_FILE = OUTPUT_DIR / "brief.md"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

BRIEF_SECTIONS = [
    "Campaign Overview",
    "Target Audience Profile",
    "Content Requirements",
    "Key Messages",
    "Mandatory Inclusions",
    "Dos and Don'ts",
    "Caption Examples",
    "Hashtag Strategy",
    "Deliverables Checklist",
    "Timeline",
    "Compensation and Usage Rights",
]


# ---------------------------------------------------------------------------
# Load inputs
# ---------------------------------------------------------------------------


def load_campaign_inputs(path: str = "campaign_inputs.json") -> dict[str, Any]:
    """Load campaign inputs from JSON file."""
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------


def build_brief_prompt(inputs: dict[str, Any]) -> str:
    """Build the prompt to generate a complete influencer brief."""
    platforms = ", ".join(inputs.get("platforms", []))
    return (
        f"Generate a complete influencer campaign brief for:\n\n"
        f"Brand: {inputs['brand_name']}\n"
        f"Product: {inputs['product']}\n"
        f"Campaign goal: {inputs['campaign_goal']}\n"
        f"Target audience: {inputs['target_audience']}\n"
        f"Budget range: {inputs['budget_range']}\n"
        f"Platforms: {platforms}\n"
        f"Campaign dates: {inputs['campaign_dates']}\n"
        f"Tone: {inputs['tone']}\n\n"
        "Return ONLY valid JSON with exactly these keys:\n"
        "{\n"
        '  "Campaign Overview": "...",\n'
        '  "Target Audience Profile": "...",\n'
        '  "Content Requirements": "...",\n'
        '  "Key Messages": ["message 1", "message 2", "message 3"],\n'
        '  "Mandatory Inclusions": "...",\n'
        '  "Dos and Don\'ts": "...",\n'
        '  "Caption Examples": {\n'
        '    "Instagram": ["example caption 1", "example caption 2"],\n'
        '    "TikTok": ["example caption 1", "example caption 2"]\n'
        "  },\n"
        '  "Hashtag Strategy": "...",\n'
        '  "Deliverables Checklist": "...",\n'
        '  "Timeline": "...",\n'
        '  "Compensation and Usage Rights": "..."\n'
        "}"
    )


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------


def generate_brief(inputs: dict[str, Any]) -> dict[str, Any]:
    """Call Claude and return the structured brief."""
    print("[Claude] Generating influencer brief…")
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

    system_prompt = (
        "You are an experienced influencer marketing strategist. "
        "You create comprehensive, professional campaign briefs that influencers "
        "find clear and easy to follow. Always return valid JSON only."
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=[
            {
                "type": "text",
                "text": system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": build_brief_prompt(inputs)}],
    )

    raw = response.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    brief: dict[str, Any] = json.loads(raw)
    print("[Claude] Brief generated successfully.\n")
    return brief


# ---------------------------------------------------------------------------
# Markdown export
# ---------------------------------------------------------------------------


def section_to_markdown(section: str, content: Any) -> str:
    """Convert a single brief section to markdown text."""
    lines = [f"## {section}\n"]

    if isinstance(content, list):
        lines.extend(f"- {item}" for item in content)
    elif isinstance(content, dict):
        for platform, examples in content.items():
            lines.append(f"\n### {platform}")
            if isinstance(examples, list):
                lines.extend(f"\n> {ex}" for ex in examples)
            else:
                lines.append(str(examples))
    else:
        lines.append(str(content))

    return "\n".join(lines)


def export_markdown(brief: dict[str, Any], inputs: dict[str, Any]) -> None:
    """Write the full brief as a formatted markdown file."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    lines = [
        f"# Influencer Campaign Brief\n",
        f"**Brand:** {inputs['brand_name']}  ",
        f"**Product:** {inputs['product']}  ",
        f"**Campaign Dates:** {inputs['campaign_dates']}  ",
        f"**Generated:** {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}  \n",
        "---\n",
    ]

    for section in BRIEF_SECTIONS:
        content = brief.get(section, "")
        if content:
            lines.append(section_to_markdown(section, content))
            lines.append("\n---\n")

    BRIEF_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"[Export] Brief saved to {BRIEF_FILE}.")


# ---------------------------------------------------------------------------
# Google Sheets
# ---------------------------------------------------------------------------


def get_sheet() -> gspread.Worksheet | None:
    """Return the configured Google Sheet worksheet."""
    if not GOOGLE_SHEET_ID or not Path(GOOGLE_CREDENTIALS_FILE).exists():
        print("[Sheets] Skipping — credentials or Sheet ID missing.")
        return None

    creds = Credentials.from_service_account_file(GOOGLE_CREDENTIALS_FILE, scopes=SCOPES)
    gc = gspread.authorize(creds)
    sheet = gc.open_by_key(GOOGLE_SHEET_ID).sheet1

    existing = sheet.row_values(1)
    if not existing:
        sheet.append_row(
            ["Generated At", "Brand", "Section", "Content"],
            value_input_option="RAW",
        )
    return sheet


def log_to_sheet(
    sheet: gspread.Worksheet | None,
    brief: dict[str, Any],
    inputs: dict[str, Any],
) -> None:
    """Log each brief section as a separate row in the Sheet."""
    if sheet is None:
        return

    generated_at = datetime.utcnow().isoformat() + "Z"
    brand = inputs["brand_name"]

    for section in BRIEF_SECTIONS:
        content = brief.get(section, "")
        if isinstance(content, (list, dict)):
            content_str = json.dumps(content, ensure_ascii=False)
        else:
            content_str = str(content)

        sheet.append_row(
            [generated_at, brand, section, content_str],
            value_input_option="RAW",
        )
        print(f"[Sheets] Logged section: {section}")


# ---------------------------------------------------------------------------
# Local log
# ---------------------------------------------------------------------------


def save_local_log(brief: dict[str, Any], inputs: dict[str, Any]) -> None:
    """Append the generated brief to the local JSON log."""
    existing: list[dict[str, Any]] = []
    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as fh:
            existing = json.load(fh)
    existing.append(
        {
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "campaign_inputs": inputs,
            "brief": brief,
        }
    )
    with open(LOG_FILE, "w", encoding="utf-8") as fh:
        json.dump(existing, fh, indent=2, ensure_ascii=False)
    print(f"[Log] Saved to {LOG_FILE}.")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    print("=== Label AI Influencer Brief Generator ===\n")

    inputs = load_campaign_inputs()
    print(f"[Config] Brand: {inputs['brand_name']}")
    print(f"[Config] Platforms: {', '.join(inputs['platforms'])}")
    print(f"[Config] Dates: {inputs['campaign_dates']}\n")

    brief = generate_brief(inputs)

    # Print each section as it is processed
    for section in BRIEF_SECTIONS:
        content = brief.get(section, "")
        print(f"[Section] {section}")
        if isinstance(content, list):
            for item in content:
                print(f"  - {item}")
        elif isinstance(content, dict):
            for platform, examples in content.items():
                print(f"  {platform}:")
                if isinstance(examples, list):
                    for ex in examples:
                        print(f"    > {ex[:80]}{'...' if len(ex) > 80 else ''}")
        else:
            preview = str(content)
            print(f"  {preview[:120]}{'...' if len(preview) > 120 else ''}")
        print()

    export_markdown(brief, inputs)

    sheet = get_sheet()
    log_to_sheet(sheet, brief, inputs)

    save_local_log(brief, inputs)

    print(f"\n[Done] Influencer brief complete. Markdown at {BRIEF_FILE}.")


if __name__ == "__main__":
    main()
