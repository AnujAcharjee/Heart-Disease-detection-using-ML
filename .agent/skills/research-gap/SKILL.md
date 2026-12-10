---
name: research-gap
description: Identify, critically evaluate, verify, and recommend evidence-based research gaps using existing literature reviews, research limitations, and supplementary academic research. Use when investigating research novelty, unresolved problems, and feasible research contributions.
metadata:
  version: "1.0.0"
---

# Research Gap Identification

## 1. Purpose

Identify a scientifically meaningful, evidence-supported, and feasible research gap that can serve as the foundation for the proposed research.

Do not force a research gap to justify a predetermined algorithm, technology, or implementation.

## 2. Required Inputs

Inspect the available research documents:

- `research/literature-review.md`
- `research/literature-survey.md`
- `research/research-limitations.md`
- `research/paper-analysis/`
- `research/STATUS.md`
- `reference-papers/`

Use the existing literature review as the primary analytical foundation.

If the literature review is incomplete, invoke the `literature-review` skill or report the missing prerequisites.

Do not unnecessarily repeat completed literature analysis.

## 3. Load Applicable Rules

Follow the central instructions in `AGENTS.md`.

Load applicable rules from `.agent/rules/`, particularly:

- Academic integrity.
- Citation standards.
- Repository standards.

## 4. Research Gap Identification Workflow

### Step 1: Analyse Existing Research

Review the findings, methodologies, contributions, and limitations documented in the literature review.

Identify:

- Problems already addressed.
- Established research approaches.
- Common methodologies.
- Conflicting experimental findings.
- Unresolved research questions.
- Author-recommended future work.
- Recurring methodological limitations.

Distinguish established findings from assumptions and independent interpretations.

### Step 2: Consolidate Research Limitations

Group related limitations into meaningful categories.

| Limitation ID | Limitation | Supporting Papers | Evidence | Significance |
|---|---|---|---|---|

Classify each limitation as:

- Author-reported limitation.
- Independently inferred limitation.
- Recurring limitation across multiple studies.

Provide citations and page, section, or table references whenever available.

Do not assume that an individual paper's limitation automatically constitutes a broader research gap.

### Step 3: Identify Candidate Research Gaps

Investigate the following gap categories where applicable:

| Gap Type | Description |
|---|---|
| Knowledge Gap | Insufficient understanding of a research problem |
| Methodological Gap | Limitations in existing research methods |
| Dataset Gap | Insufficient dataset coverage, quality, or diversity |
| Validation Gap | Insufficient evaluation or external validation |
| Empirical Gap | Insufficient or conflicting experimental evidence |
| Interpretability Gap | Limited understanding of model behaviour |
| Performance Gap | Unresolved predictive performance limitations |
| Practical Gap | Barriers to practical applicability |
| Reproducibility Gap | Insufficient evidence of reproducible findings |
| Computational Gap | Excessive computational or resource requirements |

Identify approximately three to five candidate research gaps when supported by the evidence.

Do not invent additional gaps merely to meet a numerical target.

### Step 4: Document Candidate Gaps

For each candidate, provide:

- Gap ID.
- Gap title.
- Gap category.
- Existing research approaches.
- Identified limitations.
- Supporting research papers.
- Specific unresolved problem.
- Scientific significance.
- Potential research direction.
- Required datasets and resources.
- Expected implementation complexity.
- Potential research contribution.
- Remaining uncertainties.

Maintain traceability between each candidate gap and its supporting literature.

### Step 5: Verify Research Novelty

Perform a targeted literature search for studies that may already address each promising candidate gap.

Use credible academic sources and relevant search terms.

Search for:

- Similar proposed methodologies.
- Existing solutions to the identified problem.
- Recent publications addressing the same limitations.
- Alternative approaches.
- Related systematic reviews.
- Contradictory evidence.

Record:

- Search queries.
- Academic sources searched.
- Search date.
- Relevant publications discovered.
- Whether the candidate gap remains supported.
- Search and evidence limitations.

Classify each candidate as:

- Supported: Available evidence supports further investigation.
- Partially addressed: Existing research addresses some aspects.
- Already addressed: Existing research substantially addresses the proposed gap.
- Insufficient evidence: Further investigation is required.

Never claim absolute novelty based on a limited literature review.

If external search is unavailable, clearly label the research gap as provisional.

### Step 6: Evaluate Feasibility

Evaluate each candidate against the project constraints defined in `AGENTS.md` and the user's requirements.

Consider:

- Public dataset availability.
- Dataset suitability.
- Computational requirements.
- CPU compatibility.
- Implementation complexity.
- Required technical knowledge.
- Research timeline.
- Financial cost.
- Experimental measurability.
- Scientific significance.
- Strength of supporting evidence.

Prefer research gaps that can be investigated through controlled, reproducible experiments.

Reject candidates requiring unavailable datasets, inaccessible clinical records, unrealistic computational resources, or unsupported assumptions.

### Step 7: Compare Candidate Research Gaps

