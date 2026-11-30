# If short on time: review these first

These are the gold relations of the 6 test pages that the browser oracle shows VIOLATED (= the 33 ground-truth bugs). Each one counts directly in recall/precision, so confirming or rejecting them has the biggest effect. Use the row number (#) to mark them in the page's `review/<page>.md` file. No method outputs are shown here.

## p12024_v1  (`review/p12024_v1.md`, overlay `review/p12024_v1_ids.png`)
- #2: `contained(logo, header)` violated on [[320, 856]] px — Reference: the centered blue logo block is drawn inside the header band, above the separator rule.
- #3: `in_viewport(wrapper)` violated on [[320, 1192]] px — Reference: the outermost content container (40 px margins, x 40-1240) below the header must not overflow.
- #7: `in_viewport(main)` violated on [[320, 1192]] px — Reference: the wide main column extends to the right margin (x 1240) and must not overflow.
- #22: `in_viewport(slider)` violated on [[320, 1192]] px — Reference: the wide 900 px hero slider must stay inside the page horizontally.

## p11791_v1  (`review/p11791_v1.md`, overlay `review/p11791_v1_ids.png`)
- #2: `in_viewport(page)` violated on [[320, 1192]] px — Reference: outermost centered content container (86-1194px) holding article column and sidebar must not overflow horizontally.
- #4: `contained(nav, header)` violated on [[320, 704]] px — Reference: nav links Home/Fitness/Nutrition/Weight Loss sit inside the header bar.
- #31: `in_viewport(hero-image)` violated on [[320, 808]] px — Reference: wide (~728px) image filling the article column must not overflow.
- #32: `in_viewport(sidebar)` violated on [[320, 1192]] px — Reference: fixed-width right sidebar ends at ~1194px inside the viewport; must not overflow.

## p14268_v1  (`review/p14268_v1.md`, overlay `review/p14268_v1_ids.png`)
- #20: `contained(nav-item-4, topbar)` violated on [[320, 472]] px — Reference: GET CONNECTED is drawn inside the dark top bar.
- #23: `contained(logo, header)` violated on [[320, 504]] px — Reference: logo block sits inside the dark header band with margins on all sides.
- #30: `contained(cta-title, cta)` violated on [[320, 656]] px — Reference: CTA title is drawn within the light-grey CTA band.
- #31: `contained(visit-btn, cta)` violated on [[320, 824]] px — Reference: green VISIT button is drawn within the light-grey CTA band.
- #35: `contained(links-grid, links-panel)` violated on [[320, 1112]] px — Reference: the 2x2 icon-link grid is drawn inside the green panel background.
- #51: `contained(gatherings-row, gatherings)` violated on [[320, 992]] px — Reference: the three gathering columns are drawn inside the navy 'Our Gatherings' background.
- #59: `in_viewport(gatherings-row)` violated on [[320, 992]] px — [added by reviewer] Reference: the three-column gathering row is a wide container (~1000 px, x 143-1137) that must not overflow horizontally.

## p7_v1  (`review/p7_v1.md`, overlay `review/p7_v1_ids.png`)
- #38: `equal_width(card-2, card-3)` violated on [[1024, 1920]] px — Reference: same equal three-column explore grid.
- #45: `in_viewport(page)` violated on [[320, 1272]] px — Reference: outermost page container spans the 1280 px width with no horizontal overflow.
- #46: `in_viewport(header)` violated on [[320, 1272]] px — Reference: full-width header band from nav columns to the logo at the right edge.
- #47: `in_viewport(logo)` violated on [[320, 1248]] px — Reference: fixed-width logo block pinned near the right edge (x 1158-1250) must stay on screen.
- #48: `in_viewport(cards)` violated on [[320, 1176]] px — Reference: wide three-card row spans x 100-1180 and must not overflow.

## p10942_v1  (`review/p10942_v1.md`, overlay `review/p10942_v1_ids.png`)
- #4: `in_viewport(content)` violated on [[320, 1112]] px — Reference: wide centered 80-1200 container holding the text column and contact form is the outermost content wrapper; must fit the viewport.
- #7: `contained(nav-item-1, header)` violated on [[320, 384]] px — Reference: the first nav link 'Home' is inside the header bar.
- #8: `contained(nav-item-4, header)` violated on [[320, 1112]] px — Reference: the last nav link 'IT Asset Disposition' is inside the header bar at its right edge (~1192).
- #43: `contained(footer-about, footer)` violated on [[320, 408]] px — Reference: about paragraph is drawn on the black footer background.
- #44: `contained(footer-links, footer)` violated on [[320, 792]] px — Reference: LINKS column is drawn on the black footer background.
- #45: `contained(footer-contact, footer)` violated on [[320, 1112]] px — Reference: CONTACT column is drawn on the black footer background.

## p8699_v1  (`review/p8699_v1.md`, overlay `review/p8699_v1_ids.png`)
- #24: `in_viewport(page)` violated on [[320, 1272]] px — Outermost page container; the reference has no horizontal overflow.
- #25: `in_viewport(header)` violated on [[320, 1272]] px — Full-width header band should not overflow horizontally.
- #26: `in_viewport(title-large)` violated on [[320, 1064]] px — Very wide (~1040 px) large title spans most of the reference width; must stay within the viewport.
- #27: `in_viewport(title-small)` violated on [[320, 1032]] px — [added by reviewer] Reference: the small serif title is a wide (~810 px, x 266-1078) single-line element; it must not overflow horizontally.
- #28: `in_viewport(nav)` violated on [[320, 616]] px — Fixed-width (580 px) black nav bar is a wide element that should not overflow.
- #29: `in_viewport(hero-image)` violated on [[320, 1168]] px — Fixed-size (450x300 px) blue image block is wide and should stay within the viewport.
- #30: `in_viewport(main)` violated on [[320, 600]] px — Wide (~510 px) text column should not overflow horizontally.
