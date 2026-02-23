---
name: task-planner
description: Instructions on how to analyze a task's urgency and impact to assign P0 (Critical), P1 (High), or P2 (Normal) priorities
---

# Task Planner Skill

This skill provides guidelines for analyzing tasks and assigning appropriate priority levels based on urgency and impact assessment.

## Priority Levels

### P0 (Critical)
- **Definition**: Immediate attention required, system/business-critical
- **Response Time**: Within 1 hour
- **Examples**:
  - System outages affecting production
  - Security breaches or vulnerabilities
  - Critical client issues affecting revenue
  - Legal or compliance emergencies

### P1 (High)
- **Definition**: Important tasks requiring prompt attention
- **Response Time**: Within 4 hours
- **Examples**:
  - Client requests with tight deadlines
  - Important feature implementations
  - Bug fixes affecting user experience
  - Upcoming deliverables due soon

### P2 (Normal)
- **Definition**: Routine tasks with standard timelines
- **Response Time**: Within 24 hours
- **Examples**:
  - General administrative tasks
  - Research and planning activities
  - Documentation updates
  - Routine maintenance tasks

## Urgency Assessment Factors

### High Urgency Indicators
- Time-sensitive deadlines
- External dependencies
- Client-facing impacts
- Regulatory requirements
- Revenue implications

### Low Urgency Indicators
- Long-term planning items
- Optional enhancements
- Research activities
- Internal process improvements

## Impact Assessment Factors

### High Impact Indicators
- Affects multiple users/customers
- Financial implications
- Brand/reputation risk
- Compliance concerns
- System-wide effects

### Low Impact Indicators
- Single-user issues
- Minor improvements
- Internal tool adjustments
- Non-critical documentation

## Priority Assignment Process

1. **Evaluate Urgency**: Assess time sensitivity and deadline requirements
2. **Assess Impact**: Determine scope and consequence of delay
3. **Cross-reference Keywords**: Look for priority indicators in content
4. **Consider Dependencies**: Identify related tasks or blocking items
5. **Assign Priority**: Combine urgency and impact scores to determine level
6. **Validate**: Double-check assignment against examples and guidelines

## Decision Matrix

| Urgency | Impact | Priority |
|---------|--------|----------|
| High | High | P0 (Critical) |
| High | Medium | P1 (High) |
| Medium | High | P1 (High) |
| Medium | Medium | P2 (Normal) |
| Low | Low | P2 (Normal) |

## Escalation Guidelines
- If uncertain, err on the side of higher priority
- Consult with stakeholders for borderline cases
- Document reasoning for priority assignments
- Review and adjust priorities as circumstances change

## Related Files

[Templates](./template.md)
[Reference](./reference.md)
[Examples](./examples/analysis-example.md)