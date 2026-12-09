Below is a complete proposal draft updated to position Reco as the primary assessment platform. Bracketed items require confirmation before client delivery.

---

# Reco-Enabled Salesforce Security Configuration and Posture Assessment

**Prepared for:** [Client Name]  
**Prepared by:** [Consulting Firm]  
**Proposal date:** [Date]  
**Version:** 0.1  
**Proposal validity:** [Expiration Date]  
**Classification:** Confidential  

## 1. Executive Summary

[Consulting Firm] proposes to conduct a security configuration and posture assessment of [Client’s] Salesforce environment using Reco as the primary evidence-collection and analytics platform.

Reco will assess supported Salesforce identity, permission, connected-application, configuration-posture and activity signals. The consulting team will lead the engagement, configure and oversee the assessment, facilitate stakeholder workshops, validate material observations, incorporate business context, determine final risk ratings and produce the final assessment report and remediation roadmap.

Reco-generated observations will be treated as candidate findings rather than final conclusions. Material findings will be validated through available configuration evidence, Salesforce-native information, client documentation, stakeholder interviews and Salesforce specialist review where appropriate.

The engagement will provide [Client] with:

- An evidence-based view of its current Salesforce security posture
- Visibility into excessive access, misconfiguration and risky integrations
- Validated and prioritized security findings
- Practical remediation recommendations
- A phased security-improvement roadmap
- An executive-level summary of material risks and required decisions

## 2. Assessment Objectives

The objectives of the engagement are to:

1. Establish the current security posture of the in-scope Salesforce environment.
2. Identify material configuration weaknesses and deviations from agreed security baselines.
3. Evaluate human, privileged, third-party, integration and non-human identities.
4. Identify excessive permissions, inactive access and inappropriate privilege combinations.
5. Review connected applications, OAuth access and SaaS-to-SaaS integrations.
6. Identify sensitive-data exposure and high-risk data-access conditions.
7. Evaluate available logging, monitoring and threat-detection capabilities.
8. Validate and prioritize Reco-generated observations using client context.
9. Develop actionable remediation recommendations.
10. Establish a prioritized roadmap for improving Salesforce security.

## 3. Service Scope

### 3.1 In-scope environments

The final scope will be confirmed during engagement initiation.

| Scope element | Agreed scope |
|---|---|
| Salesforce organizations | [List organizations] |
| Production environments | [List] |
| Sandboxes | [List or excluded] |
| Salesforce products/clouds | [Sales Cloud, Service Cloud, Marketing Cloud, etc.] |
| Identity providers | [List] |
| Connected applications | [List or all visible to Reco] |
| Geographic boundaries | [Specify] |
| Evidence period | [Specify] |
| Regulatory requirements | [Specify] |

### 3.2 Security control domains

The assessment will evaluate Reco-supported controls within the following domains:

- Security governance and administrative ownership
- Authentication and multifactor authentication
- Single sign-on and federation configuration
- Login and session security
- User provisioning and deprovisioning
- Inactive, dormant and orphaned accounts
- Administrative and privileged access
- Profiles, permission sets and permission-set groups
- Roles, sharing rules and data-access models
- Object-, field- and record-level access
- Integration and service accounts
- Connected applications and OAuth permissions
- API access and SaaS-to-SaaS connections
- Third-party and non-human identities
- Sensitive-data access and exports
- Data-sharing and public-exposure conditions
- Security configuration baselines
- Logging, monitoring and anomalous activity
- Installed packages and third-party dependencies
- Agentforce and AI-related access, where applicable

### 3.3 Assessment sizing parameters

Engagement effort, duration and pricing will be based on:

- Number of Salesforce organizations
- Number of production and non-production environments
- Salesforce products and editions
- Number of users and administrators
- Number of service and integration accounts
- Number of privileged-permission assignments
- Number of connected applications and integrations
- Installed managed and unmanaged packages
- Reco and Salesforce licensing
- Amount and retention period of available telemetry
- Number of stakeholder workshops
- Required compliance mappings
- Number and format of required reports
- Required remediation or retesting support

### 3.4 Out-of-scope items

Unless expressly included through written scope or change control, the following are excluded:

