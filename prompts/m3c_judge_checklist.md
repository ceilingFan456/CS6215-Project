You are reviewing a re-implemented web page for responsive layout bugs.

The FIRST image is the reference design (a screenshot of the original page in a 1280 px wide window); it is the specification of the intended layout.
A front-end developer re-implemented that design in HTML/CSS. The next FOUR images show the re-implementation rendered in a browser at window widths of 320, 768, 1280 and 1920 px (in that order).

Find the layout bugs of the re-implementation: places where, at some window width between 320 and 1920 px, the page violates the layout that the reference design intends. Report each bug as a violated relation over the element ids listed below, using these relation kinds (border boxes; tolerance 1 px):
| kind | elements | the INTENDED relation (a bug = it is violated) | relevant widths |
|---|---|---|---|
| non_overlap | [A, B] | A and B do not overlap | 320–1920 px |
| contained | [A, P] | A lies inside container P | 320–1920 px |
| in_viewport | [A] | A does not stick out of the window horizontally | 320–1920 px |
| above | [A, B] | A ends above where B starts | 320–1920 px |
| left_of | [A, B] | A ends left of where B starts | 1024–1920 px |
| same_row | [A, B] | A and B share a row (vertical extents overlap) | 1024–1920 px |
| equal_width | [A, B] | A and B are equally wide | 1024–1920 px |

Defect policy of this study (the same for every page): (1) content that sticks out of the window horizontally (forces horizontal scrolling) at any window width from 320 px up is a defect, even if the original design used a fixed width; (2) elements that overlap or collide, items that escape the visible container they are drawn in, and sections whose vertical order changes are defects at any width; (3) side-by-side arrangements (left_of, same_row, equal_width) only count as defects from 1024 px up, because columns may legitimately reflow on narrower windows.

Check the page systematically, relation kind by relation kind, before answering: vertical order of the main sections; in_viewport for every top-level section (page wrapper, header, navigation bar, main content, footer) and every element with a fixed width; non-overlap of visually adjacent regions and of consecutive items in rows (nav items, cards, columns, logo vs. navigation); containment of items drawn inside visible boxes/bars; left_of / same_row / equal_width for desktop columns and rows of items. Prefer consecutive pairs (item1–item2, item2–item3). Only report what violates the layout the reference design clearly intends.

Elements of the re-implementation (id, tag, parent id, box [left, top, right, bottom] at 1280 px, text):
{dom}

Ordered kinds: contained [child, container]; above [upper, lower]; left_of [left, right]. Use only ids from the list.
For each bug give your best estimate of the window-width interval [lo, hi] (within 320–1920) where the relation is violated.
Report only bugs you are reasonably confident about. Answer with a ```json block containing a list of objects
{"type": ..., "elements": [...], "widths": [lo, hi], "explanation": "one line"} (an empty list if there are no bugs).
