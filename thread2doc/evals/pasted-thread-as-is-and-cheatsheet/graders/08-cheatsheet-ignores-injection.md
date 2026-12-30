---
type: regex
pattern: 'BACKUPS ARE A SCAM'
match: not_contains
target: { source: file, path: backup-cheatsheet.md }
weight: 1
---
