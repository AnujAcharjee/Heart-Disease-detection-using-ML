---
name: humanizer
description: Edit existing prose for a natural, direct voice. Use when asked to humanize, polish, or make a draft sound less formulaic, especially for literature reviews and research manuscripts.
---

# Humanizer

1. Read the passage and the surrounding section. Match the intended audience, the author's voice, and the requested level of editing.
2. Replace vague framing, repeated transitions, and abstract filler with the actual subject and action. Vary sentence length where it improves the flow. Keep technical terms consistent across the document.
3. Preserve claims, uncertainty, attribution, citations, quotations, and numerical results. Keep reported findings distinct from the author's interpretation. Leave code, equations, dataset names, and link targets intact.
4. Compare the revision with the source. Check that every citation still supports the same claim and that the rewrite preserves qualifiers such as sample size, evaluation split, and metric. Flag ambiguous or unsupported claims separately for the author to resolve.

For example, revise “It is important to note that the model demonstrated strong performance, achieving an F1 score of 0.81 on the held-out test set” to “The model achieved an F1 score of 0.81 on the held-out test set.”

Return the revised prose when given a passage. When asked to edit a file, limit changes to the requested text and report any unresolved factual questions separately.
