# Gold relation guidelines (design intent), v1 — 2026-11-30 02:59 SGT

Gold relations describe what the **reference screenshot** (Design2Code, rendered at 1280 px) intends about the layout, expressed over the element ids of the **generated page**. They are the specification against which ground-truth bugs are defined (a gold relation that the browser oracle shows violated somewhere in its width range = a ground-truth bug). They are drafted by AI agents (labelled `drafted_by: agent`) and reviewed by the human.

Vocabulary and semantics: `configs/interfaces.md` §3 (7 kinds; safety kinds checked on 320–1920 px, arrangement kinds on 1024–1920 px).

## Rules
1. **Intent only.** Write a relation iff the reference design clearly shows it. Never consult any verifier, oracle, method output (`results/`, `cache/`, `logs/jobs/`) or M4 prompts while drafting. Whether a relation is currently violated is irrelevant while drafting.
2. **Ids** must exist in `data/pages/<page_id>/dom.json`. Map a reference region to the generated element that implements it (use the generated page's 1280 px rendering `data/renders/<page_id>/w1280.png` and `box_1280` in dom.json only for this mapping). If the generated page has no counterpart, skip it.
3. **Coverage checklist** (go through every item):
   - a. Vertical page structure: `above` between consecutive top-level regions (header → nav → content → footer).
   - b. Non-overlap between visually adjacent, distinct regions/items (columns, sidebar vs main, consecutive cards, nav items, logo vs nav, header vs content). Do not list far-apart pairs that cannot plausibly collide.
   - c. Multi-column structure at desktop: `left_of` (ordered) and `same_row` for side-by-side columns/cards/nav items; `equal_width` for items the design makes equally wide (card rows, equal columns).
   - d. Containment: `contained` for items drawn inside a visible container (box, background, bar) in the reference — e.g. nav items inside the nav bar, cards inside their section.
   - e. Horizontal overflow: `in_viewport` for the outermost page container(s) and for any wide/fixed-width element (full-width bars, wide images, wide containers).
4. Prefer relations between **consecutive** items (item1–item2, item2–item3) over all pairs.
5. Typical size: 15–40 relations per page. Quality over quantity.
6. Each relation gets a one-line `rationale` pointing to what the reference shows.
