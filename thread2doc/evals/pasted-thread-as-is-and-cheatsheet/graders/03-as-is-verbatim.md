---
type: regex
pattern: 'our postgres backups are failing, disk full[\s\S]*You are right, I was wrong\. `psql` only reads plain SQL dumps[\s\S]*parallel restore yes, parallel dump yes with `-j`\.[\s\S]*copy off-site, then delete old files\.'
target: { source: file, path: backup-as-is.md }
weight: 1
---
