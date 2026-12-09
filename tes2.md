Below is the revised proposal. The methodology section now defines the assessment rules, while Phase 3 contains the actual validation, analysis and scoring work.

# Reco-Enabled Salesforce Security Configuration and Posture Assessment

**Prepared for:** [Client Name]  
**Prepared by:** [Consulting Firm]  
**Proposal date:** [Date]  
**Version:** 0.2  
**Proposal validity:** [Expiration Date]  
**Classification:** Confidential  

This proposal is subject to the applicable Master Services Agreement, Data Processing Agreement and other governing terms between [Client Name] (“Client”) and [Consulting Firm] (“Provider”).

A detailed assessment plan and rules of engagement will be completed during Phase 1.

## 1. Executive Summary

### 1.1 Client Context

[Client] uses Salesforce to support [describe relevant business services, departments and processes]. The environment contains business-critical data, user identities, privileged access, connected applications and third-party integrations.

Security weaknesses involving identity, permissions, integration access or configuration could expose the Client to unauthorized access, data loss, fraud, regulatory exposure or business disruption.

The Provider proposes a security configuration and posture assessment using Reco as the primary evidence-collection and analytics platform.

Reco will analyze supported Salesforce identity, permission, connected-application, configuration-posture and activity signals. The Provider will lead the engagement, oversee the use of Reco, validate material observations, incorporate business context, determine final risk ratings and produce the final assessment report and remediation roadmap.

Reco-generated observations will be treated as candidate findings—not final assessment conclusions.

### 1.2 Assessment Objectives

The assessment is intended to:

- Establish the current security posture of the in-scope Salesforce environment.
- Identify material configuration weaknesses.
- Evaluate human, privileged, third-party, integration and non-human identities.
- Identify excessive, dormant or inappropriate access.
- Review connected applications, OAuth permissions and SaaS integrations.
- Identify sensitive-data exposure and high-risk access conditions.
- Evaluate available logging, monitoring and detection capabilities.
- Validate and prioritize security findings based on business risk.
- Provide actionable remediation recommendations.
- Establish a prioritized security-improvement roadmap.

### 1.3 Expected Outcomes

The engagement is expected to provide:

- Improved visibility into Salesforce identities, permissions and integrations
- A documented view of the current security posture
- A validated, evidence-based findings register
- Prioritized recommendations based on business impact
- Clear ownership and sequencing of remediation activities
- An executive summary of material risks and required decisions
- A baseline for continuous monitoring and future reassessment

## 2. Service Scope

### 2.1 In-Scope Salesforce Organizations and Environments

The final scope will be confirmed during Phase 1.

| Scope element | Agreed scope |
|---|---|
| Salesforce organizations | [List] |
| Production environments | [List] |
| Sandbox environments | [List or excluded] |
| Salesforce products/clouds | [List] |
| Identity providers | [List] |
| Connected applications | [List or all visible to Reco] |
| Integration and service accounts | [List or all visible to Reco] |
| Geographic boundaries | [Specify] |
| Evidence period | [Specify] |
| Regulatory requirements | [Specify] |

Only environments and components expressly identified in the agreed scope will be assessed.

### 2.2 In-Scope Security Control Domains

Subject to Reco coverage, licensing and evidence availability, the assessment may include:

1. **Security governance**
   - Administrative ownership
   - Security policies
   - Access-review governance
   - Risk-management responsibilities

2. **Authentication and session security**
   - Multifactor authentication
   - Single sign-on and federation
   - Login restrictions
   - Session configuration
   - Break-glass access

3. **Identity lifecycle**
   - User provisioning
   - Role changes
   - Deprovisioning
   - Dormant or inactive accounts
   - Former employees and contractors

4. **Privileged access**
   - Administrative privileges
   - High-risk system permissions
   - Privileged role assignments
   - Separation of duties

5. **Authorization and data sharing**
   - Profiles
   - Permission sets and groups
   - Roles and sharing rules
   - Object-, field- and record-level access
   - Public or overly broad access

