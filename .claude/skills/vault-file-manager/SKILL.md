---
name: vault-file-manager
description: Conventions for managing AI_Employee_Vault folders
---

# Vault File Manager Skill

This skill provides conventions and procedures for managing files within the AI Employee Vault system.

## Vault Path
All operations must strictly follow the path: `G:/hacka/Hacakthon 0/ai-employee/AI_Employee_Vault/`

## File Naming Conventions
- Use snake_case for all file names
- Format: `<category>_<description>_<optional_date>.md`
- Examples:
  - `task_project_setup_20260222.md`
  - `meeting_notes_client_discussion.md`
  - `research_ai_models_comparison.md`

## Folder Structure and Logic
The vault follows a workflow-based folder structure:

### Inbox
- Contains newly created or received files
- Files here need initial triage and categorization
- Move files out of Inbox within 24 hours

### Needs_Action
- Contains files requiring immediate attention
- Tasks assigned to team members
- Active work items

### Needs_Approval
- Contains completed work awaiting review
- Files requiring sign-off before finalization
- Quality assurance items

### Done
- Completed and approved files
- Archive for reference
- Final versions of deliverables

## File Movement Logic
Files should move through the system in a linear fashion:
1. New files start in Inbox
2. Triage moves to either Needs_Action or Needs_Approval
3. Work completion moves to Needs_Approval
4. Approval moves to Done

## Dashboard Updates
After any file operation, always update `Dashboard.md` to reflect:
- Current status of files
- Count of files in each folder
- Recently moved files
- Pending actions

## Security Rules
- All files must remain within the vault directory
- No external sharing without approval
- Regular backup procedures must be followed
- Access limited to authorized personnel only

## Related Files

[Templates](./template.md)
[Reference](./reference.md)
[Examples](./examples/move-logic.md)