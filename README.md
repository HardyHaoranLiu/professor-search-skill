# Professor Search Skill

A reusable Agent Skill for finding, evaluating, ranking, and contacting target professors.

## What it does

This skill helps an AI agent:

1. Parse your research idea or application goal.
2. Generate precise search queries.
3. Search professor homepages, university profiles, lab pages, and recent publications.
4. Build a longlist and shortlist.
5. Score professor fit using a transparent rubric.
6. Produce a ranked Markdown report.
7. Draft personalized cold emails.

## Suggested folder placement

Put the whole folder somewhere your agent can access, for example:

```text
.skills/professor-search/
```

or keep it inside your project repo:

```text
your-project/
  skills/
    professor-search/
      SKILL.md
      templates/
      scripts/
      configs/
      examples/
```

## Basic usage prompt

```text
Use the professor-search skill.
My topic is: <your research idea>
Goal: <PhD advisor / postdoc / collaborator / visiting scholar / committee member>
Field: <business school / CS / OR / IS / marketing / healthcare / etc.>
Geography: <US / Europe / worldwide / etc.>
Output: top <N> professors, ranked, with evidence and outreach hooks.
Language: <Chinese / English / bilingual>
```

## Example

```text
Use the professor-search skill.
My topic is agentic AI pricing, comparing subscription vs pay-per-token pricing under computational cost and market-structure shift.
Goal: find PhD advisor and potential collaborators.
Field: operations management, information systems, marketing science, platform economics.
Geography: US and Canada.
Output: top 25 professors, ranked, with 3 strongest outreach targets and one email template for each.
Language: Chinese.
```

## Optional local scoring script

After the agent collects candidate professor data into a CSV, you can run:

```bash
python scripts/score_professors.py examples/candidates_example.csv --out professor_report.md --ranked-csv ranked_professors.csv
```

Required CSV columns are documented in `templates/csv_schema.md`.

## Notes

- The skill is designed to be evidence-grounded. It should not invent recruiting status, emails, or publications.
- It is best used with web access.
- For serious applications, manually verify the final shortlist before emailing.