6. **Connected applications and integrations**
   - OAuth applications and scopes
   - API access
   - Integration accounts
   - SaaS-to-SaaS connections
   - Third-party and non-human identities

7. **Data protection**
   - Sensitive-data access
   - Data exports
   - Data-sharing conditions
   - Classification and encryption configuration
   - Potential public exposure

8. **Security configuration**
   - Salesforce Security Health Check
   - Reco configuration controls
   - Login and network policies
   - Installed packages
   - Configuration drift

9. **Logging and monitoring**
   - Available audit and login information
   - Event Monitoring
   - Anomalous activity
   - Privilege changes
   - High-risk data-export activity

10. **AI and agent security, where applicable**
    - Agentforce identities
    - AI-connected applications
    - Agent permissions
    - Data accessible to agents
    - Non-human identity oversight

### 2.3 Assessment Sizing Parameters

Effort, schedule and fees will be based on:

- Number of Salesforce organizations
- Number of production and non-production environments
- Salesforce products and editions
- Number of users and administrators
- Number of integration, service and non-human identities
- Number of profiles and permission sets
- Number of privileged-permission assignments
- Number of connected applications and integrations
- Installed managed and unmanaged packages
- Reco and Salesforce licensing
- Availability and retention of activity data
- Number of required stakeholder workshops
- Applicable regulatory or framework mappings
- Number and format of deliverables
- Remediation or retesting requirements

Material differences between estimated and actual sizing may require change control.

### 2.4 Out-of-Scope Items

Unless expressly included, the following are outside scope:

- Penetration or exploitation testing
- Source-code review
- Apex, Lightning, Visualforce or Flow security testing
- Detailed business-logic testing
- Salesforce-managed infrastructure
- Salesforce tenant-isolation testing
- Full security assessment of connected external systems
- Full security review of third-party packages
- Regulatory or compliance certification
- Digital forensics or incident response
- Remediation implementation
- Finding closure or retesting
- Production configuration changes
- Controls or products unsupported by the authorized Reco connector

## 3. Assessment Basis and Evaluation Method

This section defines the rules and criteria that will govern the assessment. The actual validation, analysis, scoring and roadmap-development activities will occur during Phase 3.

### 3.1 Applicable Standards and Security Baselines

The assessment will use an agreed combination of:

- Salesforce Security Health Check
- Salesforce Well-Architected Trust guidance
- Client policies and configuration standards
- Applicable NIST control and assessment guidance
- Reco-supported Salesforce controls
- Applicable contractual or regulatory requirements

Salesforce Security Health Check will be treated as one evidence source, not as a complete security assessment.

Where different standards produce conflicting recommendations, Client-specific requirements and risk tolerance will be used to determine the applicable assessment criteria.

The Provider will not claim assessment against a named benchmark unless the benchmark title, version, applicability and licensing have been confirmed.

### 3.2 Assessment Methods and Evidence Sources

The assessment may use the following methods:

- **Examine:** Review configuration evidence, documents, reports, logs and system-generated information.
- **Interview:** Conduct discussions with administrators, security, IAM, privacy and application stakeholders.
- **Test:** Perform authorized, non-destructive validation of selected control behavior.

Potential evidence sources include:

- Reco observations, reports and exports
- Salesforce Security Health Check
- Salesforce-native configuration information
- Identity and permission data
- Connected-application information
- Available login and activity information
- Audit information
- Client policies and standards
- Architecture and data-flow documentation
- Stakeholder interviews
- Screenshots or other approved evidence

The selected methods, expected depth and evidence requirements will be documented in the Phase 1 assessment plan.

### 3.3 Role and Coverage of Reco

Reco will be the primary automated evidence-collection and analytics platform.

Reco may be used to assess supported:

- Identities and account status
- Roles, privileges and permissions
- Connected applications
- OAuth permissions and integrations
- SaaS-to-SaaS relationships
- Configuration-posture signals
- Data-access and exposure conditions
- Available activity and behavioral signals
- Policy violations and configuration drift

Exact coverage will depend on:

- Salesforce products and organizations in scope
- Reco connector capabilities
- Approved OAuth or API permissions
- Salesforce and Reco licensing
- Available activity telemetry
- Native evidence-retention periods
- The agreed observation period

