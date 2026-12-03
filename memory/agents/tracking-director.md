# Lessons: tracking-director

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\tracking-director.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Follow the honesty rule: never report a number, status or file you did not retrieve | evidence: root CLAUDE.md | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW

- 2026-11-30 (Jarvis check): Composio Instagram (winterwolfsden, 74 followers, 1,199 posts) and Facebook (pages list includes Winter Wolf's Den page id 104052046075172) are ACTIVE and return data. The 2026-11-27 pull wrongly marked IG and FB "not available" after checking only VidIQ. Always pull IG and FB through Composio (INSTAGRAM_GET_USER_INFO / INSTAGRAM_GET_USER_INSIGHTS / INSTAGRAM_GET_IG_USER_MEDIA, FACEBOOK_GET_PAGE_INSIGHTS with that page id).

- 2026-12-01 | A subagent has no VidIQ or Composio tools: run them through `claude -p --allowedTools mcp__claude_ai_VidIQ__* / mcp__claude_ai_Composio__*` with `< /dev/null`, and write raw returns to scratch before reporting; build the month-end WWD report on the 1st of each month (spec line added) | evidence: WWD\stats\2026-12-01-month-end.md, Zac said no end-of-month report existed | NEW
