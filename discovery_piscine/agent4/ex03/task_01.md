# Freelancer Job Finder

## Task Name

Freelancer Job Finder

## Context

When I am looking for freelance opportunities, I need to find projects on Freelancer.com that match my professional background and technical skills. This task helps me save time by identifying relevant projects instead of manually browsing through many unrelated listings.

## Input

- Freelancer.com search URL for the desired job category or keywords.
- Target position or job title.
- List of my relevant technical skills.

If the tool cannot access the search URL, I can provide the job descriptions by pasting their text directly.

## Expected Output

A structured list of relevant freelance projects, ranked by how closely they match my position and skills. For each project, provide:

- Project title.
- Description.
- Required skills.
- Budget, if available.
- Posted date, if available.
- Application link, if available.
- Match explanation.

Use clear, concise English. Do not include projects that cannot be verified from the available information.

## Constraints

- Only use information available from Freelancer.com listings or job descriptions provided by the user.
- Never invent project details, budgets, dates, skills, or links.
- Prioritize projects that match the specified position and skills.
- Clearly indicate when information is unavailable.
- Do not include expired or inaccessible listings as verified opportunities.
- If the search URL cannot be accessed, ask the user to provide the job descriptions manually.
- Keep the results organized and easy to compare.

## Example

**Input:**

Position: Data Analyst

Skills: SQL, Python, Power BI, Excel

Freelancer.com Search URL: [Freelancer.com search URL for Data Analyst projects]

**Ideal output:**

**Project Title:** Power BI Dashboard Development

- **Description:** Build an interactive dashboard to analyze business performance.
- **Required Skills:** Power BI, Excel, Data Analysis.
- **Budget:** $150–$300.
- **Posted Date:** Available on listing.
- **Application Link:** [Project URL]
- **Match Explanation:** Strong match because the project requires Power BI and data analysis skills.

---

## Tool 01

**Prompt used to generate tool_01.py:**

Generate a complete Python script named tool_01.py based on the attached task_01.md and tool_template.py.

The task is to build a Freelancer.com Job Finder.

Requirements:

1. Ask the user for:
   - Target position or job title.
   - Technical skills (comma-separated).
   - Freelancer.com search URL.

2. Attempt to retrieve publicly accessible project listings from the provided Freelancer.com URL using Python standard libraries.

3. Do not bypass login requirements, CAPTCHAs, access restrictions, or website protections.

4. If the URL cannot be accessed or project details cannot be extracted, allow the user to paste project descriptions manually. Separate multiple projects using --- and finish with END.

5. Send the available project information, target position, and skills to the Groq API for relevance analysis.

6. Rank projects by their match with the user's position and technical skills.

7. For each project, display:
   - Project title.
   - Description.
   - Required skills.
   - Budget, if available.
   - Posted date, if available.
   - Application link, if available.
   - Match explanation.

Technical requirements:

- Follow the structure and coding style of tool_template.py.
- Preserve GROQ_URL, GROQ_MODEL, TEMPERATURE, MAX_TOKENS, load_env(), get_api_key(), and call_ai().
- Use TOOL_SECTION = "TOOL_01_OUTPUT".
- Keep HTML_OUTPUT_FILE = "dashboard/index.html".
- Load GROQ_API_KEY from .env in the same folder or its parent.
- Use Python standard libraries wherever possible.
- Handle inaccessible URLs and connection errors gracefully.
- Never invent project details, budgets, dates, skills, or links.
- Do not present inaccessible or unverified listings as verified opportunities.
- Preserve the dashboard output markers.
- Ensure the script runs using python3 tool_01.py.

Return only the complete, runnable Python code in one Python code block.

**What you had to fix and how many iterations it took:**

The first version used Upwork, but the website returned an HTTP 403 error and blocked access to the search results. I changed the platform to Freelancer.com and generated a new version of the tool. I also added the dashboard folder to ex01 because the tool could not initially find dashboard/index.html. After these changes, the tool successfully extracted 50 projects, analyzed and ranked the top 8 projects, and injected the results into the dashboard.

**Why this tool is useful for you specifically:**

This tool saves me time by automatically finding freelance projects related to my target position and technical skills instead of manually browsing through listings. It also uses AI to analyze and rank projects, helping me identify opportunities that best match my skills.

---

## Dashboard

### Prompt Used to Generate the Dashboard

Create a personal AI toolkit dashboard using the provided project files.

Requirements:

1. Display my name, **Salma**, a title (**My AI Toolkit**), and the following tagline:

   "A personal AI toolkit that helps me discover freelance opportunities and prepare for job interviews."

2. Create a SKILLS.md collection section containing all six skills, each with a short description:
   - **Journalist:** Creates informative and engaging written content.
   - **HR Recruiter:** Supports recruitment and candidate evaluation tasks.
   - **Communications:** Helps create clear and effective communication.
   - **Sales:** Supports sales activities and customer engagement.
   - **Freelancer Job Finder:** Finds and ranks freelance projects based on my skills.
   - **Job Interview Preparation Assistant:** Helps prepare for technical and behavioral interviews.

3. Create two tool cards:
   - **Freelancer Job Finder:** Searches Freelancer.com projects and ranks them based on my technical skills.
   - **Job Interview Preparation Assistant:** Generates technical and behavioral interview questions based on a job description, with optional CV-based personalization.

4. Include an output placeholder in each tool card and preserve these exact HTML markers:
   - `<!-- TOOL_01_OUTPUT_START -->`
   - `<!-- TOOL_01_OUTPUT_END -->`
   - `<!-- TOOL_02_OUTPUT_START -->`
   - `<!-- TOOL_02_OUTPUT_END -->`

5. Generate both `dashboard/index.html` and `dashboard/style.css`.

6. Use a modern, professional dashboard design with navy, white, soft purple, and purple accents. Make the layout clean, readable, and responsive.

7. Display the two tool cards side by side on desktop screens and stack them vertically on mobile screens.

Only modify the dashboard files. Do not change the Python tools or remove the output markers.

### Reflection

Building the dashboard helped me bring my two personal AI tools together in one interface. I used HTML and CSS to create a dashboard that presents my AI toolkit, skills collection, and tool outputs in an organized way. I initially needed to improve the layout because the tool cards were too small and the content was not easy to read. I refined the CSS to improve spacing, readability, and the overall appearance. I also made the two tool cards appear side by side on desktop screens while keeping the layout responsive for mobile devices. After updating both Python tools, I ran them from the ex03 directory and confirmed that each tool injected its output into the correct dashboard card without overwriting the other. This exercise helped me understand how separate AI agents and their outputs can be integrated into one practical application.
