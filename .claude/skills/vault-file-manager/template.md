# Task Metadata Templates

## Header Template for New Task Files

```markdown
---
status: Inbox
priority: Medium
created_date: YYYY-MM-DD
due_date: YYYY-MM-DD (optional)
assigned_to: (optional)
tags: [tag1, tag2]
dependencies: []
related_files: []
---

# Task Title

## Description
Brief description of the task

## Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

## Notes
Additional notes and context

## Resources
- Links to relevant resources
- Reference materials
```

## Status Options
- `Inbox`: Newly created, needs triage
- `Needs_Action`: Requires immediate attention
- `Needs_Approval`: Work completed, awaiting review
- `Done`: Approved and completed
- `On_Hold`: Temporarily paused
- `Cancelled`: No longer needed

## Priority Options
- `Low`: Can be scheduled for later
- `Medium`: Standard priority
- `High`: Requires attention soon
- `Critical`: Immediate attention required

## Tag Options
Common tags to categorize tasks:
- `development`: Coding and implementation
- `research`: Investigation and analysis
- `documentation`: Writing and updating docs
- `meeting`: Meeting notes and follow-ups
- `bug_fix`: Issues and fixes
- `feature`: New functionality
- `review`: Quality assurance
- `testing`: QA and validation