# Vacancy Truth Layer
### Investigating Vacancy State Drift in the Online Recruitment Ecosystem

**IRYS Challenge 01 â€” Prove the Value**  
**Research date:** 31 December 2026  
**Author:** Badal Kumar Sahu  
**Project status:** Local Streamlit prototype. Uses demonstration data and manual status updates; live ATS and job-board integrations are not implemented.

---

## 1. Overview

Job advertisements can remain publicly visible even after an employer has paused, filled, or cancelled the underlying position.

This creates a gap between the vacancy's actual status and the status communicated across recruitment channels.

This research investigates that problem, defines it as **Vacancy State Drift**, evaluates the market opportunity, and proposes a potential solution: the **Vacancy Truth Layer**.

The objective is not to claim that every outdated job advertisement is a ghost job. Instead, it is to explore how employers could improve vacancy-status consistency through transparent, evidence-based monitoring.

## 2. The Problem: Vacancy State Drift

Recruitment information can pass through multiple systems:

- Applicant Tracking Systems (ATS)
- Employer career websites
- Job boards
- Recruitment aggregators
- Search engine indexes
- Third-party recruitment platforms

When a requisition changes status, updates may not propagate consistently across every destination.

As a result, job seekers may encounter advertisements that no longer accurately represent the employer's current hiring status.

**Working definition:** Vacancy State Drift occurs when a publicly accessible job listing continues to communicate an application opportunity while the best available employer-origin evidence indicates a different status, or the status cannot be confirmed recently enough.

## 3. Research Investigations

This project contains three connected investigations.

### Investigation 001 â€” Vacancy State Drift

Examines the underlying problem, recruitment publishing workflows, available evidence, and the distinction between outdated listings and intentional ghost jobs.

**Key outcome:** Defined a vacancy-status taxonomy and identified an opportunity for evidence-based status verification.

### Investigation 002 â€” Market Gap and Product Validation

Examines existing products, substitutes, potential customers, technical feasibility, commercial assumptions, and possible go-to-market strategies.

**Key outcome:** Recommends starting with an employer-facing vacancy synchronization monitoring service rather than a broad candidate-facing trust score.

### Investigation 003 â€” AI Research Tool Evaluation

Documents how AI-assisted research supported problem discovery, market analysis, critique, and synthesis.

**Key outcome:** Establishes a research workflow that combines AI assistance with human judgment and source verification.

## 4. Proposed Solution: Vacancy Truth Layer

The Vacancy Truth Layer is a proposed employer-authorized monitoring and reconciliation system.

Its intended purpose is to help employers identify inconsistencies between their recruitment source systems and selected public job destinations.

### Proposed capabilities

- Monitor authorized vacancy-status information.
- Compare ATS records with employer career pages and selected job destinations.
- Identify potential status mismatches.
- Record evidence provenance and last-checked timestamps.
- Communicate uncertainty rather than making unsupported accusations.
- Support employer review and correction workflows.
- Measure the time required to identify and correct inconsistencies.

**Important:** These are proposed capabilities, not claims about an already-built or operational product.

## 5. Market Opportunity

The research identified a potential initial customer segment:

**Mid-market and enterprise employers** managing large numbers of active vacancies across multiple recruitment channels.

Potential stakeholders include:

- Recruitment Operations Leaders
- Talent Acquisition Operations Teams
- Recruitment Technology Teams
- Employer Career Platform Operators

The initial commercial hypothesis is a B2B service that helps employers monitor vacancy consistency and reduce manual correction work.

The research does not yet establish willingness to pay or prove a commercially viable market.

## 6. Recommended Validation Pilot

The recommended next step is a small, employer-authorized pilot.

**Proposed pilot design:**

- Recruit 3â€“5 participating employers.
- Monitor approximately 100â€“200 requisitions.
- Compare authorized ATS records with employer career pages and selected destinations.
- Record status mismatches and supporting evidence.
- Measure detection latency and correction time.
- Evaluate precision using independently reviewed cases.

Proposed decision gates include:

- At least 3 paying pilot customers.
- At least 95% precision on an adequately reviewed evaluation set.
- At least 30% improvement in median correction time or manual effort.

These are proposed validation targets, not achieved results or established industry benchmarks.

## 7. Research Limitations

This work is an exploratory desk-research project.

The following remain unverified:

- Global prevalence of vacancy state drift.
- Actual propagation delays across recruitment platforms.
- Willingness to pay for the proposed solution.
- Real-world detection accuracy.
- Availability of reliable employer-authorized integrations.
- Commercial feasibility at scale.

Survey-based suspicion, model-based estimates, and verified employer vacancy status are different forms of evidence and should not be treated as interchangeable.

## 8. AI Tools and Research Workflow

### IRYS

Used as the primary research workspace for organizing investigations, developing research questions, and synthesizing findings.

### ChatGPT

Used for independent critique, product strategy review, research synthesis, and editorial feedback.

### Human verification

Source interpretation, evidence classification, product decisions, and final conclusions require human judgment.

This project does not claim that one AI tool outperformed another in a controlled benchmark.

## 9. Research Principles

The project follows these principles:

1. Distinguish verified facts from assumptions.
2. Preserve the source and provenance of evidence.
3. Avoid unsupported claims about employer intent.
4. Treat uncertain vacancy status as uncertain.
5. Separate market signals from proven customer demand.
6. Validate product claims through authorized real-world testing.
7. Clearly distinguish proposed features from implemented capabilities.

## 10. Project Roadmap

| Stage | Objective | Status |
|---|---|---|
| Investigation 001 | Define the problem | Completed |
| Investigation 002 | Evaluate market opportunity | Completed |
| Investigation 003 | Document AI research workflow | Completed |
| Employer interviews | Validate customer pain | Planned |
| Authorized pilot | Test vacancy reconciliation | Planned |
| Product prototype | Implement validated workflows | Planned |

## 11. References and Further Reading

The research draws on publicly available material, including:

- [Google JobPosting Structured Data](https://developers.google.com/search/docs/appearance/structured-data/job-posting)
- [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/using-api)
- [Greenhouse Job Board API](https://developers.greenhouse.io/job-board.html)
- [Indeed Job Sync API](https://docs.indeed.com/job-sync-api)
- [U.S. Bureau of Labor Statistics â€” JOLTS](https://www.bls.gov/jlt/)
- [Schema.org â€” JobPosting](https://schema.org/JobPosting)
- [arXiv Research](https://arxiv.org/)

Additional source details and research-specific references will be maintained in the `evidence/` directory.

## 12. Challenge Context

**Challenge:** IRYS Challenge 01 â€” Prove the Value  
**Theme:** AI-assisted research and product opportunity discovery  
**Research focus:** Recruitment technology and vacancy-status reliability  
**Author:** Badal Kumar Sahu

The project explores how AI-assisted research can identify an operational problem, evaluate a market opportunity, and develop a testable product hypothesis.

---

## Final Takeaway

The opportunity is not to label every outdated job advertisement as fake.

It is to help employers establish, communicate, and maintain more reliable vacancy-status information across the recruitment ecosystem.

**Vacancy Truth Layer â€” Evidence before assumptions. Verification before trust.**

