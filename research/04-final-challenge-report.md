# Final Challenge Report — Vacancy Truth Layer

**Challenge:** IRYS Challenge 01 — Prove the Value  
**Author:** Badal Kumar Sahu  
**Date:** 31 December 2026  
**Research domain:** Recruitment Technology  
**Project status:** Research completed; product validation pending

---

## 1. Project Overview

This project investigates a potential reliability problem in the online recruitment ecosystem: job advertisements can remain publicly visible after the underlying employer requisition has been paused, filled, or cancelled.

The investigation introduces the working concept of **Vacancy State Drift** and explores a proposed solution called the **Vacancy Truth Layer**.

The research follows three stages:

1. Problem discovery and evidence review.
2. Market gap and product validation.
3. AI research workflow evaluation.

The objective was to move from an observed recruitment problem to a focused, testable product opportunity.

## 2. The Core Problem

Recruitment information passes through multiple systems, including:

- Applicant Tracking Systems.
- Employer career websites.
- Job boards.
- Recruitment aggregators.
- Search engine indexes.

Updates to an employer's vacancy status may not appear consistently across every destination.

This can create uncertainty for job seekers and additional monitoring work for employers.

### Working definition

Vacancy State Drift occurs when a publicly accessible job listing continues to communicate an application opportunity while the best available employer-origin evidence indicates a different status, or the status cannot be confirmed recently enough.

An outdated listing does not automatically prove intentional deception.

## 3. Research Findings

### Finding 1 — Vacancy freshness is a distributed systems problem

Recruitment publishing involves multiple systems and update processes. An authoritative status change does not guarantee that every downstream listing is corrected immediately.

### Finding 2 — Existing evidence must be interpreted carefully

Academic estimates, job-seeker surveys, platform documentation, and official labour statistics measure different things.

They cannot be combined into a single global ghost-job prevalence figure.

### Finding 3 — Employer-authorized evidence offers a stronger starting point

An employer's authorized ATS records can provide a more useful reference for reconciliation than relying exclusively on public-page signals.

### Finding 4 — The employer-facing opportunity is more practical to validate first

An employer-facing synchronization monitor has a clearer initial buyer and a more measurable operational outcome than a broad public vacancy trust score.

### Finding 5 — Commercial demand remains unproven

Customer interviews, paid pilots, and real-world accuracy testing are still required.

## 4. Proposed Product: Vacancy Truth Layer

The proposed product is an employer-authorized vacancy monitoring and reconciliation service.

Its intended workflow:

1. Connect to an authorized vacancy source.
2. Identify selected public recruitment listings.
3. Compare available vacancy information.
4. Detect potential status inconsistencies.
5. Preserve source evidence and timestamps.
6. Notify the employer for review.
7. Track correction outcomes.

The product should communicate evidence and uncertainty rather than make unsupported claims about employer intent.

**Current implementation status:** Research concept only. No operational product or integrations are claimed.

## 5. Target Market and Business Model

### Initial target customers

Mid-market and enterprise employers with substantial recruitment activity across multiple publishing destinations.

Potential buyers:

- Recruitment Operations Leaders.
- Talent Acquisition Operations Teams.
- Recruitment Technology Leaders.

### Commercial hypothesis

Potential revenue models include:

- Subscription-based vacancy monitoring.
- Enterprise plans based on monitored requisitions and destinations.
- Integration and API services.
- Additional reporting and analytics.

Pricing and willingness to pay have not been validated.

## 6. Recommended Validation Plan

The next step is a four-week employer-authorized pilot.

### Proposed pilot

- Interview 12–15 recruitment operations leaders.
- Recruit 3–5 participating employers.
- Monitor approximately 100–200 authorized requisitions.
- Compare ATS records, employer career pages, and selected destinations.
- Record mismatch evidence and correction outcomes.

### Proposed success metrics

| Metric | Proposed target |
|---|---|
| Paying pilot customers | At least 3 |
| Alert precision | At least 95% on an adequately reviewed evaluation set |
| Correction time or manual effort | At least 30% improvement in median measurement |

These are proposed decision gates, not achieved results or industry benchmarks.

## 7. AI Tools Used

| Tool | Role |
|---|---|
| IRYS | Primary research workspace and investigation organization |
| ChatGPT | Research critique, synthesis, product strategy review, and editorial feedback |
| Human verification | Source interpretation, evidence judgment, and final decisions |

The workflow used complementary AI assistance.

No controlled benchmark was conducted to establish that one tool was superior to another.

## 8. What Worked

- Breaking the research into three distinct investigations.
- Separating evidence from assumptions.
- Reviewing existing products and substitutes.
- Using independent critique to identify weaknesses.
- Narrowing the initial product recommendation.
- Defining measurable validation criteria.
- Documenting unresolved questions instead of presenting assumptions as facts.

## 9. What Remains Unverified

The research has not established:

- Global prevalence of vacancy state drift.
- Actual synchronization delays across recruitment platforms.
- Employer willingness to pay.
- Operational detection accuracy.
- Measurable cost savings.
- Reliable access to every recruitment destination.
- Commercial viability at scale.

These questions require real-world validation.

## 10. Final Recommendation

**Proceed with a narrow employer-facing validation pilot.**

Do not launch a broad candidate-facing trust score or independent verification API until the employer-authorized approach demonstrates reliable data access, acceptable precision, customer urgency, and willingness to pay.

The strongest product hypothesis is:

**Employer-authorized, cross-channel vacancy reconciliation with transparent evidence and measurable correction latency.**

## 11. Final Conclusion

The opportunity is not to label every outdated job advertisement as fake.

It is to help employers establish, communicate, and maintain more reliable vacancy-status information across the recruitment ecosystem.

AI helped accelerate the investigation, but evidence verification, product judgment, and customer validation remain essential.

**Vacancy Truth Layer — Evidence before assumptions. Verification before trust.**

---

**Research completion:** Three investigations documented.  
**Product validation:** Pending.  
**Next milestone:** Employer interviews and an authorized pilot.
