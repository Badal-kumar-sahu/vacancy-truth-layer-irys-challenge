# Evidence Register and Research References

**Project:** Vacancy Truth Layer  
**Challenge:** IRYS Challenge 01 — Prove the Value  
**Author:** Badal Kumar Sahu  
**Last updated:** 31 December 2026

This document records the principal public sources used in the three research investigations. Each source is classified by its purpose and the limits of what it can establish.

---

## 1. Academic Research

### E01 — Why is it so hard to find a job now? Enter Ghost Jobs

- **Author:** Hunter Ng
- **Published:** 29 October 2024
- **Source type:** Academic working paper / preprint
- **Link:** https://arxiv.org/abs/2410.21771
- **Used in:** Investigation 001

**Research relevance:** Examines potential ghost-job advertisements using Glassdoor data and an LLM-BERT approach.

**Important limitation:** The reported estimate of up to 21% relates to the paper's examined dataset and methodology. It is not a verified global ghost-job prevalence rate.

---

## 2. Surveys and Market Research

### E02 — Ghost Jobs Report

- **Publisher:** ResumeBuilder
- **Survey date:** 27 August 2026
- **Sample:** 1,011 U.S. adults who had searched for a job within the previous 24 months.
- **Source type:** Survey / publisher-reported findings
- **Link:** https://www.resumebuilder.com/ghost-jobs/
- **Used in:** Investigation 001

**Research relevance:** Reports that 86% of respondents encountered a job advertisement they suspected was not tied to an active hiring need.

**Important limitation:** This measures respondents' reported suspicion, not independently verified employer vacancy status.

### E03 — 2025 Recruiter Nation Report

- **Publisher:** Employ Inc.
- **Source type:** Vendor-sponsored recruitment industry research
- **Link:** https://www.employinc.com/news_item/recruiter-nation-2025-whats-shaping-talent-acquisition-today/
- **Used in:** Investigation 002

**Research relevance:** Provides adjacent evidence about recruitment technology spending and recruiter attitudes toward existing systems.

Reported findings include 67% of talent acquisition leaders planning to increase spending and 82% of recruiters reporting satisfaction with their primary system.

**Important limitation:** These findings indicate broader recruitment technology market activity. They do not demonstrate demand or willingness to pay for Vacancy Truth Layer.

---

## 3. Official Platform Documentation

### E04 — Google JobPosting Structured Data

- **Publisher:** Google Search Central
- **Source type:** Official technical documentation
- **Link:** https://developers.google.com/search/docs/appearance/structured-data/job-posting
- **Used in:** Investigation 001

**Research relevance:** Documents job-posting structured data and guidance for expired or filled job advertisements.

**Important limitation:** Publishing guidance does not independently verify an employer's hiring intent or guarantee that every downstream listing is updated.

### E05 — Google Indexing API

- **Publisher:** Google
- **Source type:** Official API documentation
- **Link:** https://developers.google.com/search/apis/indexing-api/v3/using-api
- **Used in:** Investigation 001

**Research relevance:** Documents supported URL update and removal notification workflows for eligible content.

**Important limitation:** An indexing notification is not proof that every search result or third-party copy has been corrected.

### E06 — Greenhouse Job Board API

- **Publisher:** Greenhouse
- **Source type:** Official API documentation
- **Link:** https://developers.greenhouse.io/job-board.html
- **Used in:** Investigations 001 and 002

**Research relevance:** Documents access to published job-board information and relevant job fields.

**Important limitation:** Access to published job information does not automatically establish the full internal status of every requisition.

### E07 — Indeed Job Sync API

- **Publisher:** Indeed
- **Source type:** Official API documentation
- **Link:** https://docs.indeed.com/job-sync-api
- **Used in:** Investigations 001 and 002

**Research relevance:** Documents supported job synchronization workflows.

**Important limitation:** Documentation establishes available integration mechanisms, not actual synchronization performance across every employer or destination.

### E08 — Schema.org JobPosting

- **Publisher:** Schema.org
- **Source type:** Structured data vocabulary
- **Link:** https://schema.org/JobPosting
- **Used in:** Investigation 001

**Research relevance:** Provides a standard vocabulary for representing job advertisements and their properties.

**Important limitation:** Structured data describes information supplied by publishers. It does not independently authenticate vacancy status.

---

## 4. Official Labour Market Statistics

### E09 — Job Openings and Labor Turnover Survey (JOLTS)

- **Publisher:** U.S. Bureau of Labor Statistics
- **Source type:** Official government statistics
- **Link:** https://www.bls.gov/jlt/
- **Used in:** Investigation 001

**Research relevance:** Provides official labour-market measures concerning job openings, hires, and separations.

**Important limitation:** Statistical job openings are not equivalent to counts of publicly visible online job advertisements.

---

## 5. Recruitment Platform Policies and Documentation

### E10 — LinkedIn: Close a Job Post

- **Publisher:** LinkedIn Help
- **Source type:** Platform documentation
- **Used in:** Investigation 001

**Research relevance:** Relevant to employer-side job-post closure workflows.

### E11 — LinkedIn Job Wrapping FAQ

- **Publisher:** LinkedIn Help
- **Source type:** Platform documentation
- **Used in:** Investigation 001

**Research relevance:** Relevant to job-posting distribution and synchronization through supported recruitment workflows.

**Important limitation:** Platform documentation should not be interpreted as proof of universal synchronization performance.

---

## 6. Evidence Interpretation Framework

The investigations use the following distinctions:

| Evidence category | Appropriate interpretation |
|---|---|
| Academic model estimate | A model-based estimate within a defined dataset |
| Survey response | A respondent's reported experience or belief |
| Official platform documentation | A documented feature, policy, or supported workflow |
| Government statistics | A statistical measure defined by the publishing authority |
| Product or vendor claim | A claim requiring independent verification where material |
| Strategic judgment | A reasoned assessment, not an observed market fact |
| Pilot target | A proposed measurement threshold, not an achieved result |

## 7. Research Integrity Notes

The project follows these rules:

1. Do not combine survey suspicion and model estimates into one prevalence figure.
2. Do not describe an outdated listing as intentionally fraudulent without supporting evidence.
3. Do not present proposed product capabilities as implemented features.
4. Do not describe pricing hypotheses as established market prices.
5. Do not present pilot targets as achieved performance.
6. Preserve the distinction between public documentation and employer-authorized operational evidence.
7. Recheck source availability and content before relying on a claim in future product decisions.

## 8. Outstanding Evidence Requirements

The following evidence is still needed:

- Direct interviews with recruitment operations leaders.
- Employer-authorized ATS status records.
- Timestamped career-site and job-board observations.
- Independently adjudicated mismatch cases.
- Real-world detection and correction measurements.
- Paid pilot commitments and renewal evidence.

These are necessary to move from exploratory research to product validation.

---

**Evidence status:** Public-source desk research.  
**Operational evidence:** Not yet collected.  
**Commercial validation:** Pending.
