# Task Analysis Report Template

## Markdown Template

```markdown
---
task_id: TASK-XXXX
title: Brief task description
status: New
priority: P2
created_date: YYYY-MM-DD
due_date: YYYY-MM-DD
assigned_to: team_member
estimated_hours: XX
actual_hours: XX
tags: [tag1, tag2, tag3]
dependencies: []
parent_task: null
---

# Task Analysis Report

## Original Request
[Copy the original request or task description here]

## Urgency Assessment
- **Deadline**: [Date or time constraint]
- **Time Sensitivity**: [High/Medium/Low]
- **External Pressures**: [Any external factors creating urgency]

## Impact Assessment
- **Scope**: [Individual/Team/Company/Customer]
- **Financial Impact**: [High/Medium/Low/None]
- **Business Impact**: [Description of potential impact]
- **Risk Level**: [High/Medium/Low]

## Priority Justification
- **Assigned Priority**: [P0/P1/P2]
- **Reasoning**: [Detailed explanation of why this priority level was chosen]
- **Keywords Identified**: [List any priority-indicating keywords found]

## Recommended Actions
1. [Action item 1]
2. [Action item 2]
3. [Action item 3]

## Dependencies
- [List any dependencies that must be resolved first]

## Estimated Timeline
- **Start Date**: [Expected start date]
- **End Date**: [Expected completion date]
- **Milestones**: [Key checkpoints]

## Potential Risks
- [List any risks that could impact completion]

## Additional Notes
[Any other relevant information]
```

## JSON Template

```json
{
  "task_analysis": {
    "task_id": "TASK-XXXX",
    "title": "Brief task description",
    "original_request": "Copy the original request or task description here",
    "urgency_assessment": {
      "deadline": "Date or time constraint",
      "time_sensitivity": "High/Medium/Low",
      "external_pressures": "Any external factors creating urgency"
    },
    "impact_assessment": {
      "scope": "Individual/Team/Company/Customer",
      "financial_impact": "High/Medium/Low/None",
      "business_impact": "Description of potential impact",
      "risk_level": "High/Medium/Low"
    },
    "priority_assignment": {
      "assigned_priority": "P0/P1/P2",
      "reasoning": "Detailed explanation of why this priority level was chosen",
      "keywords_identified": ["List any priority-indicating keywords found"]
    },
    "recommended_actions": [
      "Action item 1",
      "Action item 2",
      "Action item 3"
    ],
    "dependencies": [
      "List any dependencies that must be resolved first"
    ],
    "timeline": {
      "start_date": "Expected start date",
      "end_date": "Expected completion date",
      "milestones": ["Key checkpoints"]
    },
    "potential_risks": [
      "List any risks that could impact completion"
    ],
    "metadata": {
      "status": "New",
      "created_date": "YYYY-MM-DD",
      "due_date": "YYYY-MM-DD",
      "assigned_to": "team_member",
      "estimated_hours": XX,
      "actual_hours": XX,
      "tags": ["tag1", "tag2", "tag3"],
      "dependencies": [],
      "parent_task": null
    }
  }
}
```