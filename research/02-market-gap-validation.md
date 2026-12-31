# Investigation 002 - Market Gap and Product Validation

**Project:** Vacancy Truth Layer  
**Challenge:** IRYS Challenge 01 — Prove the Value  
**Author:** Badal Kumar Sahu  
**Date:** 31 December 2026  
**Investigation type:** Market research and product validation

---

## 1. Executive Summary

Investigation 001 identified Vacancy State Drift as a potential operational problem in online recruitment.

This investigation evaluates whether the problem represents a meaningful product opportunity, who might pay for a solution, what alternatives already exist, and which approach should be tested first.

Three potential product directions were considered:

- A candidate-facing vacancy trust indicator.
- An employer-facing vacancy synchronization monitor.
- An independent vacancy verification API.

**Recommendation: Proceed with a narrow employer-facing validation pilot.**

The strongest initial opportunity is an employer-authorized service that compares vacancy information across an employer's ATS, career website, and selected recruitment destinations.

This is a product hypothesis, not proof of market demand or commercial viability.

## 2. Market Problem

Employers may distribute vacancy information through several channels.

When the authoritative requisition changes status, downstream listings may not reflect the change consistently.

This creates two potential problems:

### For job seekers

- Uncertainty about whether a position is still accepting applications.
- Difficulty distinguishing active vacancies from paused or closed positions.
- Repeated exposure to outdated or duplicated advertisements.
- Limited access to recent employer-confirmed status information.

### For employers

- Limited visibility into downstream listing consistency.
- Manual work identifying and correcting outdated advertisements.
- Potential candidate frustration.
- Difficulty measuring how quickly status changes propagate across recruitment channels.

The employer-side problem is the more practical initial product entry point because employers can authorize access to their own vacancy records.

## 3. Existing Products and Substitutes

The research identified several adjacent products and platform capabilities.

| Product or platform | Relevant capability | Remaining question |
|---|---|---|
| LinkUp | Job-market data sourced from employer career websites | Does not establish authenticated current requisition status for every listing. |
| HiringCafe | Candidate-facing job discovery and freshness-oriented presentation | Does not establish comprehensive employer-authorized cross-channel reconciliation. |
| Offboard | Ghost-job checking and risk-oriented results | Independent accuracy and false-positive benchmarks were not established. |
| VeritaHire | Job-feed and freshness-related data offering | Product claims and coverage require independent verification. |
| ATS platforms | Authoritative recruitment records and publishing workflows | Correct source updates do not necessarily prove every downstream copy has been corrected. |
| Job boards | Posting updates, closure and expiration controls | Their effectiveness depends on available integrations and correct source actions. |

These are adjacent products and substitutes, not necessarily direct competitors with identical functionality.

The research does not establish that the proposed concept is the first of its kind.

## 4. Three Product Approaches

### Approach A — Candidate-Facing Vacancy Trust Indicator

A service that presents evidence about the freshness and status of job advertisements.

Potential benefits:

- Helps candidates interpret listing freshness.
- Makes uncertainty more visible.
- Could improve confidence in job discovery.

Challenges:

- Reliable employer ground truth is difficult to obtain.
- Incorrect warnings could damage employer reputations.
- Candidate willingness to pay is uncertain.
- Cross-platform data access may be restricted.

### Approach B — Employer-Facing Vacancy Synchronization Monitor

A service that compares authorized employer vacancy records with selected public recruitment destinations.

Potential benefits:

- Uses employer-authorized source data.
- Provides actionable mismatch evidence.
- Offers measurable operational outcomes.
- Has a clearer potential business buyer.

Challenges:

- Requires reliable integrations or authorized data access.
- Different platforms may expose different status information.
- Employer workflows and correction processes vary.

### Approach C — Independent Vacancy Verification API

An API that provides vacancy-status evidence to job boards, recruitment platforms, or other services.

Potential benefits:

- Potential integration into multiple products.
- Recurring B2B revenue opportunity.
- Potentially scalable data infrastructure.

Challenges:

- Requires broad data coverage.
- Reliable status verification is difficult.
- Integration and partnership cycles may be long.
- Data quality must be established before customers can rely on it.

## 5. Strategic Evaluation

The following scores are qualitative strategic judgments, not measured market statistics.

Scale: 1 = lower, 5 = higher.

| Evaluation factor | A: Candidate trust | B: Employer monitor | C: Verification API |
|---|---:|---:|---:|
| Potential customer value | 4 | 4 | 4 |
| Differentiation opportunity | 2 | 3 | 2 |
| Initial technical feasibility | 3 | 4 | 2 |
| Revenue potential | 2 | 4 | 5 |
| Go-to-market difficulty | 5 | 3 | 5 |
| False-positive risk | 5 | 3 | 4 |

For go-to-market difficulty and false-positive risk, higher scores indicate greater difficulty or risk.

### Selected direction: Approach B

An employer-facing monitoring service offers the most practical starting point.

The key differentiator to test is:

**Employer-authorized, cross-channel vacancy reconciliation with transparent evidence and measurable correction latency.**

