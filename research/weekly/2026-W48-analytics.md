# 2026-W48 analytics

Window: 2026-11-20 00:00 UTC through 2026-11-27 15:04 UTC (7d).
Account: PipeMind X (identity not resolved in Typefully; no public posts matched).
Run: Friday analytics. No questions sent. Never IG/TikTok. Never asked Charlie.

## Sources

| Source | Result |
| --- | --- |
| Typefully `analytics:posts:list` with metrics / `includeMetrics` | Not run. CLI returned API key not found. |
| Typefully queue / scheduled drafts | Not run. Same auth block. Full kill not executed. |
| PostHog `x_organic` | Not available. PostHog is not a connected service on this run. |
| X keyword + semantic search, 20–27 Nov 2026 | No PipeMind, hybrid LH2+HTS, SCARLET corridor, or related specialist posts from this account. Hits were unrelated (games, fiction, other products named PipeMind). |
| Ranker file | `xai-org/x-algorithm` `home-mixer/params/param.rs`, header `last sync 2026-11-24T16:00:39Z`. |

Impressions, profile visits, follows, replies, bookmarks, and copy-link events are unmeasured. None are estimated.

## Account totals (7d)

| Metric | Value |
| --- | --- |
| Originals found | 0 |
| Replies found | 0 |
| Impressions | unmeasured |
| Engagements | unmeasured |
| Profile visits | unmeasured |
| Follows from posts | unmeasured |
| Specialist replies | 0 observed |
| PostHog x_organic sessions | unavailable |

## Post grades

Grade rule used: A = specialist reply or copy-link/quote with a named company or corridor. B = profile visit or follow with no specialist reply. C = impressions only. F = shipped and zero specialist signal, or planned and not shipped. Unmeasured is not promoted.

No originals or replies observed in the window. All prior planned slots remain F or untested. No post is A, B, or C.

| Theme (carried / unshipped) | Grade | Why |
| --- | --- | --- |
| Forwardable number (heat-leak / station spacing) | F / untested | Not found shipped in W48. |
| Correction (LH2 is not free cooling for HTS) | F / untested | Not found shipped. |
| Build log (four scores before corridor) | F / untested | Not found shipped. |
| Any multi-week pack or generic growth content | F | Policy: kill and do not redraft. |

## Hypothesis grades (H1–H9)

These are the only hypotheses allowed for next-week variants. None earned A.

| ID | Hypothesis | Grade | Decision |
| --- | --- | --- | --- |
| H1 | Forwardable number, one claim, one source, one implication | untested | Hold. Eligible for a single next-week variant. Not A. |
| H2 | Correction of a repeated HTS/LH2 claim with the constraint | untested | Hold. Eligible. Not A. |
| H3 | Build log of what a module can and cannot do | untested | Hold. Eligible. Not A. |
| H4 | Real design question a TSO engineer can answer with a number | untested | Hold. Not scheduled this week. |
| H5 | External URL only in the first reply | untested | Policy stands. No body-link test. |
| H6 | One original per weekday; no second post inside 3 hours | untested | Policy stands. No multi-week pack. |
| H7 | Friday checklist of at most 7 checks, pasteable | untested | Do not recycle as a series. |
| H8 | 6–10 specific replies before the original | untested | Still the discovery path. No volume replies. |
| H9 | No engagement bait, no hashtags, no IG/TikTok cross-post | policy | Kept. IG and TikTok not touched. |

Losing themes for queue kill: any scheduled or planned draft matching unshipped prior packs (build-log-without-proof, free-cooling, CAPEX-per-km headline, generic hydrogen-is-growing, multi-day content pack, IG/TikTok variants). Kill not executed (Typefully auth).

## Ranker check

Stamp: `last sync 2026-11-24T16:00:39Z`. Core weights that drive the operating system remain consistent with prior verified stamps (copy-link 20.0, reply 5.0 + mutual boost 15.0, follow-author 4.0, like 0.5, profile click 0.0, cold-start impression threshold 200). Author-diversity decay still active. No change that alters the one-original-per-day or reply-quality rules.

## Next week only

2–3 variants, W49 only (30 Nov – 4 Dec 2026), unscheduled. See `reviews/x/2026-W48 Review.md`. No W50+ pack. No multi-week packs.
