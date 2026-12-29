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