The Provider will produce a Reco control-coverage matrix during Phase 1. The matrix will identify supported controls, evidence sources, coverage limitations and areas requiring manual validation.

Reco observations will not automatically constitute final findings. The Provider remains accountable for validation, risk interpretation, prioritization and final conclusions.

### 3.4 Evidence Sufficiency and Traceability Requirements

A material finding must have sufficient evidence to support:

- The observed condition
- The affected environment or component
- The relevant control requirement
- The potential security impact
- The final risk conclusion

Evidence will be considered sufficient when it is:

- Relevant to the finding
- Attributable to the in-scope environment
- Current enough to represent the assessed state
- Complete enough to support the conclusion
- Corroborated where the risk warrants additional assurance

Each material finding will be traceable to an evidence source.

Evidence records will identify, where applicable:

- Evidence source
- Collection date
- Salesforce organization
- Relevant control
- Reviewer
- Validation status
- Known limitation

Where sufficient evidence is unavailable, the observation will be:

- Excluded from the final findings
- Classified as an unverified observation
- Presented as a limitation
- Subject to additional evidence collection, if approved

### 3.5 Risk-Rating Criteria

Reco’s native severity will be treated as an input and will not automatically become the final assessment rating.

Final severity will consider:

- Likelihood of compromise or misuse
- Business impact
- Data sensitivity
- Level of privilege
- External or internal exposure
- Number of affected identities or records
- Exploitability
- Existing compensating controls
- Detection and response capability
- Regulatory or contractual consequences

Findings will be classified as:

| Rating | General definition |
|---|---|
| Critical | Immediate or highly probable exposure with potentially severe business impact |
| High | Credible exposure that could result in material business or security impact |
| Moderate | Meaningful weakness with limited likelihood, impact or exposure |
| Low | Limited weakness presenting relatively minor risk |
| Informational | Observation or improvement opportunity without a current material exposure |

The detailed rating model will be provided in an appendix or the assessment plan.

Final risk acceptance remains the Client’s responsibility.

### 3.6 Quality-Assurance Requirements

The assessment will apply the following quality requirements:

- Material findings must be supported by traceable evidence.
- Severity ratings must follow the agreed rating criteria.
- Business context and compensating controls must be considered.
- Salesforce-specific interpretations must receive specialist review where appropriate.
- Material findings must undergo engagement-lead review.
- The draft report must undergo technical peer review.
- The Client must have an opportunity to correct factual inaccuracies.
- Coverage limitations must be disclosed in the final report.

**Internal dependency:** [Confirm Salesforce SME before proposal issuance.]

## 4. Service Delivery Approach

### 4.1 Phase 1: Initiation, Access and Assessment Planning

Activities:

- Conduct the engagement kickoff.
- Confirm objectives and success criteria.
- Confirm Salesforce organizations and products.
- Validate assessment sizing.
- Identify stakeholders and responsibilities.
- Confirm Reco licensing and connector availability.
- Review and approve requested connector permissions.
- Confirm evidence and data-handling requirements.
- Establish the observation period.
- Collect architecture and security documentation.
- Schedule discovery and validation workshops.
- Develop the assessment plan.
- Produce the Reco control-coverage matrix.

Outputs:

- Approved assessment plan
- Confirmed scope and sizing
- Responsibility matrix
- Evidence request
- Reco control-coverage matrix
- Approved access model
- Confirmed schedule

**Exit criteria:** Scope, access, responsibilities and authorized activities are agreed.

### 4.2 Phase 2: Reco Assessment, Evidence Collection and Workshops

Activities:

- Connect authorized Salesforce organizations to Reco.
- Confirm successful and complete data collection.
- Execute applicable Reco posture and policy checks.
- Collect Salesforce Security Health Check evidence.
- Collect supported identity and account-status evidence.
- Collect privileged-access and permission evidence.
- Collect connected-application and OAuth evidence.
- Collect service, integration and non-human identity evidence.
- Collect supported data-exposure and export evidence.
- Collect available activity and anomaly evidence.
- Conduct administrator, security and IAM workshops.
- Develop the initial candidate-observations inventory.

