# Investigation 001 — Vacancy State Drift

**Project:** Vacancy Truth Layer  
**Challenge:** IRYS Challenge 01 — Prove the Value  
**Author:** Badal Kumar Sahu  
**Date:** 31 December 2026  
**Investigation type:** Problem discovery and evidence review

---

## 1. Executive Summary

Online job advertisements do not always reflect the current status of the underlying employer requisition.

A position may be paused, filled, or cancelled while its advertisement remains visible on career websites, job boards, aggregators, or search engine results.

This investigation examines that operational problem and defines it as **Vacancy State Drift**.

The central finding is that vacancy information can become inconsistent across recruitment publishing systems. However, the available public evidence does not establish a reliable global prevalence rate.

The investigation proposes an evidence-based monitoring opportunity called the **Vacancy Truth Layer**.

## 2. Problem Definition

Recruitment information is distributed through multiple systems:

- Applicant Tracking Systems (ATS)
- Employer career websites
- Job boards
- Recruitment aggregators
- Search engine indexes
- Third-party recruitment platforms

These systems may update independently. A change in the employer's source system does not necessarily mean every downstream listing is corrected immediately.

This can create a gap between the actual requisition status and the publicly visible advertisement.

### Working definition

Vacancy State Drift occurs when a publicly accessible job listing continues to communicate an application opportunity while the best available employer-origin evidence indicates a different status, or the status cannot be confirmed recently enough.

This definition does not assume that every outdated advertisement is intentionally misleading.

## 3. Evidence Review

The research reviewed several types of evidence.

### 3.1 Academic research

A 2024 arXiv preprint by Hunter Ng examined potential ghost-job advertisements using an LLM-BERT-based approach.

The paper reported an estimate of up to 21% within its examined Glassdoor dataset.

This is a model-based estimate, not direct verification of employer intent or a global vacancy prevalence figure.

Source: https://arxiv.org/

### 3.2 Job-seeker survey

A 2026 ResumeBuilder survey of 1,011 recent U.S. job seekers reported that 86% had encountered postings they suspected were ghost jobs.

This measures respondent suspicion, not independently verified employer vacancy status.

Source: https://www.resumebuilder.com/

### 3.3 Google JobPosting guidance

Google's JobPosting documentation describes how publishers should handle expired or filled job advertisements, including removal or expiration information.

Google also documents the use of its Indexing API for supported job-posting updates.

This demonstrates that freshness and removal are recognized publishing concerns. It does not independently verify whether an employer genuinely intends to hire.

Sources:

- https://developers.google.com/search/docs/appearance/structured-data/job-posting
- https://developers.google.com/search/apis/indexing-api/v3/using-api

### 3.4 Recruitment platform documentation

Greenhouse provides a Job Board API that exposes published job information and fields such as `updated_at`.

Indeed also documents job synchronization workflows.

These demonstrate that recruitment data can be programmatically accessed through supported interfaces. They do not establish that every external copy is synchronized correctly.

Sources:

- https://developers.greenhouse.io/job-board.html
- https://docs.indeed.com/job-sync-api

### 3.5 Official labour statistics

The U.S. Bureau of Labor Statistics publishes Job Openings and Labor Turnover Survey (JOLTS) data.

Its definition of a job opening is a labour-market statistical measure. It should not be treated as equivalent to the number of publicly visible online job advertisements.

Source: https://www.bls.gov/jlt/

## 4. Vacancy Status Taxonomy

The investigation proposes the following classification:

| Status | Meaning |
|---|---|
| Verified active | Recent employer-origin evidence supports an active vacancy. |
| Active but stale content | The vacancy appears active, but some listing information may be outdated. |
| Paused or uncertain | Evidence indicates a pause or does not establish the current status. |
| Employer-confirmed filled | The employer confirms the position has been filled. |
| Employer-confirmed cancelled | The employer confirms the requisition has been cancelled. |
| Stale downstream copy | The source indicates closure, but a downstream listing remains visible. |
| Unverifiable | Available evidence is insufficient to establish the current status. |

The term **ghost job** should be reserved for cases where there is evidence of intentional advertising without genuine current hiring intent.

An outdated listing alone is not sufficient proof.

## 5. Proposed Product Opportunity

### Vacancy Truth Layer

The proposed Vacancy Truth Layer would help employers monitor consistency between their authoritative vacancy records and selected public recruitment channels.

Potential capabilities include:

- Employer-authorized status monitoring.
- Cross-channel listing comparison.
- Timestamped evidence and source provenance.
- Potential mismatch alerts.
- Employer review and correction workflows.
- Transparent uncertainty and confidence communication.

These are proposed capabilities, not implemented product features.

## 6. Potential Customers

The initial target segment could include employers that manage substantial recruitment activity across multiple channels.

Potential buyers:

- Recruitment Operations Leaders
- Talent Acquisition Operations Teams
- Recruitment Technology Teams
- Employer Career Platform Operators

The proposed value is better visibility into vacancy-status inconsistencies and reduced manual correction effort.

Willingness to pay remains unverified.

## 7. Initial Validation Approach

A narrow employer-authorized pilot is recommended.

The pilot could compare:

1. An employer's authorized ATS requisition status.
2. Its official career-site listing.
3. Selected downstream job destinations.

Potential measurements:

- Number of independently confirmed mismatches.
- Precision of mismatch alerts.
- Time between source status change and detection.
- Time required to correct downstream listings.
- Manual effort saved by recruitment operations teams.

No real-world pilot results have been established yet.

## 8. Risks and Limitations

Important risks include:

- No reliable public ground truth for every vacancy.
- Evergreen roles and long hiring cycles.
- Reposted or duplicated advertisements.
- Paused and reopened requisitions.
- Multi-hire positions.
- Limited access to job-board data.
- False positives and unsupported accusations.
- Differences between freshness and genuine hiring intent.

A responsible system must communicate what it knows, where the evidence came from, and when it was last checked.

## 9. Conclusion

Vacancy State Drift is a useful way to frame the operational gap between employer-origin vacancy information and publicly visible recruitment listings.

The research supports further investigation of employer-authorized vacancy reconciliation.

It does not establish a global ghost-job rate or prove that a commercial solution will succeed.

The recommended next step is a controlled pilot with participating employers and measurable status-correction outcomes.

**Core insight:** The opportunity is not to label every outdated job advertisement as fake. It is to help employers establish and maintain reliable vacancy-status information across recruitment channels.

---

**Investigation status:** Completed as exploratory desk research.  
**Product status:** Proposed concept; not yet built or validated.
