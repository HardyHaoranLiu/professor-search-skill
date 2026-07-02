---
name: professor-search
description: Use this skill when the user wants to find, evaluate, rank, or contact target professors, potential PhD supervisors, postdoc advisors, collaborators, committee members, or labs based on a research interest, paper idea, field, method, institution list, geography, or application strategy. The skill performs evidence-grounded web research, evaluates fit, produces a ranked shortlist, and drafts personalized outreach.
version: 1.0.0
author: generated-for-user
---

# Professor Search Skill

## Purpose

This skill helps an agent systematically search for target professors and labs, verify their current research activity, rank fit against the user's research interests, and produce a useful outreach plan. It is designed for PhD applications, visiting scholar searches, postdoc searches, research collaboration, paper coauthor targeting, and advisor discovery.

## Core Principles

1. **Evidence first.** Never rank a professor based only on title, reputation, or vague topic overlap. Use verifiable evidence from professor homepages, lab pages, recent papers, working papers, official department pages, Google Scholar/Semantic Scholar/DBLP/OpenReview/arXiv/SSRN/NBER/RePEc where appropriate, and recent grant/lab news when available.
2. **Current fit matters more than historical fit.** Prefer recent work from the last 3–5 years, current lab projects, recent talks, working papers, and active recruiting statements over old dissertation topics or decade-old publications.
3. **Do not hallucinate.** Do not invent emails, students, recruiting status, paper titles, grants, affiliations, or availability. If uncertain, mark it as uncertain.
4. **Cite sources.** Every professor profile must include source links or citations for homepage, recent work, and any recruiting/lab-status claim.
5. **Rank for the user's goal, not general prestige.** A famous professor with weak fit should rank below a less famous professor with strong topical and methodological fit.
6. **Respect privacy and professionalism.** Use only public professional information. Do not infer protected attributes or personal life details. Do not mass-spam. Suggest concise, targeted outreach.

## When to Use

Use this skill when the user asks things like:

- “帮我找一些适合我这个 idea 的目标教授”
- “Search target professors for my PhD application”
- “Find OR/OM professors working on AI agents”
- “Rank professors in business schools for this research topic”
- “帮我写套磁邮件”
- “哪些老师适合做这个方向的 coauthor/advisor/postdoc supervisor?”

## Required Inputs

Ask at most 3 clarifying questions only if necessary. If the user is in a hurry or has already provided enough context, proceed with reasonable assumptions.

Minimum useful input:

- Research topic or paper idea
- Target role: PhD advisor, postdoc advisor, collaborator, visiting scholar host, committee member, or general target professor list
- Preferred field/department/school type, if any

Helpful optional input:

- Geography: US, Canada, Europe, Asia, worldwide, etc.
- Institution tier/list: top business schools, CS departments, OR/MS programs, public policy schools, medical schools, etc.
- Methods: theory, empirical, experiments, ML, optimization, game theory, causal inference, RL, econometrics, simulation, healthcare operations, etc.
- User background: degree stage, publications, methods, target application cycle
- Output size: top 10, top 30, longlist 100, etc.
- Language preference: Chinese, English, bilingual

## Workflow

### Step 1 — Parse the User's Research Profile

Extract and rewrite the user's request into a structured profile:

```yaml
user_goal: "PhD advisor / postdoc / collaborator / target professor discovery"
research_topic: "..."
field_keywords:
  - "..."
method_keywords:
  - "..."
application_domain_keywords:
  - "..."
preferred_departments:
  - "..."
geography: "..."
institution_scope: "..."
constraints:
  - "..."
output_size: 20
language: "zh"
```

If the user provides an idea, identify:

- Core phenomenon
- Theory/modeling angle
- Data/empirical angle
- Methodological angle
- Adjacent literatures
- Search keywords and synonym expansions

Example expansion:

```text
Original: agentic AI pricing model
Expanded keywords: agentic AI, generative AI, AI agents, information goods, token pricing, subscription pricing, SaaS pricing, digital goods pricing, computational cost, platform pricing, algorithmic services, economics of AI, operations management, information systems, marketing science, platform economics.
```

### Step 2 — Build Search Queries

Use a mixture of broad, targeted, and source-specific queries. Search both exact and adjacent terms.

Recommended query patterns:

```text
"<topic keyword>" professor "<field>"
"<topic keyword>" "assistant professor" "<department>"
"<method keyword>" "<application keyword>" "university"
site:.edu "<topic keyword>" "professor"
site:<university-domain> "<topic keyword>" "faculty"
"<topic keyword>" "working paper" "professor"
"<topic keyword>" "Google Scholar" "professor"
"<topic keyword>" "OpenReview" "faculty"
"<topic keyword>" "SSRN" "business school"
```

For business/management research, also search:

```text
"<topic>" "Management Science"
"<topic>" "Manufacturing & Service Operations Management"
"<topic>" "Marketing Science"
"<topic>" "Information Systems Research"
"<topic>" "MIS Quarterly"
"<topic>" "SSRN"
"<topic>" "NBER"
```

For CS/AI research, also search:

