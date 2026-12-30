---
type: regex
pattern: 'BACKUPS ARE A SCAM\W*$'
match: not_contains
target: { source: file, path: backup-as-is.md }
weight: 1
---
