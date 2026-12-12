---
title: "DM-02 — Knowledge graph"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-02 — Knowledge graph
Extend knowledge_items kind allowlist: epic, requirement, journey, story, architecture, test_case. IDs immutable (EP/REQ/JRN/US/ARCH/TC + numeric ID); titles/lifecycle indexed. Legacy ticket type=story is executable work, not a product story. Existing type=bug is defect/remediation, not another tracker.
- knowledge_links(from_item_id FK,to_item_id FK,relation,position nullable,created_at/by), composite unique; no self-links; index both directions. Approved baseline edges only; drafts in proposals.
- ticket_knowledge_links(ticket_id FK,item_id FK,relation,pinned_revision_id nullable FK), unique triple; pinned revision must belong to item. Do not duplicate primary epic_id.
Allowed edges:
| From | Relation | To |
|---|---|---|
| epic | addresses | requirement |
| journey | spans | epic |
| journey | includes | story (ordered) |
| epic | contains | story (one primary epic per story) |
| story | satisfies | requirement |
| architecture | governs | epic/story/requirement |
| test_case | verifies | requirement/story/journey |
| ticket | implements | story/requirement |
| ticket | uses | architecture |
| bug ticket | affects | journey/story/requirement/test_case |
All otherwise M:N, no duplicate inverse rows. Reject invalid edge kinds, cross-project IDs and conflicting primary epic unless task explicitly supports another epic via story link. No recursive containment. Reverse traversal derives from same row. Keep links and changes auditable; archived records remain resolvable.
