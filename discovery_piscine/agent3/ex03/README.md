## Data vs Invention

### Test A — No Data, Generic Prompt

Hi [First Name],

Many healthcare teams I speak with lose hours each week to manual scheduling, data entry and chasing information across systems, time that could go to patients.

At [Company], we build [Product], which helps healthcare organizations [key benefit, e.g. automate patient intake and reporting]. It's designed to work alongside your existing systems and to support your privacy and compliance requirements.

Would you be open to a 15-minute call next week to see whether it could help [Organization]? If so, what day suits you?

Best regards,
[Your Name]
[Title], [Company]
[Phone]

### Test B — With Real Data

Hi Sophie,

I understand MediCare Solutions is looking for a solution before its Q3 audit, and that with patient records on paper and no centralized data system, the manual workload is heavy.

At [Company], our [Product] [one sentence on how it centralizes patient data and reduces manual work].

Would you be open to a 15-minute call to talk through where things stand with your records and Excel files, and whether we could help ahead of the audit?

Best regards,
[Your Name]
[Title], [Company]

---

## Reading the Room

### Step 2 — Without System Prompt

**Subject:** Your Q3 audit and patient records

Hi Sophie,
I understand MediCare Solutions is looking for a solution before its Q3 audit.
With paper-based patient records and no centralized data system, the manual workload must be heavy.
Would you be open to a short conversation about what you need in place before then?
Best regards,

### Step 2 — With System Prompt

**Subject:** Patient data at MediCare Solutions before your Q3 audit

Hi Sophie,
I understand MediCare Solutions is currently working with Excel and paper-based patient records.
Without a centralized patient data system, that can mean a heavy manual workload for your team.
As you look for a solution before your Q3 audit, I'd like to hear what you need it to do.
Would you be open to a short call to talk it through?

Best regards,
[Your name]

---

## First Email

**SYSTEM_PROMPT:**
"""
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

**USER_PROMPT_TEMPLATE:**
"""
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
"""

---

## Three Clients No Excuses

**Which client was hardest to write for and why?**

Client 3 was the hardest because the profile contained almost no useful information about the company, its industry, or its challenges. The AI had to write a professional and engaging email without inventing details or making unsupported assumptions.

**System prompt addition for outdated data:**

- Client profile information may be outdated or may have changed.
- Do not present potentially outdated information as confirmed current facts.
- When relevant, acknowledge uncertainty naturally using phrases such as "If this is still a priority" or "If your team is still using".
- Do not apologize or add disclaimers about the data.
- Do not invent updated information or assume that past challenges are still happening.
- When client information may be outdated, use conditional language to acknowledge uncertainty naturally instead of presenting it as a confirmed current fact.
