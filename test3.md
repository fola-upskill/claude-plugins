4. Assessment Standard and Methodology
The assessment uses named standards, NIST assessment methods and consultant validation. Reco collects evidence; [Firm] is accountable for every finding, rating and conclusion.
4.1 Standards and Frameworks
Reference
How it is used
NIST SP 800-115: Technical Guide to Information Security Testing and Assessment
Assessment lifecycle (planning, execution, post-execution) and rules of engagement template
NIST SP 800-53A Rev. 5: Assessing Security and Privacy Controls
Assessment methods: examine, interview and test
Salesforce Security Health Check (Salesforce Baseline Standard)
Baseline score for org security settings; custom baseline where [Client] policy is stricter
Salesforce Well-Architected: Secure
Design-level checks for organizational, session and data security
Salesforce guidance on social engineering
Connected app access, login IP ranges, MFA and monitoring controls
CSA SaaS Security Capability Framework (SSCF) v1.0
Vendor-neutral control mapping for customer-facing SaaS controls
[Client policy and regulatory obligations]
Findings mapped to [SOC 2 / ISO 27001 / HIPAA / PCI DSS] controls for information
The Security Health Check is one evidence source, not a complete assessment. Where standards conflict, [Client] requirements and risk tolerance decide the criteria. [Firm] will not claim assessment against a named benchmark unless its title, version and applicability are confirmed.
4.2 Assessment Methods and Evidence
[Firm] uses the three assessment methods defined in NIST SP 800-53A:
• Examine: review configuration, reports, logs, documents and system-generated evidence.
• Interview: hold discussions with administrators and the security, identity, privacy and application owners.
• Test: perform authorized, non-destructive validation of selected control behavior, within the read-only access in Section 9.
Evidence comes from Reco, the Security Health Check, Salesforce configuration and permission data, connected app data, login and audit logs, [Client] policies and architecture documents, and stakeholder interviews. The Phase 1 assessment plan sets the methods, depth and evidence required for each control domain.
A finding is reported only when its evidence is relevant, from the in-scope org, current, and complete enough to support the conclusion. Each finding records its evidence source, collection date, org, control, reviewer and validation status. Where evidence is insufficient, the item is reported as an unverified observation or a coverage limitation, not as a finding.
4.3 Role and Coverage of Reco
Reco is the primary automated evidence-collection platform. It covers supported identities, permissions, connected apps, OAuth grants, SaaS-to-SaaS integrations, configuration posture and available activity signals.
Coverage depends on the Salesforce products in scope, Reco's connector capabilities, approved OAuth scopes, licensing and available log retention. In Phase 1, [Firm] produces a Reco control-coverage matrix that shows which controls Reco covers, which need manual validation and where gaps remain.
Reco observations are inputs, not findings. [Firm] remains accountable for validation, risk rating, prioritization and conclusions.
4.4 Risk Rating
Each finding is rated on likelihood and impact, following NIST SP 800-30 Rev. 1 risk assessment guidance. Reco's native severity is an input only. The final rating also weighs data sensitivity, privilege level, internal or external exposure, the number of identities or records affected, compensating controls and regulatory consequences.
Rating
Definition
Critical
Exploitable now or highly probable; exposes regulated or bulk data, or gives admin-level control
High
Credible exposure with material business or security impact
Medium
Meaningful weakness with limited likelihood, impact or exposure
Low
Hardening or hygiene gap with minor risk
Informational
Observation or improvement with no current exposure
Remediation timelines are set by [Client] under its internal vulnerability management and risk policies. [Firm] assigns the rating; [Client] assigns the fix window and owns risk acceptance. The detailed rating model is included in the Phase 1 assessment plan.
4.5 Quality Assurance
• Every reported finding is traceable to its evidence.
• Ratings follow the criteria in Section 4.4.
• A Salesforce specialist reviews platform-specific interpretations.
• The engagement lead reviews every critical and high finding.
• A second consultant peer reviews the draft report.
• [Client] can correct factual errors before the final report is issued.
• Coverage limitations are disclosed in the final report.
The control domains assessed are listed in Appendix A.
5. Service Delivery
