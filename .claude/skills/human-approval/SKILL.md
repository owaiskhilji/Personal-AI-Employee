---
name: human-approval
description: Define rules for when a task MUST be moved to Needs_Approval instead of being finished
---

# Human Approval Skill

This skill defines the rules and procedures for determining when tasks must be escalated to human approval before completion.

## When to Require Human Approval

### Financial Transactions
- Spending company money exceeding predetermined threshold
- Processing payments or invoices
- Making purchases on behalf of the organization
- Approving expense reports
- Initiating refunds or credits

### External Communications
- Sending emails to clients, customers, or external parties
- Publishing content on social media platforms
- Posting on company blogs or websites
- Distributing press releases
- Sharing confidential information externally

### Data Management
- Deleting files, records, or databases
- Modifying sensitive customer data
- Accessing confidential information
- Transferring data to external systems
- Archiving or purging historical data

### System Changes
- Deploying code to production environments
- Making configuration changes to live systems
- Updating security settings or access controls
- Installing or removing software packages
- Changing network or infrastructure settings

### Legal and Compliance
- Signing contracts or agreements
- Making legal commitments
- Handling regulatory filings
- Managing intellectual property
- Disclosing proprietary information

### Personnel Matters
- Hiring or termination decisions
- Salary adjustments or promotions
- Performance reviews
- Disciplinary actions
- HR-related communications

## Approval Workflow Process

### Step 1: Recognition
- Identify if the task involves any of the sensitive actions
- Evaluate potential impact and risk level
- Determine if human oversight is required

### Step 2: Preparation
- Complete the Approval Request template
- Gather all relevant information and context
- Prepare supporting documentation if needed

### Step 3: Escalation
- Move task to Needs_Approval folder
- Notify appropriate stakeholders
- Provide clear timeline expectations

### Step 4: Monitoring
- Track approval status
- Follow up if approval is delayed
- Maintain task visibility during approval process

### Step 5: Execution
- Proceed with task upon approval
- Document approval decision
- Update task status accordingly

## Exception Handling

### Emergency Situations
- Critical security vulnerabilities may bypass normal approval
- System outages affecting business operations
- Legal emergencies requiring immediate response
- Life-threatening situations requiring action

### Pre-approved Categories
- Routine maintenance tasks with established procedures
- Pre-authorized spending within defined limits
- Standard communications with approved templates
- Scheduled activities with prior approval

## Stakeholder Identification

### Financial Approvals
- CFO, Finance Manager, or designated budget approver
- Department heads for budget within their domain
- Procurement team for purchasing decisions

### Communication Approvals
- Marketing Manager for external communications
- Legal team for contract-related matters
- PR/Communications team for public statements
- Direct supervisor for team communications

### Technical Approvals
- CTO or Technical Lead for system changes
- Security Officer for access control changes
- Infrastructure team for deployment approvals
- Quality Assurance for production releases

## Related Files

[Templates](./template.md)
[Reference](./reference.md)
[Examples](./examples/approval-scenario.md)