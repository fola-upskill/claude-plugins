Thanks for walking me through the Azure WAF configuration again today.

The Application Gateway WAF remains enabled and in Prevention mode. The managed rules we reviewed are enabled and still use the Log action, with exceptions for bad bots and selected social media bots classified as good bots. For rules set to Log, matches are recorded without blocking the request.

Since our first session, the team has added exclusions for expected Relativity application behavior. This is a common tuning step. The next validation pass should confirm the scope of each exclusion, retest the affected workflows, and confirm which managed rules should enforce in production.

We also discussed Azure Front Door Premium as a future option. If a shared global WAF baseline becomes a requirement, Front Door could apply common controls at the edge, with application-specific policies and exclusions managed at each Application Gateway. As requested, here are the Microsoft references for that design:
- Azure Front Door WAF policy settings and scope
- Using Azure Front Door and Application Gateway together
- Application Gateway WAF policy associations
