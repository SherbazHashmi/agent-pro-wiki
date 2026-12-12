---
title: "Ideation Mode — delivery backlog"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# Ideation Mode — delivery backlog
Proposed, not imported. Use [ticket payloads](ideation-tickets.json) with Claude Code and existing Agent Pro board, not GitHub Issues. Each ticket links one focused build sheet plus small requirement and architecture slices. This index is for planning, not the worker prompt.
## Order
Phase A IDE-01: one Gold lead ticket for epic linking and structured dependencies; IDE-02–05 reference-only, not imported. Create/link Ideation Mode epic after the API ships; classify existing tickets with owner review. Phase B IDE-06–12: host schema and data model. Complete phase A before IDE-06; serialise schema edits IDE-06 → 08 → 11 → 12; IDE-07 then implements graph logic. Other application work follows prerequisites. Phase C IDE-13–24: application services, ticket context, release, progress, MCP and acceptance. IDE-01 establishes deterministic dependency eligibility. Until installed, keep downstream tickets Backlog and use manual blocks if needed. Preserve existing reliability/grade/unsupervised backlog ahead of broad feature expansion.
| Key | Ticket | Priority | Work / grade | Dependencies |
|---|---|---|---|---|
| IDE-01 | [Epic linking and structured ticket dependencies (lead)](ideation/ide-01.md) | urgent | build / gold | — |
| IDE-06 | [Knowledge graph schema and migrations](ideation/ide-06.md) | high | build / gold | IDE-01 |
| IDE-07 | [Typed knowledge graph service](ideation/ide-07.md) | high | build / silver | IDE-06, IDE-12 |
| IDE-08 | [Revision and slice schema](ideation/ide-08.md) | high | build / silver | IDE-06 |
| IDE-09 | [Pinned wiki slice resolver [lead]](ideation/ide-09.md) | high | build / gold | IDE-08 |
| IDE-10 | [Ticket context manifest service](ideation/ide-10.md) | high | build / gold | IDE-07, IDE-08, IDE-09 |
| IDE-11 | [Proposal and approval schema](ideation/ide-11.md) | high | build / gold | IDE-08 |
| IDE-12 | [Evidence schema and store](ideation/ide-12.md) | high | build / silver | IDE-11 |
| IDE-13 | [Knowledge read API and trace [lead]](ideation/ide-13.md) | high | build / gold | IDE-07, IDE-09, IDE-10 |
| IDE-14 | [Ticket context panel and CLI](ideation/ide-14.md) | high | build / gold | IDE-13 |
| IDE-15 | [Runner bounded context selection and evidence](ideation/ide-15.md) | high | build / gold | IDE-13 |
| IDE-16 | [Draft proposals and wiki PR writer [lead]](ideation/ide-16.md) | high | build / gold | IDE-09, IDE-11, IDE-13 |
| IDE-17 | [Human review and atomic approval [lead]](ideation/ide-17.md) | high | build / gold | IDE-16 |
| IDE-18 | [Idempotent ticket materialisation and release [lead]](ideation/ide-18.md) | high | build / gold | IDE-10, IDE-11, IDE-17 |
| IDE-19 | [Progress rollups](ideation/ide-19.md) | high | build / silver | IDE-07, IDE-12, IDE-18 |
| IDE-20 | [Knowledge and proposal web views](ideation/ide-20.md) | medium | build / silver | IDE-13, IDE-17, IDE-18 |
| IDE-21 | [Progress web view](ideation/ide-21.md) | medium | build / silver | IDE-19 |
| IDE-22 | [MCP adapter read tools](ideation/ide-22.md) | medium | build / gold | IDE-13, IDE-19 |
| IDE-23 | [MCP proposal tools and client smoke test [lead]](ideation/ide-23.md) | medium | build / gold | IDE-16, IDE-17, IDE-22 |
| IDE-24 | [End-to-end acceptance and adversarial QA](ideation/ide-24.md) | high | qa / gold | IDE-01, IDE-14, IDE-15, IDE-18, IDE-20, IDE-21, IDE-23 |
## Claude Code import contract
Read AGENTS.md, kb/project.md, SPEC.md, current shared/board_cli.py, host/board/db.py, grades.py and requirements.py. Inspect live board for duplicates or partially completed work before writing. Use authenticated existing project board API (POST /api/tickets or current supported board create flags) with each payload. Planning keys IDE-xx are not real AB IDs. Do not assign invented AB IDs or send epic_id/depends_on to older host. After IDE-01 ships use actual IDs and new API. Capture returned ticket IDs; maintain map in a local import report; include planning dependencies in description; once IDE-01 ships map to real IDs and persist dependencies. Use board set rank after creation only with owner-authorised reorder and correct column; priority values urgent/high/medium/low. Use actual work values architecture/design/build/qa and grade bronze/silver/gold; runner work.py treats architecture/design as document-only, so schema implementation must be work=build even at Gold grade; minimum grade override per current implementation. No machine needs unless justified; current needs supports system only. Leave assignee unassigned for role pool. Keep tickets Backlog, do not move to claimable without approval. After epic support ships create/link existing IDE tickets to real epic. Review overlap with live backlog first; do not delete, reorder unrelated work, merge or install. Existing local-agent build sheet rule: at most one source file + test, tiny hook exception. Split composite tickets where appropriate; IDE-01 deliberately one Gold lead ticket with focused internal commits. UI work references design system. JSON payloads are draft inputs; verify latest API and auth. Report real IDs, duplicates and skipped items.