- Penetration or exploitation testing
- Source-code review
- Apex, Lightning, Visualforce or Flow security testing
- Detailed business-logic testing
- Salesforce-managed infrastructure
- Testing of Salesforce tenant isolation
- Independent assessment of external applications
- Full security review of third-party packages
- Remediation implementation
- Finding closure or retesting
- Regulatory or compliance certification
- Digital forensics or incident response
- Activities requiring production configuration changes

## 4. Assessment Standards and Methodology

### 4.1 Assessment criteria

The assessment will use an agreed combination of:

- Salesforce Security Health Check
- Salesforce Well-Architected Trust guidance
- Client policies and configuration standards
- Applicable NIST or other agreed frameworks
- Reco-supported Salesforce controls
- Applicable contractual or regulatory requirements

Salesforce Health Check will be treated as one evidence source and not as a complete assessment of the Salesforce environment.

### 4.2 Assessment methods

The engagement will use three complementary assessment methods:

- **Examination:** Review configurations, documentation, logs, reports and Reco-generated evidence.
- **Interview:** Conduct discussions with Salesforce administrators, security, IAM, privacy and application stakeholders.
- **Testing:** Perform authorized, non-destructive validation of selected control behavior and configuration.

Manual review will be targeted and risk-based. It will not constitute an exhaustive review of every Salesforce configuration object unless expressly included.

### 4.3 Role of Reco

Reco will serve as the primary automated assessment platform.

Reco will be used to collect and analyze supported:

- Identities and account status
- Roles, privileges and permissions
- Connected applications
- OAuth permissions and integrations
- SaaS-to-SaaS relationships
- Configuration-posture signals
- Data-access and exposure conditions
- Available activity and behavioral signals
- Configuration drift and policy violations

Exact coverage will depend on:

- Salesforce products and organizations in scope
- Reco connector capabilities
- Approved OAuth or API permissions
- Salesforce and Reco licensing
- Available event and activity telemetry
- Evidence-retention periods
- The agreed observation period

A confirmed Reco control-coverage matrix will be produced during Phase 1.

### 4.4 Findings validation

Reco-generated observations will follow this lifecycle:

1. Observation generated by Reco
2. Evidence reviewed by the consulting team
3. Duplicates and likely false positives removed
4. Configuration or activity condition validated
5. Business context and legitimate use evaluated
6. Compensating controls considered
7. Salesforce specialist review performed where required
8. Final severity assigned
9. Recommendation developed
10. Finding submitted for client factual-accuracy review

Each final finding will include:

- Unique identifier and title
- Affected Salesforce organization or component
- Description of the observed condition
- Supporting evidence
- Security and business impact
- Likelihood and final severity
- Applicable control or requirement
- Recommended remediation
- Suggested implementation priority
- Relevant assumptions or limitations

### 4.5 Risk-rating methodology

Reco’s native rating will be considered an input and will not automatically become the final assessment rating.

The final rating will consider:

- Likelihood of misuse or compromise
- Potential business impact
- Data sensitivity
- Level of privilege
- Number of affected identities or records
- External or internal exposure
- Exploitability
- Existing compensating controls
- Detection and response capability
- Regulatory or contractual consequences

Findings will be classified as:

- Critical
- High
- Moderate
- Low
- Informational

Final risk acceptance remains the responsibility of [Client].

### 4.6 Quality assurance

Quality assurance will include:

- Engagement-lead review
- Evidence traceability for material findings
- Consistent risk-rating calibration
- Salesforce SME review of material platform-specific findings
- Technical peer review of the draft report
- Client factual-accuracy review
- Final editorial and delivery-quality review

**Internal confirmation required:** [Identify Salesforce SME or alternative reviewer before proposal issuance.]

## 5. Delivery Approach

### Phase 1: Initiation, access and assessment planning

Activities:

- Conduct engagement kickoff
- Confirm objectives, scope and success criteria
- Identify client and provider stakeholders
- Confirm Salesforce organizations and products
- Establish governance and communication cadence
- Confirm Reco licensing and connector availability
- Review and approve requested API/OAuth permissions
- Define evidence, retention and data-handling requirements
- Establish escalation procedures
- Collect relevant architecture and security documentation
- Schedule discovery and validation workshops
- Produce the Reco control-coverage matrix

Outputs:

- Assessment plan
- Confirmed scope and sizing
- Responsibility matrix
- Evidence request
- Reco coverage matrix
- Approved access model
- Agreed schedule

**Exit criteria:** Scope, access, responsibilities and assessment activities are authorized.

