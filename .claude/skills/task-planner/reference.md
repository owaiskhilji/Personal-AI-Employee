# Task Planner Reference Guide

## Priority-Determining Keywords

### Critical (P0) Keywords
These keywords typically indicate immediate attention is required:

#### Urgency Indicators
- URGENT
- CRITICAL
- EMERGENCY
- IMMEDIATE
- NOW
- RIGHT AWAY
- AS SOON AS POSSIBLE
- TODAY
- BY END OF DAY
- WITHIN HOUR
- IMMEDIATELY

#### Business Impact Indicators
- SECURITY
- BREACH
- VULNERABILITY
- COMPROMISED
- DOWNTIME
- OUTAGE
- SYSTEM FAILURE
- REVENUE
- PAYMENT
- INVOICE
- CASH FLOW
- LEGAL
- COMPLIANCE
- REGULATORY

#### Customer Impact Indicators
- CUSTOMER COMPLAINT
- VIP CLIENT
- PREMIUM CLIENT
- ENTERPRISE CLIENT
- CHURN RISK
- SLA VIOLATION
- CONTRACT
- AGREEMENT

### High (P1) Keywords
These keywords indicate important tasks requiring prompt attention:

#### Deadline Indicators
- ASAP
- BY TOMORROW
- THIS WEEK
- URGENTLY
- PRIORITY
- HIGH PRIORITY
- TIME-SENSITIVE
- DEADLINE
- DUE SOON
- UPCOMING

#### Impact Indicators
- FEATURE REQUEST
- BUG REPORT
- PERFORMANCE
- SLOW
- IMPROVEMENT
- ENHANCEMENT
- CUSTOMER REQUEST
- STAKEHOLDER REQUEST
- MANAGEMENT REQUEST

### Normal (P2) Keywords
These keywords indicate routine tasks with standard timelines:

#### Standard Indicators
- WHEN YOU HAVE TIME
- AT YOUR CONVENIENCE
- NEXT WEEK
- FUTURE
- PLANNING
- RESEARCH
- DOCUMENTATION
- MAINTENANCE
- ROUTINE
- GENERAL

## Keyword Scoring System

### P0 Score: 8+ points
- URGENT: 3 points
- CRITICAL: 3 points
- SECURITY: 4 points
- EMERGENCY: 3 points
- IMMEDIATE: 2 points
- NOW: 2 points
- TODAY: 2 points
- PAYMENT: 2 points
- INVOICE: 2 points
- DOWNTIME: 3 points
- OUTAGE: 3 points

### P1 Score: 4-7 points
- ASAP: 2 points
- URGENTLY: 2 points
- PRIORITY: 2 points
- TIME-SENSITIVE: 2 points
- DEADLINE: 2 points
- DUE SOON: 2 points
- CUSTOMER REQUEST: 2 points
- BUG REPORT: 2 points
- PERFORMANCE: 1 point

### P2 Score: 0-3 points
- WHEN YOU HAVE TIME: 1 point
- NEXT WEEK: 1 point
- RESEARCH: 1 point
- DOCUMENTATION: 1 point
- ROUTINE: 1 point
- GENERAL: 0 points

## Contextual Considerations

### Multi-Keyword Scenarios
When multiple priority keywords appear in the same request, consider the combination:
- "URGENT" + "PAYMENT" = Strong P0 indicator
- "ASAP" + "CUSTOMER REQUEST" = Likely P1
- "WHEN YOU HAVE TIME" + "DOCUMENTATION" = Clearly P2

### Negation Words
Be aware of negation words that may modify urgency:
- "Not urgent"
- "No rush"
- "Whenever convenient"
- "At leisure"

### Industry-Specific Keywords
Different industries may have specific terms that indicate priority:
- Healthcare: PATIENT SAFETY, MEDICAL, EMERGENCY DEPT
- Finance: TRANSACTION, FRAUD, ACCOUNT ACCESS
- E-commerce: ORDER, SHIPMENT, CART ABANDONMENT

## Priority Override Conditions

### Automatic P0 Upgrades
- Any security-related request
- System downtime affecting users
- Legal or compliance issues
- Premium client with revenue impact

### Automatic P2 Downgrades
- Requests marked as "low priority"
- Long-term planning items
- Research without deadlines
- Administrative tasks without urgency

## Validation Checklist

Before assigning priority, verify:
- [ ] Keywords align with actual urgency
- [ ] Business impact assessment matches priority
- [ ] Deadline requirements are realistic
- [ ] No conflicting priority indicators
- [ ] Stakeholder expectations are considered
- [ ] Resource availability is factored in