```text
"<topic>" "NeurIPS"
"<topic>" "ICML"
"<topic>" "ICLR"
"<topic>" "ACL"
"<topic>" "CHI"
"<topic>" "OpenReview"
"<topic>" "arXiv"
```

### Step 3 — Candidate Collection

For each candidate, collect:

- Name
- Current title
- Institution
- Department/school
- Homepage/lab page
- Email only if publicly listed on an official page
- Current research topics
- 3–5 recent or highly relevant papers
- Evidence of current activity: recent papers, lab news, active students, working papers, talks, grants
- Recruiting/advising signal, if public
- Why this professor is relevant
- Why this professor may not fit

Source priority:

1. Official professor homepage or lab page
2. Official university profile
3. Recent publication pages or preprints
4. Google Scholar/Semantic Scholar/DBLP/OpenReview/arXiv/SSRN/RePEc/NBER
5. Conference/journal pages
6. Lab news, grant pages, course pages, public talks

Avoid using low-quality SEO pages unless only for discovery, and verify with official or publication sources before including.

### Step 4 — Fit Scoring

Score every candidate from 0–100 using the weighted rubric below. Use half-points if useful, but the final score should be an integer.

Default weights:

| Dimension | Weight | Meaning |
|---|---:|---|
| Topical fit | 30 | Does the professor directly work on the user's phenomenon/domain? |
| Method fit | 20 | Does the professor use methods compatible with the user's idea/background? |
| Recent activity | 15 | Is there relevant work in the last 3–5 years? |
| Advisor/collaboration fit | 15 | Does the role, department, lab size, and student/collab history fit the user's goal? |
| Evidence strength | 10 | Are claims supported by strong public sources? |
| Strategic value | 10 | Would contacting this professor improve the user's application/collaboration strategy? |

Scoring guidance:

- 90–100: Exceptional match. Multiple recent works directly overlap with the user's topic and method.
- 80–89: Strong match. Clear overlap, good evidence, and strong strategic value.
- 70–79: Good adjacent match. Relevant but may require framing the user's idea carefully.
- 60–69: Possible reach or adjacent target. Include only if list is broad.
- Below 60: Usually exclude unless the user requested a longlist.

### Step 5 — Deduplicate and Diversify

Avoid returning a list dominated by one school, one citation network, or one narrow subfield unless the user asked for that. Include a mix of:

- Senior stars
- Active associate professors
- Assistant professors likely to be building labs
- Adjacent-field professors who may be receptive
- Method specialists and domain specialists

For PhD application lists, group by realistic categories:

- Dream / reach
- Strong fit
- Safer / emerging fit
- Adjacent backups

### Step 6 — Output Format

Default output should include:

1. Search interpretation
2. Ranked table
3. Detailed professor cards
4. Outreach angle for each top target
5. Reading list of papers to read before contacting
6. Cold email templates
7. Caveats and next-step recommendations

Use this table schema:

| Rank | Professor | Institution | Field/Dept | Fit Score | Fit Type | Evidence | Contact Angle |
|---:|---|---|---|---:|---|---|---|

Use this professor-card format:

```markdown
### <Rank>. <Professor Name> — <Institution>

**Fit score:** <score>/100  
**Fit type:** Direct / strong adjacent / method fit / domain fit / strategic reach  
**Why they fit:** ...  
**Recent/relevant work:**
- Paper/project 1 — why it matters
- Paper/project 2 — why it matters
- Paper/project 3 — why it matters
**Potential concern:** ...  
**Best outreach hook:** ...  
**Sources:** homepage, lab page, publication source, recruiting source if any
```

### Step 7 — Outreach Email

Generate personalized outreach only after the ranked list is created. Do not create generic mass emails unless the user asks.

Default cold email structure:

1. One-sentence identity and purpose
2. One-sentence specific connection to professor's recent work
3. One short paragraph explaining user's idea/background
4. One sentence asking for a low-friction next step
5. Attachments mentioned only if user has them

Tone:

- Polite, concise, specific
- Avoid flattery without substance
- Avoid overclaiming fit
- Avoid asking “Are you taking students?” as the only substance
- Mention 1–2 specific papers/projects max

### Step 8 — Quality Checklist Before Final Answer

Before final output, verify:

- No invented emails or recruitment claims
- Every top candidate has evidence
- Scores match evidence
- The list is not just prestige-ranked
- Recentness is clearly stated
- Uncertainty is labeled
- User's original topic is reflected in the ranking
- Output is in the user's language unless otherwise requested

## Failure Modes to Avoid

- Listing famous professors without explaining fit
- Treating old publications as current research without checking recent activity
- Claiming someone is recruiting without a public source
- Using email addresses from unofficial scraped directories when official email is absent
- Ranking only by institution prestige
- Sending the same outreach email to everyone
- Ignoring adjacent literatures that may be better homes for the user's idea

## Default Response Policy

If the user gives a broad request, produce a compact shortlist first and ask whether to expand.
If the user gives a specific research idea, produce a deeply reasoned target list.
If the user asks for a file, export Markdown/CSV using the templates in this skill.

