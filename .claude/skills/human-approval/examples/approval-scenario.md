# Approval Scenario Example: LinkedIn Post

## Situation
The AI employee has drafted a LinkedIn post about the company's recent achievement and needs approval before publishing.

## Initial Task
**Task ID**: TASK-001
**Title**: Draft LinkedIn post about Q1 achievements
**Priority**: P2
**Status**: In Progress

## AI's Draft LinkedIn Post
```markdown
Exciting news! We're thrilled to announce that our innovative AI solutions have helped our clients achieve a 40% increase in operational efficiency this quarter. At TechCorp, we're committed to driving digital transformation and delivering exceptional results for our partners. Our dedicated team continues to push boundaries and create cutting-edge solutions that make a real difference. #AI #Innovation #TechCorp #DigitalTransformation #Q1Results
```

## Recognition of Approval Need
The AI recognizes that posting on the company's official LinkedIn account constitutes an external communication that requires human approval according to the Human Approval Skill guidelines.

## Action Taken
The AI moves the task from "Needs_Action" to "Needs_Approval" and prepares an approval request.

## Approval Request Created

```markdown
---
approval_id: APP-001
task_id: TASK-001
request_date: 2026-02-22
requested_by: AI_Employee
status: Pending
priority: P1
---

# Approval Request

## Summary
Request to publish a LinkedIn post announcing Q1 achievements and company's AI solutions' impact on client operational efficiency.

## Action Required
Publish the attached LinkedIn post to the company's official LinkedIn account.

## Business Context
Share positive company news about Q1 achievements to enhance brand visibility, showcase expertise in AI solutions, and strengthen relationships with current and potential clients.

## Risk Assessment
### Potential Risks
- Inaccurate representation of client results could damage credibility
- Overstatement of achievements might lead to unrealistic expectations
- Timing might conflict with other marketing initiatives

### Risk Mitigation
- Verify the 40% efficiency increase statistic with official reports
- Ensure claims align with company messaging guidelines
- Confirm post timing aligns with marketing calendar

### Risk Level
Medium

## Impact Analysis
### Financial Impact
Positive impact through increased brand visibility and potential lead generation

### Operational Impact
Enhanced company reputation and market positioning

### Reputational Impact
Significant impact as LinkedIn post will be publicly visible to clients, prospects, and industry peers

### Security Impact
None identified

## Alternatives Considered
- Post without approval (not acceptable per protocol)
- Modify post to be more generic (might reduce impact)
- Delay posting until next week (might miss timely opportunity)

## Recommendation
Proceed with the proposed LinkedIn post after verifying the statistics mentioned. The post aligns with marketing objectives and presents the company positively.

## Supporting Information
- Q1 results report: [link to internal report]
- Company LinkedIn posting guidelines: [link to guidelines]
- Previous similar posts for reference: [link to examples]

## Timeline
- **Requested Completion**: 2026-02-22 (within 2 hours)
- **Proposed Publish Time**: 2026-02-22 at 10:00 AM EST
- **Estimated Duration**: Immediate once approved

## Approval Options
- ✅ **YES**: Approve the LinkedIn post as drafted
- ❌ **NO**: Do not publish this post
- 🔄 **MODIFY**: Approve with suggested changes (please specify)

## Next Steps
- Upon approval: Publish post to LinkedIn at scheduled time
- Upon rejection: Archive post and notify marketing team of delay
- Upon modification: Update post per feedback and resubmit for approval

## Contact Information
- **AI Employee**: Available via internal messaging for clarifications
- **Stakeholders**: Marketing Manager, Communications Team

---

**Submitted by**: AI_Employee
**Date**: 2026-02-22
**Priority**: P1 - Requires immediate attention
```

## Task Movement
The AI moves the task file:
```
AI_Employee_Vault/
├── Needs_Action/
│   └── task_linkedin_post_q1_achievements.md (moved from here)
└── Needs_Approval/
    └── task_linkedin_post_q1_achievements.md (moved to here)
```

## Dashboard Update
The AI updates the Dashboard.md:
```markdown
## Recent Movements
- 2026-02-22: task_linkedin_post_q1_achievements.md moved from Needs_Action to Needs_Approval (awaiting approval for LinkedIn publication)

## Approval Queue
- task_linkedin_post_q1_achievements.md - Requires approval for LinkedIn post publication
```

## Human Response Scenario
The human reviewer approves the post with minor modifications:
- ✅ **APPROVED** with request to verify the 40% statistic before posting
- The AI verifies the statistic with the Q1 report
- The AI publishes the post to LinkedIn
- The task is moved from Needs_Approval to Done
- Dashboard is updated to reflect completion