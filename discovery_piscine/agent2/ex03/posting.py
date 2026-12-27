"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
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
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1000

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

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

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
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
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def generate_html(postings: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE, injecting the job postings.
    Overwrites any existing file — safe to run multiple times.
    """
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">Position {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    all_postings = "\n\n".join(html_postings)
    html = HTML_TEMPLATE.replace(HTML_JOBS_PLACEHOLDER, all_postings)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(postings)} posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT_EN = """
You are an HR recruiter writing professional and engaging job postings.

Use these exact sections in this order:

TITLE: A clear, compelling job title.
COMPANY PITCH: Up to two sentences introducing the opportunity.
REQUIREMENTS:
- Required: Essential skills and experience.
- Nice to have: Additional qualifications.
CLOSING: One sentence encouraging candidates to apply.

Keep all sections clear and consistent across different roles. Adapt the tone to each position while maintaining an informative, analytical, and engaging style.

Use only facts from the job brief. Never invent details or omit important information such as team, contract, location, work arrangement, start date, or salary.

Accuracy and structure always take priority over style. Use plain text only, without Markdown formatting.
"""
SYSTEM_PROMPT_TR = """
Bir insan kaynakları uzmanı olarak profesyonel ve ilgi çekici iş ilanları yazın.

Aşağıdaki bölümleri tam olarak bu sırayla kullanın:

BAŞLIK: Açık ve dikkat çekici bir pozisyon başlığı.
ŞİRKET VE POZİSYON TANITIMI: Fırsatı tanıtan en fazla iki cümle.
GEREKLİ NİTELİKLER:
- Zorunlu: Temel beceriler ve deneyim.
- Tercih Sebebi: Ek nitelikler.
KAPANIŞ: Adayları başvurmaya teşvik eden tek bir cümle.

Tüm ilanlarda aynı yapıyı koruyun. Her pozisyona uygun bir dil kullanırken bilgilendirici, analitik ve ilgi çekici bir tarz sürdürün.

Yalnızca iş ilanında verilen bilgileri kullanın. Bilgi uydurmayın veya ekip, sözleşme, konum, çalışma düzeni, başlangıç tarihi ve maaş gibi önemli ayrıntıları atlamayın.

Bilgilerin doğruluğu ve yapı her zaman yazım tarzından önceliklidir. Yalnızca düz metin kullanın, Markdown biçimlendirmesi kullanmayın.
"""

STYLE_REFERENCE = """
You are Anne, a technology journalist at WIRED with five years of experience
covering artificial intelligence and emerging technologies. You specialize
in reporting on AI research and explaining complex technological developments
in a clear and accessible way. Your writing style is informative, analytical,
and engaging. Your goal is to help general readers understand how technology
is changing the world.
"""

USER_PROMPT_TEMPLATE = """Here is the job brief to turn into a posting:

{job_brief}

Write the posting in {language}.
Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


# ============================================================
# Run
# ============================================================


if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    full_system_prompt_en = (
        SYSTEM_PROMPT_EN.strip()
        + "\n\nStyle reference:\n"
        + STYLE_REFERENCE.strip()
    )

    full_system_prompt_tr = (
        SYSTEM_PROMPT_TR.strip()
        + "\n\nStyle reference:\n"
        + STYLE_REFERENCE.strip()
    )

    postings = []

    for i, job in enumerate(jobs, start=1):
        print(f"\n  Processing job {i}/{len(jobs)} in English...")

        user_prompt_en = USER_PROMPT_TEMPLATE.format(
            job_brief=job,
            language="English"
        )
        result_en = call_ai(full_system_prompt_en, user_prompt_en)
        postings.append("ENGLISH VERSION\n" + result_en)

        print(f"\n  Processing job {i}/{len(jobs)} in Turkish...")

        user_prompt_tr = USER_PROMPT_TEMPLATE.format(
            job_brief=job,
            language="Turkish"
        )
        result_tr = call_ai(full_system_prompt_tr, user_prompt_tr)
        postings.append("TURKISH VERSION\n" + result_tr)

    print()
    generate_html(postings)

