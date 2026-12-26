# SKILLS.md — HR Recruiter

## Chosen Approach

Using a system prompt provides clear and fixed instructions about the AI's role and response format. Test A produced different outputs, while Test B produced the same result in all three attempts. This consistency is important when processing many candidate profiles.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose this format because labeled fields provide a consistent structure that is easier for ATS software to parse and extract.

---

## First Card

**System prompt used in profile.py:**

```
You are a professional HR Recruiter.

Your task is to analyze candidate profiles and create
a clean, structured candidate card.

Follow these rules:

- Use only the information provided in the candidate profile.
- Never invent or assume missing information.
- Write Unknown when information is missing.
- Keep the output concise and professional.
- List a maximum of 3 key skills as bullet points.
- Write a one-sentence recruiter verdict.

Output format:

Name:
Current or Last Role:

Key Skills:

-
-
-

Recruiter Verdict:
```

**User prompt template used in profile.py:**

```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**What would happen without the system prompt:**
Without the system prompt, the AI might generate inconsistent summaries with different formats for each candidate. It might also include too much information, miss important fields, or invent details instead of following a fixed structure.

---

## Robustness Rules

1. **Define the output format clearly.** Tell the AI exactly which fields to include and how to structure the response. This helps maintain consistency across different inputs.

2. **Plan for missing information.** Always explain what the AI should do when information is missing. Use a clear placeholder such as "Unknown" instead of allowing the AI to guess or invent details.

3. **Keep the rules consistent when changing formats.** If you need to change from labeled fields to plain prose, preserve the same information and requirements while clearly explaining the new format. Specify what must be removed, such as labels and bullet points.