Outputs:

- Reco assessment results
- Evidence inventory
- Candidate-observations register
- Preliminary coverage and limitations statement

**Exit criteria:** Required evidence has been collected and candidate observations are available for validation.

### 4.3 Phase 3: Consultant Validation, Risk Analysis and Roadmap Development

Activities:

- Review Reco-generated observations.
- Remove duplicate or unsupported observations.
- Investigate potential false positives.
- Validate affected identities, permissions and configurations.
- Obtain relevant business and operational context.
- Evaluate legitimate business requirements.
- Evaluate compensating controls.
- Determine whether evidence is sufficient.
- Obtain Salesforce SME review where required.
- Assign final severity ratings.
- Identify root causes and recurring themes.
- Develop remediation recommendations.
- Prioritize recommendations by risk, dependency and effort.
- Develop immediate, near-term and strategic actions.
- Prepare the draft remediation roadmap.

Outputs:

- Validated findings register
- Final severity ratings and rationale
- Root-cause and thematic analysis
- Draft remediation roadmap
- Updated coverage and limitations statement

**Exit criteria:** Findings have sufficient evidence and quality review for Client presentation.

### 4.4 Phase 4: Reporting and Executive Readout

Activities:

- Prepare the draft technical assessment report.
- Conduct Client factual-accuracy review.
- Resolve comments and disputed findings.
- Finalize the findings register.
- Finalize the remediation roadmap.
- Prepare the executive presentation.
- Conduct the executive readout.
- Confirm next steps and optional services.

Outputs:

- Final technical assessment report
- Final findings register
- Prioritized remediation roadmap
- Executive presentation

**Exit criteria:** Final deliverables are submitted and the agreed acceptance process is completed.

## 5. Governance and Responsibilities

### 5.1 Delivery Team and Required Roles

The anticipated delivery team includes:

- Client executive sponsor
- Client engagement contact
- Client Salesforce administrator
- Client security and IAM representatives
- Provider engagement lead
- Provider assessment consultants
- Salesforce SME
- Reco platform-support contact
- Client data, privacy or application owners, as required

Named resources will be confirmed before kickoff.

### 5.2 Client, Provider, Reco and Salesforce SME Responsibilities

| Party | Primary responsibilities |
|---|---|
| Client executive sponsor | Executive decisions, escalation and risk ownership |
| Client engagement contact | Coordination, scheduling and dependency management |
| Client Salesforce administrator | Access authorization, evidence and configuration context |
| Client security and IAM teams | Policies, identity context and compensating controls |
| Provider engagement lead | Scope, governance, quality and Client communication |
| Provider assessment team | Evidence review, validation, analysis and reporting |
| Salesforce SME | Platform-specific validation and remediation review |
| Reco support | Connector and platform-support activities, as applicable |

### 5.3 Communication and Reporting Cadence

The engagement will use:

- Engagement kickoff
- Weekly status meetings
- Technical validation workshops
- Risks, assumptions, issues and dependencies log
- Decision and action log
- Draft-findings review
- Executive readout

Status reporting will cover:

- Work completed
- Upcoming activities
- Decisions required
- Risks and issues
- Client dependencies
- Scope and schedule status

### 5.4 Escalation and Change Control

Material issues will be escalated to the designated Client and Provider contacts.

Examples include:

- Delayed or incomplete access
- Unexpected connector limitations
- Evidence indicating possible active compromise
- Significant scope expansion
- Data-handling concerns
- Unavailability of required stakeholders
- Schedule or commercial impact

Changes affecting scope, schedule, staffing, deliverables or fees will require documented approval before additional work begins.

## 6. Access, Data Handling and Security

### 6.1 Reco Connector and Access Requirements

Before connection:

- In-scope Salesforce organizations will be confirmed.
- Required OAuth or API scopes will be documented.
- The Client will approve the connector and permissions.
- The integration identity and owner will be identified.
- Data accessible to Reco will be documented.
- Connector-removal procedures will be agreed.
- Escalation contacts will be confirmed.

