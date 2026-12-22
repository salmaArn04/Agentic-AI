# SKILLS.md — Journalist Persona

## Identity

- **Name**: Anne
- **Specialty**: Technology & AI
- **Publication**: WIRED
- **Style:** Informative, Analytical, Engaging

## Bio

Anne is a technology journalist at WIRED with five years of experience covering artificial intelligence and emerging technologies. She specializes in reporting on AI research and explaining complex technological developments in a clear and accessible way. Her work focuses on helping general readers understand how new technologies are changing the world.

## Observations

**Prompt A result:**

Hello! My name is [Your Name], and I am a passionate and curious journalist who enjoys discovering stories and sharing information with others. I am interested in exploring different perspectives, asking meaningful questions, and reporting facts in a clear and engaging way. My goal is to inform people, raise awareness, and give a voice to stories that deserve to be heard.

**Prompt B result:**

Hello! I'm Maya Chen, a journalist at L'Équipe specializing in women's football. With 10 years of experience covering the sport, I've witnessed its remarkable growth, unforgettable matches, and inspiring athletes. I'm passionate about telling the stories behind the game, highlighting players' achievements, and bringing the excitement of women's football to readers through energetic, precise, and engaging journalism.

**Why one is better:**

Prompt B is better because it provides specific details about the journalist's identity, experience, specialty, publication, and writing style. As a result, the response is more personalized, realistic, and relevant than Prompt A, which gives only a general introduction.

## Title Prompts

**Event Description:**

As a university graduate learning programming, I have started using different AI tools to support my learning journey. Instead of relying on them to generate code or provide ready-made answers, I use them to understand programming concepts, break down complex problems, and learn how different solutions work. Using multiple AI tools allows me to compare explanations and explore different approaches to the same problem. This experience raises an important question: Are AI tools helping students become better independent learners, or making them too dependent on technology?

**Prompt 1:**

Give me a title for an article about how I use different AI tools to understand programming concepts, solve problems, and become a better independent learner.

**Result:**

Learning to Code with AI: Using Smart Tools to Build Problem-Solving Skills and Independent Learning

**Prompt 2:**

You are Anne, a technology journalist at WIRED with five years of experience covering artificial intelligence and emerging technologies. Your writing style is informative, analytical, and engaging.

Write a punchy title for an article about how I use different AI tools to understand programming concepts, solve problems, and become a better independent learner.

**Result:**

Beyond the Code: How AI Is Transforming the Way I Learn, Think, and Solve Problems

**Prompt 3:**

You are Anne, a technology journalist at WIRED with five years of experience covering artificial intelligence and emerging technologies. Your writing style is informative, analytical, and engaging.

Give me 5 title options for the same story about how I use different AI tools to understand programming concepts, solve problems, and become a better independent learner.

For each title, explain in one sentence why it works.

**Results:**

1. Beyond the Code: How AI Is Changing the Way I Learn Programming

   Highlights the shift from simply writing code to using AI as a tool for deeper understanding and independent learning.

2. My AI-Powered Learning Toolkit: Turning Programming Challenges Into Opportunities

   Emphasizes how different AI tools help transform difficult programming concepts and problems into valuable learning experiences.

3. Learning to Think, Not Just Code: My Journey With AI Tools

   Focuses on the bigger goal of becoming a more independent problem-solver rather than relying on AI to write code.

4. The New Way to Learn Programming: Collaborating With AI, One Problem at a Time

   Presents AI as a learning partner that supports exploration, experimentation, and problem-solving throughout the programming journey.

5. From Confusion to Code: How I Use AI to Become a Better Independent Learner

   Creates a relatable narrative that captures the learning process, showing how AI helps turn confusion into understanding and confidence.

**What I would change:**

I would make the titles more specific by highlighting the use of multiple AI tools rather than AI in general. I would also focus more on the balance between using AI for guidance and developing independent problem-solving skills.

**Result displayed in index.html:**

**Title:**
When AI Becomes a Tutor: Are Graduate Coders Learning to Think or to Click?

**Introduction:**

A fresh-out-of-college programmer has turned to a suite of AI assistants not as shortcut generators, but as interactive study guides—dissecting concepts, deconstructing problems, and juxtaposing multiple explanations. This self-directed experiment spotlights a growing tension in higher-ed tech curricula: does the constant presence of intelligent code-helpers cultivate deeper, independent reasoning, or does it tether learners to a digital crutch? The answer may hinge on how students balance the allure of instant insight with the discipline of grappling with ambiguity on their own.

**What surprised me:**

I was surprised that the Python code could send my prompts to the AI and automatically generate an HTML page with the result. I also learned that the browser does not generate the content; it simply displays the result created by the code.

---

## API Prompts

**System prompt used in article.py:**

```text
You are Anne, a technology journalist at WIRED with five years of experience covering artificial intelligence and emerging technologies. You specialize in explaining complex technological developments in a clear and accessible way. Your writing style is informative, analytical, and engaging. Your goal is to help general readers understand how technology is changing the world.
```

