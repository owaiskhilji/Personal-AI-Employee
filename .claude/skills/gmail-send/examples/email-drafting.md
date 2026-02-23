# Email Drafting Example

## Original 'Needs_Action' Task
```
---
task_id: TASK-005
title: Follow up with client about missed deadline
status: Needs_Action
priority: P1
created_date: 2026-02-22
due_date: 2026-02-24
assigned_to: ai_employee
tags: [client, follow-up, deadline]
---

# Client Follow-up Task

## Description
Client ABC Corp missed the deadline for providing technical specifications for the integration project. Need to follow up and get updated timeline.

## Context
- Project: Integration with ABC Corp systems
- Original deadline: 2026-02-20
- Current status: Waiting for client specifications
- Impact: Project delay of 2+ days

## Action Required
Send follow-up email to client asking for updated timeline and status of specifications.

## Contacts
- Primary: john.smith@abccorp.com
- Manager: sarah.johnson@abccorp.com
```

## Recognition of Email Requirement
The AI recognizes this task requires sending a professional follow-up email to the client. Based on the task priority (P1) and client-facing nature, this requires careful wording to maintain the business relationship while addressing the delay.

## Email Draft Process

### Step 1: Template Selection
The AI selects the "General Inquiry Reply" template as the base since this is a follow-up requesting information.

### Step 2: Information Extraction
From the task, the AI extracts:
- Recipient: john.smith@abccorp.com
- CC: sarah.johnson@abccorp.com (manager)
- Topic: Integration project specifications
- Deadline: Originally 2026-02-20
- Current status: Waiting for client specifications
- Impact: Project delay of 2+ days

### Step 3: Drafting the Email

```markdown
---
email_type: general_inquiry_reply
priority: P1
---
Subject: Follow-up: Technical Specifications for ABC Corp Integration - Deadline Update

Dear John,

Thank you for your continued partnership on the integration project between our systems. I hope this email finds you well.

I am writing to follow up on the technical specifications needed for the ABC Corp integration project, which were originally due on February 20, 2026.

**Current Status:**
We are currently waiting for the technical specifications that will allow us to proceed with the integration work. The delay has put our project timeline at risk, with a potential impact of 2+ days to the overall delivery schedule.

**Request:**
Could you please provide:
1. An update on the status of the technical specifications
2. A revised timeline for when we can expect to receive these specifications
3. Any obstacles on your end that we might be able to help address

We understand that these specifications require coordination across multiple teams, and we appreciate the complexity involved. If there are any ways we can support your team in expediting this process, please let us know.

**Next Steps:**
Once we receive the specifications, we will be able to provide an updated project timeline and proceed with the integration work.

Thank you for your attention to this matter. I look forward to hearing from you soon.

Best regards,
AI Employee
Integration Project Manager
ai.employee@company.com

P.S. I'm also copying Sarah Johnson on this communication for visibility on the project timeline.
```

## Quality Assurance Check
Before sending, the AI performs the following checks:
- [x] Recipient email address is correct (john.smith@abccorp.com)
- [x] Subject line accurately reflects content (follow-up on specifications)
- [x] Tone is professional and diplomatic
- [x] Grammar and spelling are correct
- [x] All required information is included
- [x] CC recipient is appropriate (manager for visibility)
- [x] No banned words are present
- [x] Call to action is clear (requests specific items)
- [x] Professional closing is included

## Approval Requirement
The AI recognizes that this is a client communication with business impact, so it moves the task to "Needs_Approval" for human review before sending, following the Human Approval skill guidelines.

## Updated Task Status
The task is moved from "Needs_Action" to "Needs_Approval" with the following addition to the task file:

```markdown
## Email Draft
The following email draft has been prepared and requires approval before sending:

[Email content as above]

## Approval Required
This client communication requires manager approval before sending. Please review for tone and accuracy.
```

## Dashboard Update
The AI updates the Dashboard.md:
```markdown
## Recent Movements
- 2026-02-22: task_follow_up_client_missed_deadline.md moved from Needs_Action to Needs_Approval (awaiting approval for client email)

## Approval Queue
- task_follow_up_client_missed_deadline.md - Requires approval for client communication about missed deadline
```

## Human Review Outcome
After human review and approval, the email would be sent via the Gmail MCP tool, and the task would be moved to "Done" with a note indicating the email was sent and the response deadline.