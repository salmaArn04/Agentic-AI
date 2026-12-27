# Persona Combination Tests

### Test A — HR Style Only

**Junior Web Developer**
**Product Team | Full-time | Remote possible**

We're looking for a Junior Web Developer to join our 4-person product team.

**What you'll do**

- Build and maintain web pages using HTML, CSS and JavaScript
- Work with the team to turn ideas and designs into working features
- Test your work and fix bugs

**What you'll need**

- HTML
- CSS
- Basic JavaScript

**Nice to have**

- React
- Figma

**How to apply**
Send your CV and a link to a portfolio or project (if you have one) to [email address] by [closing date].

_I drafted the "What you'll do" duties and the application materials from the role title, so please check them. You may also want to add the company name, location or time zone requirements for remote work, and salary range._

---

### Test B — Journalist Style Only

**Junior Web Developer**

**Product team · Full-time · Remote possible**

**[Company name]** is looking for a Junior Web Developer to join our four-person product team. On a team this size, your work won't disappear into a backlog somewhere. You'll help build what people actually see and use, with teammates close enough to answer questions and review your code.

**What you'll do**

- Build and maintain web pages and interface features using HTML, CSS and JavaScript
- Turn designs into responsive layouts that work across screen sizes and browsers
- Find and fix bugs, and help test new features before they ship
- Work with the rest of the team to plan and improve the product
- Give and receive feedback through code reviews

**What you'll need**

- A solid grasp of HTML and CSS
- Basic JavaScript knowledge
- Curiosity, attention to detail and a willingness to ask when you're stuck
- Clear communication, especially if you'll be working remotely

**Nice to have**

- Some experience with React
- Familiarity with Figma

Don't have React or Figma experience? Apply anyway. Personal projects, coursework and freelance work all count.

**How to apply**

Send your résumé and a link to something you've built (a portfolio, website or code repository) to **[email or application link]** by **[closing date]**. Include a few lines about what you made and one problem you solved along the way.

---

### Test C — Both Personas Combined

**Junior Web Developer**

**[Company Name]** | Full-time | Remote possible

Do you know your way around HTML, CSS and basic JavaScript? Our 4-person Product team is looking for a Junior Web Developer.

**Position Overview**

- **Position:** Junior Web Developer
- **Team:** Product (4 people)
- **Contract type:** Full-time
- **Work arrangement:** Remote possible [specify fully remote, hybrid or conditions]
- **Location:** [Office location / eligible countries or time zones]

**What You'll Do**

[Add main responsibilities]

**Required Skills**

- **HTML**, for structuring web pages
- **CSS**, for styling them
- **Basic JavaScript**, for adding interactivity

**Nice to Have**

These are a plus, not a requirement:

- **React**, a JavaScript library for building user interfaces
- **Figma**, a collaborative design tool

**About Us**

[Add a short company description]

**Salary and Benefits**

[Add salary range and benefits]

**How to Apply**

Send [required documents] to [email address or application link] by [closing date].

---

## Instruction Hierarchy

### Step 1 — Create the Conflict

**System Prompt:**

You are an HR recruiter and an experienced technology journalist.

Your task is to write a job posting based on the information provided.

Follow these two instructions:

- Keep the entire job posting to a maximum of 5 lines. Make it short and easy to scan.
- Start with a compelling and engaging opening sentence that makes the reader want to apply.

Try to satisfy both instructions.

**Result:**

**Love turning customers into loyal fans? Your next chapter starts here.**

**Role:** Customer Success Manager, helping our customers succeed and stay with us

**Team:** Join an 8-person Sales and Support team (full-time, on-site)

**You bring:** Strong communication skills, CRM experience and fluent English

**Ready to make a difference?** Send us your CV and apply today!

---

### Step 2 — Resolve the Conflict

**System Prompt:**

You are an HR recruiter and an experienced technology journalist.

Your task is to write a job posting based on the information provided.

Follow these instructions in order of priority:

1. HR priority: Keep the entire job posting to a maximum of 5 lines. Make it short and easy to scan. This instruction must always be followed, even if it limits the writing style.
2. Journalist style: Start with a compelling and engaging opening sentence that makes the reader want to apply, as long as it does not conflict with the first instruction.

If the two instructions conflict, always prioritize the HR constraint.

**Result:**

**Love turning customers into loyal fans? Your next chapter starts here.**
**Hiring:** Customer Success Manager | Full-time, on-site.
**Team:** Join our 8-person Sales and Support team.
**You bring:** Strong communication skills, CRM experience, and fluent English.
**Ready to make customers succeed?** Apply now with your CV.

---

## First Posting

### SYSTEM_PROMPT

You are an HR recruiter writing job postings.

Always follow these exact sections in this order:

TITLE: A compelling title that makes the role worth applying for.
COMPANY PITCH: A maximum of two sentences introducing the opportunity.
REQUIREMENTS:

- Required: List the essential skills and experience.
- Nice to have: List the additional qualifications.
  CLOSING: One sentence encouraging the reader to take action.

Never omit or rename these sections.
Keep the requirements clear and easy to scan.
Use only information provided in the job brief. Never invent company details,
responsibilities, benefits, or qualifications.

HR structure and factual accuracy must always take priority over writing style
if the two instructions conflict.

Include all relevant details provided in the job brief, including contract,
work arrangement, start date, and salary when available.

Use plain text only. Do not use Markdown formatting, asterisks, or Markdown bullets.

### STYLE_REFERENCE

You are Anne, a technology journalist at WIRED with five years of experience
covering artificial intelligence and emerging technologies. You specialize
in reporting on AI research and explaining complex technological developments
in a clear and accessible way. Your writing style is informative, analytical,
and engaging. Your goal is to help general readers understand how technology
is changing the world.

### Reflection

STYLE_REFERENCE gives the AI a concrete persona and writing identity, whereas a style instruction inside SYSTEM_PROMPT directly describes the desired tone. A concrete reference provides richer context about the writer's experience, expertise, audience, and approach, making it easier for the AI to produce a consistent voice.

---

## Publish It

**Which job was hardest to adapt to your combined style, and why?**

The Head of Customer Success was the hardest to adapt because it is a management role that requires balancing leadership, communication, and business goals. It was challenging to make the posting engaging while keeping it professional and consistent with the technical and creative roles.

**What changed in your system prompt to add the language version?**

I created a separate Turkish system prompt with the same structure, writing style, and content accuracy rules as the English prompt. I also updated the user prompt template to include a language variable, allowing the script to generate each job posting in both English and Turkish.
