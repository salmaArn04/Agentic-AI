"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 1000   # Emails must be short: 5 to 8 lines

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_ORIGINAL_PLACEHOLDER = "<!-- ORIGINAL_EMAILS -->"
HTML_NEW_PLACEHOLDER = "<!-- NEW_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
    <h2>Original Emails</h2>
    <div class="emails-list">
        <!-- ORIGINAL_EMAILS -->
    </div>

    <h2>New Version</h2>
    <div class="emails-list">
        <!-- NEW_EMAILS -->
    </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def generate_html(original_emails: list, new_emails: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html with original and new email versions.
    """

    def format_emails(emails):
        html_emails = []

        for i, email_content in enumerate(emails, start=1):
            lines = email_content.split("\n")
            formatted_lines = "\n".join(
                f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
                for line in lines
            )

            html_emails.append(
                f'        <div class="email-card">\n'
                f'            <div class="email-number">Client {i}</div>\n'
                f'{formatted_lines}\n'
                f'        </div>'
            )

        return "\n\n".join(html_emails)

    original_html = format_emails(original_emails)
    new_html = format_emails(new_emails)

    html = HTML_TEMPLATE.replace(HTML_ORIGINAL_PLACEHOLDER, original_html)
    html = html.replace(HTML_NEW_PLACEHOLDER, new_html)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(original_emails)} original email(s) written.")
    print(f"  {len(new_emails)} new email(s) written.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

ORIGINAL_SYSTEM_PROMPT = """
You are a sales representative at a software company.
Your task is to write a personalized, professional outreach email for each prospect based only on their profile.

Follow these rules strictly:
- Address the email to the correct contact by name when provided. If no contact name is available, use a neutral greeting.
- Reference at least 2 specific details from the prospect's profile.
- Use only information explicitly provided in the profile.
- Never invent, assume, or guess any client or company information.
- Do not invent or describe products, services, features, or benefits that are not mentioned in the profile.
- Do not make unsupported promises or claims about what the software company can provide.
- Do not invent meeting durations, dates, or availability.
- If information is missing, leave it out and write around it naturally.
- Keep the email between 5 and 8 lines maximum.
- Always write a complete email with a greeting, a short body, a clear call to action, and a professional closing.
- Never stop in the middle of a sentence or leave the email unfinished.
- Make sure the email sounds natural, relevant, and professional.
"""

NEW_SYSTEM_PROMPT = """
You are a sales representative at a software company.
Your task is to write a personalized, professional outreach email for each prospect based only on their profile.

Follow these rules strictly:

- Address the email to the correct contact by name when provided. If no contact name is available, use a neutral greeting.
- Personalize each email using specific details from the prospect's profile. Avoid generic messages that could be sent to any company.
- Reference at least 2 specific details when enough information is available.
- If the profile contains fewer than 2 usable details, do not invent information just to meet the requirement.
- Use only information explicitly provided in the profile.
- Never invent, assume, or guess any client or company information.
- Client profile information may be outdated or may have changed.
- Do not present potentially outdated information as confirmed current facts.
- When relevant, acknowledge uncertainty naturally using phrases such as "If this is still a priority" or "If your team is still using".
- Do not apologize or add disclaimers about the data.
- Do not invent updated information or assume that past challenges are still happening.
- Never invent or describe products, services, features, capabilities, or benefits that are not explicitly provided in the profile.
- Do not claim that the software company has helped other clients or has specific expertise unless the profile explicitly states this.
- If the profile does not describe the company's products or capabilities, do not make claims about what its software or solutions can do.
- Focus on the prospect's documented challenges rather than making claims about the software company's abilities.
- If information is missing, leave it out and write around it naturally.
- If the profile is incomplete, write a brief, polite email that asks about the prospect's current priorities without mentioning missing CRM data or inventing details.
- Never invent a sender's name, job title, company name, or contact information. Use placeholders such as [Your Name] and [Your Title].
- Do not claim that the company's products or services can solve, improve, reduce, streamline, or address a client problem unless that specific capability is explicitly stated in the profile.
- Do not use hypothetical claims to imply unverified product benefits. Words such as "could", "might", and "may" do not make unsupported claims acceptable.
- Keep the email between 5 and 8 non-empty lines, excluding the signature placeholders.
- Do not add unnecessary blank lines between sentences.
- Always write a complete email with a greeting, a short body, a clear call to action, and a professional closing.
- Do not invent meeting durations, dates, or availability.
- Never stop in the middle of a sentence or leave the email unfinished.
- Make sure every email sounds natural, relevant, and professional.
- Return only the email. Do not include explanations or commentary.
- When client information may be outdated, use conditional language to acknowledge uncertainty naturally instead of presenting it as a confirmed current fact.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    original_results = []
    new_results = []

    for client in clients:
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)

        original_result = call_ai(ORIGINAL_SYSTEM_PROMPT, user_prompt)
        original_results.append(original_result)

        new_result = call_ai(NEW_SYSTEM_PROMPT, user_prompt)
        new_results.append(new_result)

    generate_html(original_results, new_results)