### Phase 2: Reco assessment, control review and workshops

Activities:

- Connect authorized Salesforce organizations to Reco
- Confirm successful and complete data collection
- Execute applicable Reco posture and policy checks
- Review Salesforce Security Health Check evidence
- Analyze identities and account status
- Review privileged and excessive permissions
- Analyze connected applications and integrations
- Identify risky OAuth permissions and non-human identities
- Review sensitive-data access and export conditions
- Analyze available activity and anomaly signals
- Conduct administrator, security and IAM workshops
- Develop the initial candidate-findings inventory

Outputs:

- Reco assessment results
- Initial evidence inventory
- Candidate-findings register
- Preliminary coverage and limitation statement

**Exit criteria:** Required evidence has been collected and candidate findings are ready for validation.

### Phase 3: Validation, risk analysis and roadmap development

Activities:

- Validate material Reco observations
- Remove duplicate or unsupported observations
- Investigate potential false positives
- Confirm legitimate business requirements
- Evaluate compensating controls
- Obtain Salesforce SME input where required
- Assign final severity ratings
- Perform root-cause analysis
- Develop remediation recommendations
- Sequence recommendations by risk, dependency and effort
- Develop immediate, near-term and strategic actions

Outputs:

- Validated findings register
- Risk-rating rationale
- Draft remediation roadmap
- Updated coverage and limitations statement

**Exit criteria:** Findings have sufficient evidence and quality review for client presentation.

### Phase 4: Reporting and executive readout

Activities:

- Prepare draft technical report
- Conduct client factual-accuracy review
- Resolve comments and disputed findings
- Finalize the remediation roadmap
- Prepare executive presentation
- Conduct executive readout
- Confirm next steps and optional services

Outputs:

- Final technical assessment report
- Final findings register
- Prioritized remediation roadmap
- Executive summary presentation

**Exit criteria:** Final deliverables are submitted and the agreed acceptance process is completed.

## 6. Governance and Responsibilities

### 6.1 Delivery roles

| Role | Responsibility |
|---|---|
| Client executive sponsor | Executive decisions, escalation and risk ownership |
| Client engagement contact | Coordination, scheduling and dependency management |
| Client Salesforce administrator | Access authorization, evidence and configuration context |
| Client security/IAM representatives | Policies, identity context and compensating controls |
| Consulting engagement lead | Overall scope, governance, quality and client communication |
| Consulting assessment team | Evidence review, validation, analysis and reporting |
| Salesforce SME | Platform-specific validation and remediation review |
| Reco support representative | Connector and platform-support activities, as applicable |

### 6.2 Governance cadence

The engagement will use:

- Engagement kickoff
- Weekly status meetings
- Technical validation workshops
- Risks, assumptions, issues and dependencies log
- Decision and action log
- Findings-review meeting
- Executive readout

### 6.3 Change control

Changes affecting scope, schedule, staffing, deliverables or cost will be documented through an agreed change-control process.

The engagement lead will assess the effect of each requested change and provide an updated estimate before additional work begins.

## 7. Access, Data Handling and Security

The following requirements will apply:

- Exact Reco connector permissions will be documented before authorization.
- Access will use least privilege and read-only permissions where supported and verified.
- The client application owner will authorize the Reco connection.
- Client credentials will not be shared directly with consulting personnel.
- No production changes will be made through Reco during the base assessment.
- Automated remediation will remain disabled unless separately authorized.
- Evidence will be encrypted during transfer and storage.
- Evidence access will be limited to authorized engagement personnel.
- Data handling will follow the applicable MSA, DPA and client policies.
- Retention, residency and deletion requirements will be documented.
- Connector access will be revoked or transitioned at engagement closure.
- Suspected active compromise will be escalated through agreed client contacts.

A detailed assessment plan or rules-of-engagement document will be approved before evidence collection begins.

## 8. Service Deliverables

| Deliverable | Description |
|---|---|
| Assessment plan | Scope, objectives, methodology, roles, access and schedule |
| Reco coverage matrix | Supported checks, evidence sources, environments and limitations |
| Evidence and control matrix | Controls reviewed, evidence status and assessment result |
| Validated findings register | Evidence, impact, severity, recommendations and disposition |
| Technical assessment report | Scope, methodology, findings, limitations and recommendations |
| Remediation roadmap | Prioritized actions, sequencing, dependencies and indicative effort |
| Executive presentation | Material risks, business implications and recommended decisions |

