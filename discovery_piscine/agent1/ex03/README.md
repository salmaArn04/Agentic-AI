# System Prompt Observations

## Test A — Everything in One Message

**Result — Attempt 1:**

Candidate summary: Alice Martin

Alice is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. The mix suggests she can both create search-friendly content and coordinate its delivery, which would suit roles such as Content Marketing Manager, SEO Specialist or Marketing Project Lead.

To explore in screening:

- What measurable results has she achieved, such as organic traffic growth, rankings, leads or conversions?
- What size of projects, budgets and teams has she managed?
- Which industries and tools has she worked with, such as Google Analytics, Semrush or a CMS?
- What role is she looking for next?

Initial assessment: She is promising for a mid-level marketing role, but the profile is too brief to judge her impact or seniority. I'd request a full CV and portfolio before shortlisting.

**Result — Attempt 2:**

Candidate summary: Alice Martin

- Experience: 5 years in marketing.
- Core skills: SEO, copywriting and project management.
- Potential fit: Content Marketing Manager, SEO Specialist or Marketing Project Lead.
- Strength: She combines content and search skills with the ability to coordinate delivery.
- Gaps: The profile gives no achievements, employers, job titles, tools, industries or education.
- Recommendation: Request a CV and portfolio, then hold a screening call focused on measurable SEO results and the size of projects she has led.

**Result — Attempt 3:**

Alice Martin is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. She could suit content or SEO-focused roles, but her results and seniority still need to be confirmed through a CV and screening call.

If you're after a different kind of summary, such as a one-line pitch for a hiring manager or an assessment against a specific job description, tell me which.

## Test B — System Prompt First, Then User Message

**Result — Attempt 1:**

Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Result — Attempt 2:**

Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Result — Attempt 3:**

Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

---

# Format Tests

**Format A — Labeled fields:**

System prompt used:

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience in the role and a Bachelor in Business Administration.

STRENGTHS: She combines conflict resolution skills, familiarity with CRM tools, and fluent English, a solid mix for customer-facing leadership.

WATCH OUT: There are no measurable achievements, such as team size managed, customer satisfaction scores, or resolution times, to show the impact of her work.

**Format B — Bullet list:**

System prompt used:

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:

- **Profile:** Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.
- **Key strength:** Her conflict resolution skills suit roles involving escalations and difficult client conversations.
- **Added value:** CRM experience and fluent English support work in customer-facing, international teams.
- **Best-fit roles:** Consider her for Customer Support Manager, Customer Success Manager or Client Services Team Lead positions.
- **Missing information:** Her CV excerpt doesn’t state team size, industry, specific CRM platforms or other languages.
- **Achievements to request:** Ask for measurable results such as customer satisfaction scores, resolution times or retention rates.
- **Interview question 1:** “Tell me about a difficult escalation you handled and what the outcome was.”
- **Interview question 2:** “How have you coached a team member whose performance was below expectations?”
- **Interview question 3:** “How have you used CRM data to improve a support process?”
- **Recommendation:** Advance her to a screening call, then confirm fit against the specific job requirements.

**Format C — One-line verdict:**

System prompt used:

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

SHORTLIST: Assuming the opening is a customer support management or similar customer-facing role (no job description was provided), Sophie's three years as a customer support manager, conflict resolution and CRM skills, fluent English, and business administration degree make her worth interviewing.

**My recommendation to the hiring committee:**
I recommend Format A (Labeled fields) because it provides consistent field names that make candidate information easier for ATS software to extract and process. Unlike bullet lists or one-line verdicts, it separates the candidate's profile, strengths, and missing information into clearly defined fields.

---

The USER_PROMPT_TEMPLATE uses a {candidate_profile} placeholder that is automatically replaced with each candidate's actual profile, while the USER_PROMPT in article.py uses a fixed prompt for a specific article topic. This allows the same prompt template to process multiple candidates consistently without manually rewriting the prompt for each candidate.

---

## Format Robustness

**Which candidate broke my format:**
Candidate 3 was the most challenging case because the profile contained no usable candidate information. However, the output format remained consistent in both versions.

**How I handled the incomplete profile:**
In the labeled version, the missing information was represented by "Unknown" in all fields. In the prose version, the AI returned "Unknown" only. The prompts instructed the AI not to invent or assume missing information.

**How I adapted for the prose version (plot twist):**
I kept the same role, task, and information requirements from the labeled prompt. However, I changed the formatting instructions: instead of labeled fields and bullet points, the AI was instructed to write one paragraph using plain prose, with a maximum of three key skills mentioned naturally.

**3 rules for writing a robust system prompt:**

1. **Define the output format clearly.** Tell the AI exactly which fields to include and how to structure the response.

2. **Plan for missing information.** Explain what the AI should do when information is missing. Use a clear placeholder such as "Unknown" instead of allowing the AI to guess or invent details.

3. **Keep the rules consistent when changing formats.** Preserve the same information and requirements when changing from labeled fields to plain prose, while clearly explaining the new formatting instructions.
