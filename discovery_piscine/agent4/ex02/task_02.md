# Job Interview Preparation Assistant

## Task Name

Job Interview Preparation Assistant

## Context

When I apply for a job and get invited to an interview, I need to prepare for both technical and behavioral questions based on the position requirements. This task helps me understand what the employer may ask and prepare relevant answers that reflect my actual skills and experience.

## Input

- Job Description (required).
- CV or personal experience summary (optional).

## Expected Output

A structured interview preparation guide containing:

- Key job requirements and required skills.
- Potential technical interview questions with suggested answers.
- Potential behavioral interview questions with suggested answers.
- Questions the candidate can ask the interviewer.

Use clear, professional English. Keep answers concise, relevant, and easy to understand.

## Constraints

- Base questions on the provided job description.
- Use the CV or experience summary to personalize suggested answers when available.
- Never invent qualifications, skills, projects, or work experience.
- If the CV is not provided, generate general suggested answers based only on the job description.
- Distinguish between technical and behavioral questions.
- Keep answers realistic and relevant to the position.
- Do not guarantee that the generated questions will appear in the actual interview.

## Example

**Input:**

Job Description:

We are looking for a Junior Data Analyst with knowledge of SQL, Python, Power BI, and Excel. The candidate should be able to analyze datasets, create dashboards, and communicate insights.

CV or Personal Experience Summary (Optional):

- Bachelor's degree in Computer Information Systems.
- Experience with SQL, Python, and Power BI.
- Built interactive dashboards using Power BI.
- Completed a data analytics training program.

**Ideal output:**

### Key Job Requirements

- SQL and Python.
- Power BI and Excel.
- Data analysis and visualization.
- Communication skills.

### Technical Questions

1. **Question:** What is the difference between SQL JOIN types?
   **Suggested Answer:** SQL JOINs combine records from multiple tables. INNER JOIN returns matching records, while LEFT JOIN returns all records from the left table and matching records from the right table.

2. **Question:** How would you use Power BI to analyze business data?
   **Suggested Answer:** I would import and clean the data, create relationships between tables, use DAX measures when needed, and build interactive visualizations to communicate insights.

### Behavioral Questions

1. **Question:** Tell me about a data analytics project you worked on.
   **Suggested Answer:** During my academic and training experience, I worked on data analytics tasks using SQL, Python, and Power BI. I used these tools to analyze data and present findings through visualizations.

### Questions to Ask the Interviewer

- What would be the main responsibilities during the first three months?
- What tools does the team currently use for data analysis?
- How do you measure success in this position?

---

## Tool 02

**Prompt used to generate tool_02.py:**

Generate a complete Python script named tool_02.py based on the attached task_02.md and tool_template.py.

The task is to build a Job Interview Preparation Assistant.

The tool must help the user prepare for a job interview using the job description and, optionally, their CV or personal experience summary.

USER INPUT:

1. Ask the user to paste the complete Job Description. This input is required.
2. Allow the user to enter multiple lines and finish by typing END on a separate line.
3. Ask whether the user wants to provide a CV or personal experience summary.
4. If yes, collect the multi-line CV or experience summary using the same END mechanism.
5. If no, continue using only the job description.

AI ANALYSIS:

Send the provided information to the Groq API and generate a structured interview preparation guide containing:

1. Key Job Requirements:
   - Identify the main responsibilities.
   - Extract required technical and soft skills.
   - Highlight important qualifications.

2. Technical Interview Questions:
   - Generate relevant technical questions based on the job description.
   - Provide a clear, concise suggested answer for each question.
   - Adapt the difficulty to the position level when identifiable.

3. Behavioral Interview Questions:
   - Generate relevant behavioral questions.
   - Provide realistic suggested answers.
   - When a CV or experience summary is available, personalize answers using only the information provided.
   - Do not invent personal experiences or achievements.

4. Questions to Ask the Interviewer:
   - Suggest relevant and professional questions the candidate can ask.

ACCURACY AND OUTPUT RULES:

- Base all questions on the provided job description.
- Use the CV or experience summary only when provided.
- Never invent qualifications, skills, projects, achievements, or work experience.
- If information is missing, provide a general answer or clearly indicate where the candidate should add their own example.
- Clearly separate technical and behavioral questions.
- Keep answers concise, professional, realistic, and easy to understand.
- Do not claim that the generated questions will definitely appear in the actual interview.
- Format the final result using clear headings and numbered questions.

TECHNICAL REQUIREMENTS:

- Follow the structure and coding style of tool_template.py.
- Preserve GROQ_URL, GROQ_MODEL, TEMPERATURE, MAX_TOKENS, load_env(), get_api_key(), and call_ai().
- Use TOOL_SECTION = "TOOL_02_OUTPUT".
- Keep HTML_OUTPUT_FILE = "dashboard/index.html".
- Load GROQ_API_KEY from .env in the same folder or its parent.
- Use Python standard libraries wherever possible.
- Handle missing input, API errors, connection errors, and invalid responses gracefully.
- Do not expose or print the API key.
- Preserve the existing dashboard content and TOOL_01_OUTPUT section.
- Inject the generated result only between:
  <!-- TOOL_02_OUTPUT_START -->
  <!-- TOOL_02_OUTPUT_END -->
- Do not overwrite or modify the TOOL_01_OUTPUT section.
- Make sure the script works when executed using:
  python3 tool_02.py

Return only the complete, runnable Python code in one Python code block.

**How this prompt differed from the one you wrote in Exercise 01 and why:**

The second prompt was more detailed and specific than the first one, especially regarding user input, output structure, and accuracy requirements. I also specified how to handle optional CV information, prevent invented personal experiences, manage API errors, and inject results into the correct dashboard section without affecting Tool 01.

**How this tool complements the first one in your daily life:**

Tool 01 helps me find freelance opportunities that match my professional background and technical skills. Tool 02 helps me prepare for interviews by generating relevant technical and behavioral questions based on a job description.