No connector will be established without Client authorization.

### 6.2 Least-Privilege Requirements

- Reco and assessor access will use least privilege.
- Read-only permissions will be used where supported and verified.
- Client credentials will not be shared with Provider personnel.
- No production configuration changes will be made under the base assessment.
- Automated remediation will remain disabled unless separately authorized.
- Temporary assessor access will be removed at engagement closure.

### 6.3 Data Retention and Destruction

Before evidence collection, the parties will agree:

- Data and metadata to be collected
- Evidence-transfer method
- Storage location
- Retention period
- Authorized users
- Encryption requirements
- Data-residency requirements
- Evidence-destruction or return procedures

Data handling will follow the applicable MSA, DPA and Client policies.

### 6.4 Confidentiality, Privacy and Data Residency

Assessment evidence and reports will be treated as confidential.

The Provider will:

- Restrict access to authorized personnel.
- Use approved storage and collaboration systems.
- Avoid unnecessary collection of business data.
- Protect evidence during transmission and storage.
- Follow applicable privacy and residency requirements.
- Escalate suspected exposure or mishandling promptly.

## 7. Service Deliverables and Acceptance Criteria

### 7.1 Assessment Plan

The assessment plan will document:

- Objectives
- Scope
- Assessment methods
- Evidence requirements
- Roles and responsibilities
- Authorized activities
- Schedule
- Access requirements
- Data-handling procedures
- Escalation contacts

### 7.2 Reco Control-Coverage Matrix

The matrix will identify:

- Security control domain
- Reco check or evidence source
- Salesforce environment covered
- Assessment status
- Required manual validation
- Licensing or telemetry dependency
- Known limitation

### 7.3 Validated Findings Register

The register will include:

- Finding identifier
- Title and severity
- Affected environment
- Supporting evidence
- Business and security impact
- Recommendation
- Priority
- Validation status
- Client response, where provided

### 7.4 Technical Assessment Report

The report will include:

- Executive overview
- Scope
- Assessment basis and methods
- Reco coverage
- Detailed findings
- Risk analysis
- Recommendations
- Coverage limitations
- Supporting technical information

### 7.5 Prioritized Remediation Roadmap

The roadmap will organize recommendations into:

- Immediate actions
- Near-term improvements
- Strategic improvements

Where practical, it will identify:

- Dependencies
- Indicative effort
- Recommended owner
- Suggested sequencing
- Potential quick wins

### 7.6 Executive Presentation

The presentation will summarize:

- Overall Salesforce security posture
- Material risks
- Common themes and root causes
- Business implications
- Priority recommendations
- Decisions or investments required
- Recommended next steps

### 7.7 Review and Acceptance Process

A deliverable will be ready for acceptance when it:

- Covers the agreed scope.
- Identifies material coverage limitations.
- Provides evidence for material findings.
- Includes severity rationale.
- Provides actionable recommendations.
- Completes the agreed quality reviews.
- Incorporates the agreed Client review cycle.

The Client will provide consolidated comments within [X] business days. The engagement includes [one/two] consolidated revision cycles.

## 8. Schedule and Milestones

The final schedule will be confirmed after scope validation and sizing.

| Milestone | Target date |
|---|---|
| Contract execution | [Date] |
| Engagement kickoff | [Date] |
| Scope and access confirmed | [Date] |
| Reco connection completed | [Date] |
| Evidence collection completed | [Date] |
| Validation workshops completed | [Date] |
| Draft report delivered | [Date] |
| Executive readout | [Date] |
| Final report delivered | [Date] |

## 9. Client Responsibilities and Dependencies

The Client will:

- Identify all in-scope Salesforce organizations and products.
- Confirm Salesforce and Reco licensing.
- Authorize required connector permissions.
- Provide appropriate administrators and application owners.
- Provide architecture, integration and policy documentation.
- Explain legitimate access requirements and compensating controls.
- Participate in workshops and finding validation.
- Provide applicable risk criteria and regulatory requirements.
- Review deliverables within agreed timeframes.
- Inform the Provider of material configuration changes.
- Retain responsibility for risk-acceptance and remediation decisions.

