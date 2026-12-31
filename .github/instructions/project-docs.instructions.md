---
applyTo: "**"
---
# Project documentation

For each new project, Compass includes the executive summary, architecture and design, task map, feature map and roadmap in the first plan and tracks them through handoffs. In the Crewcendo checkout run `python3 -IB templates/project-docs/documents.py init /absolute/project/folder` for a project within scope. This creates only missing drafts. When operating without write access, return the proposed content to the authorized integrator.

- Scribe owns docs/executive-summary.html. Explain purpose, audience, problem, goals, observable outcomes and the current limits. Keep it project-wide.
- Atlas owns docs/architecture-and-design.html. Explain components, interfaces, data movement, trust boundaries, failure recovery, tradeoffs and actual design patterns with source references. Distinguish proposals from implemented behavior.
- Use plain language, labelled diagrams with a reading order and a text explanation. Each HTML file must work alone offline. No remote fonts, scripts or linked assets. Do not include private evidence or secrets.
- Refresh the affected document when scope, audience, architecture or behavior changes. Preserve the standard section IDs. Run the same command with check instead of init before review. Follow completion.instructions.md for the mandatory feature gate. Probe checks all files offline at desktop and phone widths. Sentinel compares claims with evidence. Report gaps in the handoff. Structural checks cannot establish accuracy or imply acceptance.