Prepare a comparative evaluation matrix.

Score each criterion from 1 to 5.

| Criterion | Weight |
|---|---:|
| Strength of supporting evidence | 25% |
| Scientific significance | 20% |
| Implementation feasibility | 20% |
| Dataset availability | 15% |
| Experimental measurability | 10% |
| Potential research contribution | 10% |

Calculate the weighted score using:

Weighted Score = Sum of (Criterion Score × Criterion Weight)

Provide a brief justification for every assigned score.

Treat scores as qualitative decision-support estimates, not experimentally measured results.

A high feasibility score must not compensate for an unsupported research gap.

### Step 8: Recommend a Research Gap

Recommend the most suitable candidate based on:

- Literature evidence.
- Unresolved research problem.
- Scientific significance.
- Implementation feasibility.
- Available datasets.
- Experimental measurability.
- Project constraints.

Explain why the recommended gap is preferable to alternative candidates.

Identify any trade-offs and remaining uncertainties.

Do not guarantee publication acceptance.

### Step 9: Formulate the Research Gap Statement

Write a concise academic research gap statement containing:

1. What existing research has established.
2. What limitations remain.
3. What specific problem remains insufficiently investigated.
4. Why investigating the problem is important.
5. What research direction is proposed.

Use appropriate citations throughout.

Avoid unsupported phrases such as:

- No previous research has addressed this problem.
- This is the first-ever approach.
- The proposed model will outperform existing models.
- The proposed approach guarantees improved accuracy.

Prefer evidence-qualified statements such as:

- The reviewed studies indicate that...
- Existing evidence suggests...
- Limited investigation was identified regarding...
- Further empirical evaluation is required to determine...

### Step 10: Establish Research Traceability

Create a traceability matrix.

| Supporting Paper | Identified Limitation | Candidate Gap | Proposed Investigation | Potential Evaluation |
|---|---|---|---|---|

Ensure the recommended gap can lead to measurable research objectives, research questions, and experiments.

Do not finalize the research methodology during this phase.

## 5. Machine Learning Research Considerations

For machine learning research, investigate relevant issues such as:

- Dataset diversity and representativeness.
- Data leakage.
- Overfitting.
- Class imbalance.
- Feature selection.
- Model generalizability.
- External validation.
- Model calibration.
- Explainability.
- Computational efficiency.
- Reproducibility.
- Reliability across different populations.

For healthcare-related research, additionally consider:

- Clinical relevance of input features.
- Dataset age and population characteristics.
- Sensitivity and specificity.
- False-negative implications.
- Missing clinical measurements.
- Potential demographic bias.
- Limitations of retrospective datasets.
- Lack of clinical validation.

Do not assume that combining existing algorithms, improving accuracy, or adding explainable AI automatically constitutes a novel research contribution.

Do not present an academic prototype as a clinically validated diagnostic system.

## 6. Required Output

Create or update `research/research-gap.md` using the following structure:

# Research Gap Analysis

## 1. Research Context

## 2. Literature Evidence

## 3. Consolidated Research Limitations

## 4. Candidate Research Gaps

## 5. Research Novelty Verification

## 6. Feasibility Analysis

## 7. Comparative Evaluation Matrix

## 8. Recommended Research Gap

## 9. Formal Research Gap Statement

## 10. Proposed Research Direction

## 11. Research Traceability Matrix

## 12. Limitations and Uncertainties

## 13. References

Use formal academic English and the repository's established citation standards.

Preserve existing approved research decisions and avoid duplicating literature review content unnecessarily.

## 7. Quality Verification

Before completing the task, verify that:

- Every candidate gap is supported by identifiable literature evidence.
- Author-reported and inferred limitations are distinguished.
- Closely related research has been investigated where possible.
- Contradictory evidence has not been ignored.
- The recommended gap is specific and measurable.
- Required datasets and resources are reasonably available.
- The proposed research direction is feasible.
- Research novelty is not exaggerated.
- All citations and references are verifiable.
- Uncertainties and access limitations are documented.
- No experimental results or research findings have been fabricated.

## 8. Research State Management

Update `research/STATUS.md` with:

- Current research phase.
- Candidate research gaps identified.
- Recommended research gap.
- Novelty verification status.
- Supporting research documents.
- Remaining uncertainties.
- Approval status.
- Next recommended action.

Mark the recommended research gap as `Pending Approval` until the user explicitly approves it.

## 9. Approval Checkpoint

Present the recommended research gap to the user along with:

- Supporting literature.
- Scientific significance.
- Feasibility assessment.
- Proposed research direction.
- Remaining limitations and uncertainties.

Stop before finalizing the research gap or advancing to research methodology.

After explicit approval, hand off the approved research gap to the `research-methodology` skill.

## 10. Completion Criteria

This skill is complete when an evidence-supported, feasible research gap has been identified, critically evaluated, documented, and presented for user approval.

Never begin implementation or claim that the research gap has been approved without explicit authorization.