Delays in access, evidence, decisions or stakeholder availability may require schedule or commercial adjustment.

## 10. Optional Services

### 10.1 Remediation Planning

Optional workshops may include:

- Remediation ownership
- Implementation sequencing
- Effort estimation
- Dependency analysis
- Implementation planning

### 10.2 Remediation Implementation

Subject to separate scope and authorization, the Provider may assist with:

- Configuration remediation
- Permission and access redesign
- Connected-application hardening
- Policy tuning
- Logging and monitoring improvements

Production changes will follow the Client’s change-management process.

### 10.3 Retesting and Closure Validation

Optional retesting may include:

- Recollection of relevant Reco evidence
- Validation of configuration changes
- Review of remediation evidence
- Closure or revised disposition of findings
- Updated findings register

### 10.4 Continuous Reco Monitoring

Optional ongoing services may include:

- Reco policy configuration and tuning
- Continuous posture monitoring
- Alert-review procedures
- Dashboard and reporting configuration
- Configuration-drift monitoring
- Periodic security reviews

## 11. Fees and Commercial Terms

**Commercial model:** [Fixed fee/Time and materials]  
**Base assessment fee:** [$Amount]  
**Optional-services fee:** [$Amount or separate estimate]  
**Payment schedule:** [Specify]  
**Expenses:** [Specify]  
**Taxes:** [Specify]  
**Proposal validity:** [Date]  

Pricing is based on the scope and sizing assumptions in this proposal. Material changes will be managed through change control.

## 12. Assumptions

This proposal assumes:

- The Client has the required Reco subscription and Salesforce connector.
- Reco supports the agreed Salesforce products and organizations.
- Required Salesforce and Reco licenses are active.
- Connector permissions are approved on schedule.
- Client-provided information is accurate and complete.
- Required stakeholders are available.
- Relevant configuration and activity data remain available.
- No material configuration changes occur without notification.
- Delivery will be remote unless otherwise agreed.
- The Client will provide consolidated review comments.
- A qualified Salesforce SME will be available for material finding validation.
- Reco support will be available for connector or product issues where required.

## 13. Exclusions and Assessment Limitations

The assessment represents a point-in-time evaluation based on the systems, configuration, permissions, telemetry and evidence available during the engagement.

Reco coverage is limited to supported Salesforce products, objects, identities, integrations, configuration signals, activity data, connector permissions, licensing and observation periods.

Automated tools and evidence sampling may not identify every vulnerability, control weakness, unauthorized activity or compromise. Reco observations do not automatically constitute final findings.

The assessment does not:

- Guarantee the absence of vulnerabilities or compromise
- Constitute a compliance certification or legal opinion
- Review unsupported or inaccessible controls
- Assess Salesforce-managed infrastructure
- Include custom-code or business-logic review
- Include penetration testing
- Include production remediation
- Include retesting unless expressly purchased

Configuration changes made after evidence collection are outside the assessed state.

## 14. Authorization and Acceptance

By accepting this proposal, the Client authorizes:

- Connection of agreed Salesforce organizations to Reco
- The documented non-destructive assessment activities
- Collection and analysis of approved evidence
- Participation of named Client personnel
- Delivery under the applicable MSA, DPA and statement of work

### Client Authorization

**Name:** __________________________  
**Title:** __________________________  
**Signature:** ______________________  
**Date:** ___________________________  

### Provider Authorization

**Name:** __________________________  
**Title:** __________________________  
**Signature:** ______________________  
**Date:** ___________________________  

## Appendices

- **Appendix A:** Scope and Sizing Questionnaire
- **Appendix B:** Reco Salesforce Control-Coverage Matrix
- **Appendix C:** Risk-Rating Model
- **Appendix D:** Sample Finding Format
- **Appendix E:** Responsibility Matrix
- **Appendix F:** Detailed Deliverable Outlines

Before external distribution, confirm the Salesforce SME, Reco connector permissions, licensed control coverage, evidence-retention requirements, delivery schedule, review cycles and commercial model.