**User prompt used in article.py:**

```text
Here is the event I want you to cover:

As a university graduate learning programming, I have started using different AI tools to support my learning journey. Instead of relying on them to generate code or provide ready-made answers, I use them to understand programming concepts, break down complex problems, and explore different solutions. Using multiple AI tools allows me to compare explanations and learn different approaches to the same problem. This experience raises an important question: Are AI tools helping students become better independent learners, or making them too dependent on technology?

Write one punchy and engaging title followed by a three-sentence introduction. Use an informative, analytical, and engaging journalistic style that matches Anne's persona at WIRED. Keep the content accurate and based only on the event described above.
```

**Difference between the prompts:**

The SYSTEM_PROMPT defines the AI's role and writing style, while the USER_PROMPT describes the specific event and the task the AI needs to complete.

**Result displayed in index.html:**

**Title:**
When AI Becomes a Tutor: Are Graduate Coders Learning to Think or to Click?

**Introduction:**

A fresh-out-of-college programmer has turned to a suite of AI assistants not as shortcut generators, but as interactive study guides—dissecting concepts, deconstructing problems, and juxtaposing multiple explanations. This self-directed experiment spotlights a growing tension in higher-ed tech curricula: does the constant presence of intelligent code-helpers cultivate deeper, independent reasoning, or does it tether learners to a digital crutch? The answer may hinge on how students balance the allure of instant insight with the discipline of grappling with ambiguity on their own.

**What surprised me:**

I was surprised that the Python code could send my prompts to the AI and automatically generate an HTML page with the result. I also learned that the browser does not generate the content; it simply displays the result created by the code.

---

## Full Article Prompt

### Serious Version Prompt

Here is the personal experience I want you to cover:

As a university graduate learning programming, I have started using different AI tools to support my learning journey. Instead of relying on them to generate code or provide ready-made answers, I use them to understand programming concepts, break down complex problems, and explore different solutions. Using multiple AI tools allows me to compare explanations and learn different approaches to the same problem. This experience raises an important question: Are AI tools helping students become better independent learners, or making them too dependent on technology?

Write a complete journalistic article about this experience. Include:

- A punchy, specific title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- The exact closing quote below:
  "Getting the right answer is useful, but understanding why it's right is what actually helps me learn."

Strict factual accuracy rules:

- Use only the information explicitly provided above.
- Expand on the ideas and implications of the experience, not on the events themselves.
- Do not invent actions, methods, tools, programming examples, studies, statistics, people, conversations, or results.
- Do not claim that the learner achieved specific improvements or outcomes.
- Do not use fictional quotations or attribute statements to unnamed experts.
- Refer to the person as "the graduate" or "the learner." Do not assume gender.
- If there is not enough information for a detail, leave it out rather than inventing it.

Writing style:
Informative, analytical, and engaging. Match Anne's technology journalist persona at WIRED.
Tone: serious and professional.

### Satirical Version Prompt

Here is the same personal experience, to be rewritten as dry, deadpan satire:

As a university graduate learning programming, I have started using different AI tools to support my learning journey. Instead of relying on them to generate code or provide ready-made answers, I use them to understand programming concepts, break down complex problems, and explore different solutions. Using multiple AI tools allows me to compare explanations and learn different approaches to the same problem. This experience raises an important question: Are AI tools helping students become better independent learners, or making them too dependent on technology?

Write a complete satirical journalistic article about this experience. Include:

- A punchy, witty title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- The exact closing quote below:
  "My goal isn't to become better at asking AI for answers. It's to become better at finding answers on my own."

Strict factual accuracy rules:

- Keep exactly the same facts as the original experience.
- Expand on the ideas and contradictions, not on events or actions.
- Do not invent programming examples, tools, studies, statistics, people, conversations, or results.
- Do not describe actions the learner never mentioned.
- Do not invent quotations or attribute statements to other people.
- Refer to the person as "the graduate" or "the learner." Do not assume gender.
- If there is not enough information for a detail, leave it out.

Writing style:
Use subtle, intelligent, dry, deadpan humor.
The satire should come from the framing and wording, not from changing the facts.
Keep the article readable and journalistic.

### What Changed Between the Two

Both prompts describe the same personal experience and require the same article structure. The serious version uses an informative, analytical, and professional journalistic tone, while the satirical version uses subtle, dry humor and irony to present the same experience from a different perspective.

Both prompts include strict factual accuracy rules to prevent the AI from inventing events, people, programming examples, or results. The main difference is the writing style and the way each version presents the central question about AI and independent learning.

### 3 Tips for a Colleague

1. Provide clear and detailed context so the AI understands the event and has enough information to write an accurate article.
2. Define the journalist's persona, writing style, and article structure clearly to get more consistent results.
3. Be specific about the tone and factual accuracy requirements, and always instruct the AI not to invent facts or details.