The concept should focus on helping employers identify and correct inconsistencies, rather than publicly accusing employers of advertising fake jobs.

## 6. Initial Customer Profile

The proposed initial customer segment is mid-market and enterprise employers with:

- Approximately 100 or more active requisitions.
- Three or more recruitment publishing destinations.
- An accessible ATS or authoritative vacancy source.
- An employer-owned career website.
- A recruitment operations team responsible for publishing consistency.

Potential decision-makers:

- Head of Talent Acquisition Operations.
- Recruitment Operations Manager.
- Director of Talent Acquisition.
- Recruitment Technology Leader.

This is a proposed ideal customer profile that requires validation through interviews.

## 7. Technical Feasibility

| Data source | Initial feasibility | Main consideration |
|---|---|---|
| Authorized ATS data | High | Depends on permissions and available status fields. |
| Employer career website | Medium–High | Structured data and page changes may be observable. |
| Selected job boards | Medium | Access may require partnerships or approved integrations. |
| Application URL checks | Limited | A functioning application link does not prove genuine hiring intent. |
| Public web monitoring | Medium | Useful for change detection but not authoritative proof of status. |

A responsible first version should prioritize authorized sources and avoid treating weak signals as definitive vacancy status.

## 8. False-Positive Safeguards

The system must account for situations that can resemble vacancy drift:

- Evergreen recruitment.
- Long hiring cycles.
- Paused and reopened positions.
- Reposted advertisements.
- Duplicate listings.
- Multi-hire requisitions.
- Different job identifiers across platforms.

Recommended safeguards:

1. Preserve the original evidence source.
2. Record when each source was checked.
3. Distinguish confirmed status from inferred status.
4. Use an explicit unverified state.
5. Allow employers to review and correct findings.
6. Avoid describing an unverified listing as fake or fraudulent.

## 9. Commercial Hypothesis

The primary commercial hypothesis is a B2B SaaS service priced according to active requisitions, monitored destinations, or organizational usage.

Potential revenue models:

- Subscription for vacancy monitoring.
- Enterprise monitoring plans.
- Integration and API services.
- Additional reporting and analytics.

There is not yet sufficient direct evidence to establish willingness to pay for this specific product.

Existing paid recruitment data products and recruitment technology spending are adjacent market signals, not proof of demand for Vacancy Truth Layer.

A proposed $500 four-week pilot price is a pricing experiment, not an established market benchmark.

## 10. Four-Week Validation Pilot

### Proposed design

- Interview 12–15 recruitment operations leaders.
- Recruit 3–5 employers for a pilot.
- Monitor approximately 100–200 authorized requisitions.
- Compare ATS records, employer career pages, and two selected destinations.
- Record timestamped evidence of potential mismatches.
- Ask participating employers to independently adjudicate findings.

### Proposed measurements

| Metric | Purpose |
|---|---|
| Alert precision | Determine how many reviewed alerts represent genuine mismatches. |
| Detection latency | Measure time between a source change and its detection. |
| Correction time | Measure how quickly identified mismatches are corrected. |
| Manual effort | Estimate staff time required before and during monitoring. |
| Alert action rate | Understand whether employers act on the findings. |
| Renewal intent | Test whether the service provides sufficient ongoing value. |

### Proposed decision gates

- At least three paying pilot employers.
- At least 95% precision on an adequately sized, independently reviewed evaluation set.
- At least 30% improvement in median correction time or manual effort.

These are proposed targets, not achieved outcomes.

If few natural status changes occur during the pilot, clearly labelled historical or test cases may supplement evaluation. The absence of an observed mismatch does not prove that vacancy drift does not occur.

## 11. Go-to-Market Strategy

Start with a narrow customer segment rather than launching a broad candidate-facing platform.

Recommended sequence:

1. Interview recruitment operations leaders.
2. Identify their current vacancy publishing workflow.
3. Obtain authorization for a small data sample.
4. Run a concierge monitoring pilot.
5. Measure mismatch precision and correction effort.
6. Test willingness to pay.
7. Develop integrations only after the workflow is validated.

A small number of authorized customers would provide more useful evidence than a broad public launch based on unverified vacancy labels.

## 12. Key Risks and Limitations

This investigation is based on public-source research and strategic analysis.

It is not a completed customer discovery study, technical benchmark, or commercial pilot.

Unresolved questions include:

- How frequently do employers experience the problem?
- Which recruitment channels create the most operational difficulty?
- Can authorized source data be accessed reliably?
- Will employers pay for monitoring and reconciliation?
- Can the service maintain acceptable precision?
- How much time or money can it save?
- Can the model work across different ATS and job-board ecosystems?

Competitor capabilities, pricing, and geographic coverage may also vary by plan, contract, and market.

## 13. Final Recommendation

**GO:** Validate Approach B through a narrow, employer-authorized pilot.

**NO-GO for now:** Launching a broad candidate-facing trust score or an independent cross-platform verification API before proving data accuracy, access, customer urgency, and willingness to pay.

The initial product should help employers
