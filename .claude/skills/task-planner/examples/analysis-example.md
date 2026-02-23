# Task Analysis Example

## Raw Email Input
Subject: URGENT: Client needs password reset ASAP - Invoice due today
From: support@example.com
Date: 2026-02-22

Hi team,

We have an urgent request from our premium client ABC Corp. Their account manager John Smith cannot access his account to approve today's invoice worth $50,000. He needs his password reset immediately so he can approve the payment before the end of business today.

This is time-sensitive as the payment is due today and any delay could affect our cash flow. Please prioritize this request.

Thanks,
Support Team

## Task Analysis Report

### Original Request
URGENT: Client needs password reset ASAP - Invoice due today

### Urgency Assessment
- **Deadline**: End of business today (2026-02-22)
- **Time Sensitivity**: High - Payment due today
- **External Pressures**: Premium client, financial impact, cash flow concerns

### Impact Assessment
- **Scope**: Customer-facing, affects premium client relationship
- **Financial Impact**: High - $50,000 invoice at stake
- **Business Impact**: Could affect cash flow and client satisfaction
- **Risk Level**: High - Potential loss of premium client

### Priority Justification
- **Assigned Priority**: P0 (Critical)
- **Reasoning**: Combination of immediate deadline, high financial impact ($50K invoice), premium client status, and potential business relationship risk warrants critical priority.
- **Keywords Identified**: "URGENT", "ASAP", "today", "cannot access", "premium client", "cash flow"

### Recommended Actions
1. Verify client identity and account details immediately
2. Reset password securely and notify client
3. Follow up to ensure client can access account
4. Monitor for successful invoice approval

### Dependencies
- Need to verify client account information
- Security protocols for password reset

### Estimated Timeline
- **Start Date**: Immediately
- **End Date**: Within 1 hour
- **Milestones**: Password reset completed, client notified, access confirmed

### Potential Risks
- Security breach if not verified properly
- Further delays if additional issues arise
- Client dissatisfaction if not resolved quickly

### Additional Notes
- This is a premium client account
- Invoice worth $50,000
- Time-sensitive for end-of-day payment processing

## Structured Task File

```markdown
---
task_id: TASK-001
title: Password reset for premium client ABC Corp
status: New
priority: P0
created_date: 2026-02-22
due_date: 2026-02-22
assigned_to: support_specialist
estimated_hours: 0.5
actual_hours: 0
tags: [client, urgent, security, premium]
dependencies: []
parent_task: null
---

# Password Reset for ABC Corp

## Description
Premium client John Smith from ABC Corp needs immediate password reset to access account and approve $50,000 invoice due today.

## Acceptance Criteria
- [ ] Client's password reset securely
- [ ] Client notified of new credentials
- [ ] Client confirms account access
- [ ] Invoice approved by end of day

## Urgency Level
Critical (P0) - Due to financial impact and client relationship

## Additional Context
- Premium client account
- $50,000 invoice pending approval
- Time-sensitive for cash flow
```

## Alternative Example: Lower Priority Task

### Raw Email Input
Subject: Update documentation for new feature

Could you please update the user documentation to include the new reporting feature we released last week? It's not urgent, just something to do when you have time.

Thanks!

### Structured Task File
```markdown
---
task_id: TASK-002
title: Update documentation for new reporting feature
status: New
priority: P2
created_date: 2026-02-22
due_date: 2026-03-01
assigned_to: technical_writer
estimated_hours: 2
actual_hours: 0
tags: [documentation, feature, update]
dependencies: []
parent_task: null
---

# Update Documentation for Reporting Feature

## Description
Update user documentation to include the new reporting feature released last week.

## Acceptance Criteria
- [ ] New reporting feature documented
- [ ] Screenshots updated if needed
- [ ] Documentation reviewed and published

## Urgency Level
Normal (P2) - No immediate deadline
```