Reco-native exports or dashboard snapshots will be included where supported by the client’s Reco licensing and export capabilities.

### 8.1 Acceptance criteria

A deliverable will be ready for acceptance when it:

- Covers the agreed scope
- Clearly identifies coverage limitations
- Provides supporting evidence for material findings
- Includes final severity rationale
- Provides actionable recommendations
- Completes the agreed quality reviews
- Incorporates the agreed client review cycle

The client will provide consolidated feedback within [X] business days. The proposal includes [one/two] consolidated revision cycles.

## 9. Schedule and Milestones

The final schedule will be confirmed following scope validation and assessment sizing.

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

Any delay in access, evidence or stakeholder availability may require adjustment through change control.

## 10. Client Responsibilities and Dependencies

[Client] will:

- Identify all in-scope Salesforce organizations and products.
- Confirm Salesforce and Reco licensing.
- Authorize required connector permissions.
- Provide appropriate administrators and application owners.
- Provide requested architecture, integration and policy documentation.
- Explain legitimate access requirements and compensating controls.
- Participate in workshops and findings validation.
- Provide applicable risk criteria and regulatory requirements.
- Review draft deliverables within agreed timeframes.
- Inform the assessment team of material configuration changes.
- Retain ownership of remediation and risk-acceptance decisions.

## 11. Optional Services

The following may be provided under separate pricing or change control:

- Remediation-planning workshops
- Salesforce configuration remediation
- Permission and access redesign
- Retesting and closure validation
- Reco monitoring configuration and tuning
- Continuous posture monitoring
- Quarterly security reviews
- Custom-code security review
- Penetration testing
- Salesforce administrator security training
- Incident-response readiness exercises

## 12. Fees and Commercial Terms

**Commercial model:** [Fixed fee/Time and materials]  
**Professional-services fee:** [$Amount]  
**Optional-service fee:** [$Amount or separate estimate]  
**Payment schedule:** [Specify]  
**Expenses:** [Specify]  
**Taxes:** [Specify]  
**Proposal validity:** [Date]  

Pricing assumes the scope and sizing parameters documented in this proposal. Material changes will be handled through change control.

## 13. Assumptions

This proposal assumes that:

- The client has the necessary Reco subscription and Salesforce connector.
- Reco supports the agreed Salesforce products and organizations.
- Required Salesforce and Reco licenses are active.
- Requested permissions are approved on schedule.
- Client-supplied information is accurate and complete.
- Required stakeholders are available.
- Relevant event and configuration data remain available.
- No material configuration changes occur without notification.
- The assessment is performed remotely unless otherwise agreed.
- The client provides one consolidated set of comments for each review cycle.
- A Salesforce SME is available for material finding validation.

## 14. Exclusions and Assessment Limitations

The assessment represents a point-in-time evaluation based on the systems, configuration, permissions, telemetry and evidence available during the engagement.

Reco coverage is limited to supported Salesforce products, objects, identities, integrations, configuration signals, activity data, connector permissions, licensing and observation periods.

Automated tools and evidence sampling may not identify every vulnerability, control weakness, unauthorized activity or compromise. Reco-generated observations do not automatically constitute final findings.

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

## 15. Authorization and Acceptance

By accepting this proposal, [Client] authorizes:

- The agreed Salesforce organizations to be connected to Reco
- The documented non-destructive assessment activities
- Collection and analysis of approved evidence
- Participation of named client personnel
- Delivery under the applicable MSA, DPA and statement of work

### Client authorization

**Name:** __________________________  
**Title:** __________________________  
**Signature:** ______________________  
**Date:** ___________________________  

### Consulting-firm authorization

**Name:** __________________________  
**Title:** __________________________  
**Signature:** ______________________  
**Date:** ___________________________  

## Appendices

- Appendix A: Reco Salesforce Control-Coverage Matrix
- Appendix B: Assessment Sizing Questionnaire
- Appendix C: Risk-Rating Methodology
- Appendix D: Sample Finding Format
- Appendix E: Responsibility Matrix
- Appendix F: Detailed Deliverable Outlines

Before issuing this proposal, confirm three items internally: the Salesforce SME, exact Reco connector/control coverage, and whether remediation or continuous monitoring is included in the commercial model.
