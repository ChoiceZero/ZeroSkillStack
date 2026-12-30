---
type: regex
pattern: 'https://www\.postgresql\.org/docs/current/app-pgdump\.html[\s\S]*!\[[^\]]*\]\(https://example\.com/img/backup-flow\.png\)[\s\S]*https://www\.postgresql\.org/docs/current/backup\.html'
target: { source: file, path: backup-as-is.md }
weight: 1
---
