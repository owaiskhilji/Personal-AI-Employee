# Approval Request Template

## Markdown Template

```markdown
---
approval_id: APP-XXXX
task_id: TASK-XXXX
request_date: YYYY-MM-DD
requested_by: AI_Employee
status: Pending
priority: P1
---

# Approval Request

## Summary
[Provide a brief overview of what needs approval]

## Action Required
[Describe the specific action that requires approval]

## Business Context
[Explain why this action is necessary and what business objective it serves]

## Risk Assessment
### Potential Risks
- [List potential negative outcomes if this action is taken]

### Risk Mitigation
- [Describe measures in place to minimize risks]

### Risk Level
- [Low/Medium/High]

## Impact Analysis
### Financial Impact
- [Cost implications or revenue effects]

### Operational Impact
- [Effect on business operations]

### Reputational Impact
- [Potential effect on company reputation]

### Security Impact
- [Any security considerations]

## Alternatives Considered
- [List alternative approaches that were evaluated]

## Recommendation
[State the recommended course of action and reasoning]

## Supporting Information
- [Link to relevant documents, data, or research]

## Timeline
- **Requested Completion**: [Date by which approval is needed]
- **Proposed Start Date**: [When action would begin if approved]
- **Estimated Duration**: [How long the action will take]

## Approval Options
- ✅ **YES**: Proceed with the proposed action
- ❌ **NO**: Do not proceed with the proposed action
- 🔄 **MODIFY**: Proceed with modifications (please specify)

## Next Steps
- Upon approval: [Describe what happens next]
- Upon rejection: [Describe alternative plan if rejected]

## Contact Information
- **AI Employee**: [Contact method for follow-up questions]
- **Stakeholders**: [List of people who should be informed of decision]

---

**Submitted by**: AI_Employee
**Date**: YYYY-MM-DD
**Priority**: P1 - Requires immediate attention
```

## JSON Template

```json
{
  "approval_request": {
    "approval_id": "APP-XXXX",
    "task_id": "TASK-XXXX",
    "request_date": "YYYY-MM-DD",
    "requested_by": "AI_Employee",
    "status": "Pending",
    "priority": "P1",
    "summary": "Provide a brief overview of what needs approval",
    "action_required": "Describe the specific action that requires approval",
    "business_context": "Explain why this action is necessary and what business objective it serves",
    "risk_assessment": {
      "potential_risks": [
        "List potential negative outcomes if this action is taken"
      ],
      "risk_mitigation": [
        "Describe measures in place to minimize risks"
      ],
      "risk_level": "Low/Medium/High"
    },
    "impact_analysis": {
      "financial_impact": "Cost implications or revenue effects",
      "operational_impact": "Effect on business operations",
      "reputational_impact": "Potential effect on company reputation",
      "security_impact": "Any security considerations"
    },
    "alternatives_considered": [
      "List alternative approaches that were evaluated"
    ],
    "recommendation": "State the recommended course of action and reasoning",
    "supporting_information": "Link to relevant documents, data, or research",
    "timeline": {
      "requested_completion": "Date by which approval is needed",
      "proposed_start_date": "When action would begin if approved",
      "estimated_duration": "How long the action will take"
    },
    "approval_options": {
      "yes": "Proceed with the proposed action",
      "no": "Do not proceed with the proposed action",
      "modify": "Proceed with modifications (please specify)"
    },
    "next_steps": {
      "on_approval": "Describe what happens next",
      "on_rejection": "Describe alternative plan if rejected"
    },
    "contact_information": {
      "ai_employee": "Contact method for follow-up questions",
      "stakeholders": "List of people who should be informed of decision"
    }
  }
}
```

## Simplified Template for Quick Approvals

```markdown
---
approval_needed_for: [Brief description]
submitted_on: YYYY-MM-DD
expected_response_by: YYYY-MM-DD
---

## Action Required: [Specific action]

**Summary**: [One-sentence summary]

**Justification**: [Why this is needed]

**Potential Impact**: [What happens if approved/rejected]

**Decision Needed By**: [Date/time]

**Approve** □  **Reject** □  **Modify** □

*Comments*: ________________________________
```