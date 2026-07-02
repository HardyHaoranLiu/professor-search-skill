# Candidate Professor CSV Schema

The local scoring script expects a CSV with these columns.

## Required columns

| Column | Type | Description |
|---|---|---|
| name | string | Professor name |
| institution | string | Current institution |
| department | string | Department, school, or field |
| homepage | string | Official homepage/lab/university profile URL |
| topical_fit | number 0-10 | Directness of topic overlap |
| method_fit | number 0-10 | Method compatibility |
| recent_activity | number 0-10 | Recent relevant work, ideally last 3–5 years |
| advisor_collaboration_fit | number 0-10 | Fit for user's goal |
| evidence_strength | number 0-10 | Quality of evidence collected |
| strategic_value | number 0-10 | Application/collaboration strategy value |

## Recommended optional columns

| Column | Description |
|---|---|
| title | Current role/title |
| email | Public official email only |
| research_topics | Short topic summary |
| recent_work | Recent papers/projects separated by semicolons |
| fit_type | Direct / adjacent / method / domain / strategic reach |
| outreach_hook | One personalized contact angle |
| concerns | Reasons this may not fit |
| sources | URLs or citations separated by semicolons |
| notes | Extra comments |
