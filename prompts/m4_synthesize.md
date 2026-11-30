You are writing a formal layout specification for a web page.

The FIRST image is the reference design (a screenshot of the original page taken in a 1280 px wide window). It is the specification of the intended layout.
A front-end developer re-implemented that design as a new HTML/CSS page. Its elements, with their ids, parents and border boxes [left, top, right, bottom] when rendered at 1280 px, are listed below. The SECOND image is that re-implementation rendered at 1280 px; use it only to understand which id implements which part of the reference.

Your job: write the layout relations that the REFERENCE DESIGN intends, over the ids of the re-implementation. A formal verifier will then check every relation for ALL window widths in the relation's range and report counterexamples, so each relation must be something that should hold at every width of its range, not just at 1280 px.

Relation kinds (border boxes; L,T,R,B = left/top/right/bottom; tolerance 1 px):
| kind | elements | meaning | checked for widths |
|---|---|---|---|
| non_overlap | [A, B] | A and B do not overlap (separated horizontally or vertically) | 320–1920 px |
| contained | [A, P] | A lies inside container P | 320–1920 px |
| in_viewport | [A] | A does not stick out of the window horizontally (no horizontal scrolling) | 320–1920 px |
| above | [A, B] | A ends above where B starts (B_A ≤ T_B) | 320–1920 px |
| left_of | [A, B] | A ends left of where B starts (R_A ≤ L_B) | 1024–1920 px |
| same_row | [A, B] | A and B share a row (their vertical extents overlap) | 1024–1920 px |
| equal_width | [A, B] | A and B are equally wide | 1024–1920 px |

The first four are safety properties that must hold even on a phone-width window; the last three describe the desktop arrangement and are only checked from 1024 px up.

Defect policy of this study (the same for every page): (1) content that sticks out of the window horizontally (forces horizontal scrolling) at any window width from 320 px up is a defect, even if the original design used a fixed width; (2) elements that overlap or collide, items that escape the visible container they are drawn in, and sections whose vertical order changes are defects at any width; (3) side-by-side arrangements (left_of, same_row, equal_width) only count as defects from 1024 px up, because columns may legitimately reflow on narrower windows.

Guidance:
- Focus on relations whose violation would be a visible layout defect: regions or items colliding, items escaping their visible container, content overflowing the window, columns or rows of items breaking apart on desktop, the vertical order of sections changing.
- Cover the page systematically: vertical order of the main sections; in_viewport for every top-level section (page wrapper, header, navigation bar, main content, footer) and every element with a fixed width; non-overlap of visually adjacent regions and of consecutive items in rows (nav items, cards, columns, logo vs. navigation); containment of items drawn inside visible boxes/bars; left_of / same_row / equal_width for desktop columns and rows of items.
- Prefer consecutive pairs (item1–item2, item2–item3) over all pairs. Do not relate far-apart elements that cannot plausibly collide.
- Only state what the reference design clearly intends. If the re-implementation deviates from the reference, the reference wins.
- Use only ids from the list. Ordered kinds: contained [child, container]; above [upper, lower]; left_of [left, right].
- Write between 15 and 40 relations.

Elements of the re-implementation (id, tag, parent id, box at 1280 px, text):
{dom}

Answer with a ```json block containing a list of objects {"type": ..., "elements": [...], "rationale": "one line: what in the reference shows this"}.
