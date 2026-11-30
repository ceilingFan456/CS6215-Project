;; From file://<REPO>/data/pages/p9610_v2/p9610_v2.html

(define-stylesheet p9610_v2
  (*
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)])
  ((tag body)
   [font-family "Arial, sans-serif"]
   [color (rgb 52 67 79)]
   [background-color (rgb 255 255 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id header)
   [position relative]
   [height (px 79)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 232 232 232)])
  ((id nav)
   [position absolute]
   [right (px 70)]
   [top (px 16)]
   [width (px 450)]
   [height (px 48)])
  ((class nav-item)
   [position absolute]
   [top (px 0)]
   [display block]
   [font-size (px 14)]
   [font-weight bold]
   [line-height (px 48)]
   [height (px 48)]
   [color (rgb 52 67 79)])
  ((id nav-item-1)
   [left (px 0)]
   [width (px 60)])
  ((id nav-item-2)
   [left (px 79)]
   [width (px 100)])
  ((id nav-item-3)
   [left (px 197)]
   [width (px 40)])
  ((id nav-cta)
   [right (px 0)]
   [width (px 175)]
   [height (px 44)]
   [line-height (px 44)]
   [border-top-width (px 2)]
   [border-top-style solid]
   #;[border-top-color (rgb 136 136 136)]
   [border-right-width (px 2)]
   [border-right-style solid]
   #;[border-right-color (rgb 136 136 136)]
   [border-bottom-width (px 2)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 136 136 136)]
   [border-left-width (px 2)]
   [border-left-style solid]
   #;[border-left-color (rgb 136 136 136)]
   #;[border-image-outset 0]
   #;[border-image-repeat stretch]
   #;[border-image-slice (% 100)]
   #;[border-image-source none]
   #;[border-image-width 1]
   #;[border-top-left-radius (px 6)]
   #;[border-top-right-radius (px 6)]
   #;[border-bottom-right-radius (px 6)]
   #;[border-bottom-left-radius (px 6)]
   [text-align center])
  ((id content)
   [position relative]
   [width (px 940)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto]
   [padding-top (px 60)]
   [height (px 576)])
  ((id photo)
   [float left]
   [width (px 235)]
   [height (px 132)]
   [background-color (rgb 0 0 255)]
   #;[border-top-left-radius (px 6)]
   #;[border-top-right-radius (px 6)]
   #;[border-bottom-right-radius (px 6)]
   #;[border-bottom-left-radius (px 6)])
  ((id bio)
   [float left]
   [margin-left (px 60)]
   [width (px 645)])
  ((desc (id bio) (tag h1))
   [font-family "Georgia, serif"]
   [font-size (px 42)]
   [line-height (px 50)]
   [margin-bottom (px 32)])
  ((desc (id bio) (tag p))
   [font-size (px 16)]
   [line-height (px 24)])
  ((desc (id bio) (tag h3))
   [font-family "Georgia, serif"]
   [font-size (px 16)]
   [line-height (px 20)]
   [margin-top (px 26)]
   [margin-bottom (px 12)])
  ((desc (id bio) (and (tag p) (class fact)))
   [color (rgb 138 144 153)]
   [font-style italic])
  ((id pager)
   [position absolute]
   [left (px 0)]
   [top (px 388)]
   [width (px 940)]
   [height (px 70)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 236 236 236)])
  ((class pager-btn)
   [position absolute]
   [top (px 30)]
   [height (px 32)]
   [line-height (px 32)]
   [border-top-width (px 2)]
   [border-top-style solid]
   #;[border-top-color (rgb 136 136 136)]
   [border-right-width (px 2)]
   [border-right-style solid]
   #;[border-right-color (rgb 136 136 136)]
   [border-bottom-width (px 2)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 136 136 136)]
   [border-left-width (px 2)]
   [border-left-style solid]
   #;[border-left-color (rgb 136 136 136)]
   #;[border-image-outset 0]
   #;[border-image-repeat stretch]
   #;[border-image-slice (% 100)]
   #;[border-image-source none]
   #;[border-image-width 1]
   #;[border-top-left-radius (px 5)]
   #;[border-top-right-radius (px 5)]
   #;[border-bottom-right-radius (px 5)]
   #;[border-bottom-left-radius (px 5)]
   [font-size (px 12)]
   [font-weight bold]
   [text-align center])
  ((id pager-prev)
   [right (px 94)]
   [width (px 98)])
  ((id pager-next)
   [right (px 0)]
   [width (px 70)])
  ((id cta-bar)
   [position relative]
   [height (px 160)]
   [background-color (rgb 62 168 245)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id cta-text)
   [position absolute]
   [right (px 289)]
   [top (px 56)]
   [width (px 220)]
   [text-align right]
   [font-family "Georgia, serif"]
   [font-size (px 18)]
   [line-height (px 24)]
   [color (rgb 255 255 255)])
  ((class cta-line)
   [display block]
   [height (px 24)])
  ((id cta-btn)
   [position absolute]
   [right (px 70)]
   [top (px 56)]
   [width (px 175)]
   [height (px 44)]
   [line-height (px 44)]
   [border-top-width (px 2)]
   [border-top-style solid]
   #;[border-top-color (rgb 255 255 255)]
   [border-right-width (px 2)]
   [border-right-style solid]
   #;[border-right-color (rgb 255 255 255)]
   [border-bottom-width (px 2)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 255 255 255)]
   [border-left-width (px 2)]
   [border-left-style solid]
   #;[border-left-color (rgb 255 255 255)]
   #;[border-image-outset 0]
   #;[border-image-repeat stretch]
   #;[border-image-slice (% 100)]
   #;[border-image-source none]
   #;[border-image-width 1]
   #;[border-top-left-radius (px 6)]
   #;[border-top-right-radius (px 6)]
   #;[border-bottom-right-radius (px 6)]
   #;[border-bottom-left-radius (px 6)]
   [color (rgb 255 255 255)]
   [font-size (px 14)]
   [font-weight bold]
   [text-align center])
  ((id footer)
   [position relative]
   [height (px 150)]
   [background-color (rgb 47 69 88)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]
   [color (rgb 255 255 255)])
  ((id footer-left)
   [position absolute]
   [left (px 200)]
   [top (px 52)]
   [width (px 300)]
   [height (px 50)])
  ((class small-label)
   [font-size (px 12)]
   [color (rgb 168 179 189)]
   [line-height (px 16)]
   [height (px 16)])
  ((class social)
   [position absolute]
   [top (px 26)]
   [display block]
   [font-size (px 14)]
   [line-height (px 20)]
   [height (px 20)])
  ((id social-facebook)
   [left (px 30)]
   [width (px 80)])
  ((id social-instagram)
   [left (px 145)]
   [width (px 80)])
  ((id footer-right)
   [position absolute]
   [right (px 70)]
   [top (px 54)]
   [width (px 400)]
   [height (px 50)]
   [text-align right])
  ((id footer-note)
   [font-size (px 14)]
   [line-height (px 20)]
   [height (px 20)]
   [color (rgb 168 179 189)]
   [margin-top (px 10)])
  ((desc (id footer-note) (tag span))
   [color (rgb 255 255 255)]))

(define-fonts p9610_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [14 "Arial, sans-serif" 700 normal 12 2 1 1 16]
  [42 "Georgia, serif" 700 normal 37 5 8 8 58]
  [16 "Georgia, serif" 700 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 italic 13.5 2.5 1.5 1.5 19]
  [12 "Arial, sans-serif" 700 normal 10 2 1 1 14]
  [18 "Georgia, serif" 400 normal 16 2 4 4 26]
  [12 "Arial, sans-serif" 400 normal 10 2 1 1 14]
  [14 "Arial, sans-serif" 400 normal 12 2 1 1 16])

(define-browser p9610_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p9610_v2
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id header]
     ([div :num 5 :id nav]
      ([div :num 6 :id nav-item-1 :class (nav-item)] "ABOUT") " "
      ([div :num 7 :id nav-item-2 :class (nav-item)] "ARCHITECTS") " "
      ([div :num 8 :id nav-item-3 :class (nav-item)] "FAQ") " "
      ([div :num 9 :id nav-cta :class (nav-item)] "GET MY FLOORPLAN")))
    ([div :num 10 :id content]
     ([div :num 11 :id photo]) " "
     ([div :num 12 :id bio]
      ([h1 :num 13] "Ivan Postolov")
      ([p :num 14] "My career started in computer science, where I discovered and started tinkering with architectural software. I've been hooked ever since, and have become a freelance architectural designer.")
      ([h3 :num 15] "Architecture fun fact:")
      ([p :num 16 :class (fact)] "My favourite building is Burj Khalifa In Dubai, because of its unique build. The combination of steel, aluminium and glass is amazing for this wonderful tall building.")) " "
     ([div :num 17 :id pager]
      ([div :num 18 :id pager-prev :class (pager-btn)] "PREVIOUS") " "
      ([div :num 19 :id pager-next :class (pager-btn)] "NEXT")))
    ([div :num 20 :id cta-bar]
     ([div :num 21 :id cta-text]
      ([div :num 22 :id cta-line-1 :class (cta-line)] "Get your own")
      ([div :num 23 :id cta-line-2 :class (cta-line)] "interactive floorplan:")) " "
     ([div :num 24 :id cta-btn] "GET MY FLOORPLAN"))
    ([div :num 25 :id footer]
     ([div :num 26 :id footer-left]
      ([div :num 27 :id find-us-label :class (small-label)] "FIND US ON")
      ([div :num 28 :id social-facebook :class (social)] "Facebook") " "
      ([div :num 29 :id social-instagram :class (social)] "Instagram")) " "
     ([div :num 30 :id footer-right]
      ([div :num 31 :id questions-label :class (small-label)] "QUESTIONS OR COMMENTS?")
      ([div :num 32 :id footer-note] "See our "
       ([span :num 33] "FAQ") " or email us at "
       ([span :num 34] "[EMAIL REDACTED]")))))))

(define-layout p9610_v2 (p9610_v2 p9610_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1026 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1026 :elt 3]
    ([BLOCK :x 0 :y 0 :w 1268 :h 80 :elt 4]
     ([BLOCK :x 748 :y 16 :w 450 :h 48 :elt 5]
      ([BLOCK :x 748 :y 16 :w 60 :h 48 :elt 6]
       ([LINE]
        ([TEXT :x 748 :y 32 :w 2987/60 :h 16 :text "ABOUT"])))
      ([BLOCK :x 827 :y 16 :w 100 :h 48 :elt 7]
       ([LINE]
        ([TEXT :x 827 :y 32 :w 2707/30 :h 16 :text "ARCHITECTS"])))
      ([BLOCK :x 945 :y 16 :w 40 :h 48 :elt 8]
       ([LINE]
        ([TEXT :x 945 :y 32 :w 1727/60 :h 16 :text "FAQ"])))
      ([BLOCK :x 1019 :y 16 :w 179 :h 48 :elt 9]
       ([LINE]
        ([TEXT :x 62171/60 :y 32 :w 4339/30 :h 16 :text "GET MY FLOORPLAN"])))))
    ([BLOCK :x 164 :y 80 :w 940 :h 636 :elt 10]
     ([BLOCK :x 164 :y 140 :w 235 :h 132 :elt 11])
     ([BLOCK :x 459 :y 140 :w 645 :h 260 :elt 12]
      ([BLOCK :x 459 :y 140 :w 645 :h 50 :elt 13]
       ([LINE]
        ([TEXT :x 459 :y 136 :w 17291/60 :h 58 :text "Ivan Postolov"])))
      ([BLOCK :x 459 :y 222 :w 645 :h 72 :elt 14]
       ([LINE]
        ([TEXT :x 459 :y 224.5 :w 35813/60 :h 19 :text "My career started in computer science, where I discovered and started tinkering with " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 248.5 :w 11591/20 :h 19 :text "architectural software. I've been hooked ever since, and have become a freelance " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 272.5 :w 4697/30 :h 19 :text "architectural designer."])))
      ([BLOCK :x 459 :y 320 :w 645 :h 20 :elt 15]
       ([LINE]
        ([TEXT :x 459 :y 318.5 :w 2111/12 :h 23 :text "Architecture fun fact:"])))
      ([BLOCK :x 459 :y 352 :w 645 :h 48 :elt 16]
       ([LINE]
        ([TEXT :x 459 :y 354.5 :w 38321/60 :h 19 :text "My favourite building is Burj Khalifa In Dubai, because of its unique build. The combination " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 378.5 :w 15077/30 :h 19 :text "of steel, aluminium and glass is amazing for this wonderful tall building."]))))
     ([BLOCK :x 164 :y 468 :w 940 :h 71 :elt 17]
      ([BLOCK :x 908 :y 499 :w 102 :h 36 :elt 18]
       ([LINE]
        ([TEXT :x 928 :y 510 :w 62 :h 14 :text "PREVIOUS"])))
      ([BLOCK :x 1030 :y 499 :w 74 :h 36 :elt 19]
       ([LINE]
        ([TEXT :x 1051 :y 510 :w 32 :h 14 :text "NEXT"])))))
    ([BLOCK :x 0 :y 716 :w 1268 :h 160 :elt 20]
     ([BLOCK :x 759 :y 772 :w 220 :h 48 :elt 21]
      ([BLOCK :x 759 :y 772 :w 220 :h 24 :elt 22]
       ([LINE]
        ([TEXT :x 5177/6 :y 771 :w 697/6 :h 26 :text "Get your own"])))
      ([BLOCK :x 759 :y 796 :w 220 :h 24 :elt 23]
       ([LINE]
        ([TEXT :x 47821/60 :y 795 :w 10919/60 :h 26 :text "interactive floorplan:"]))))
     ([BLOCK :x 1019 :y 772 :w 179 :h 48 :elt 24]
      ([LINE]
       ([TEXT :x 62171/60 :y 788 :w 4339/30 :h 16 :text "GET MY FLOORPLAN"]))))
    ([BLOCK :x 0 :y 876 :w 1268 :h 150 :elt 25]
     ([BLOCK :x 200 :y 928 :w 300 :h 50 :elt 26]
      ([BLOCK :x 200 :y 928 :w 300 :h 16 :elt 27]
       ([LINE]
        ([TEXT :x 200 :y 929 :w 208/3 :h 14 :text "FIND US ON"])))
      ([BLOCK :x 230 :y 954 :w 80 :h 20 :elt 28]
       ([LINE]
        ([TEXT :x 230 :y 956 :w 922/15 :h 16 :text "Facebook"])))
      ([BLOCK :x 345 :y 954 :w 80 :h 20 :elt 29]
       ([LINE]
        ([TEXT :x 345 :y 956 :w 1867/30 :h 16 :text "Instagram"]))))
     ([BLOCK :x 798 :y 930 :w 400 :h 50 :elt 30]
      ([BLOCK :x 798 :y 930 :w 400 :h 16 :elt 31]
       ([LINE]
        ([TEXT :x 1026 :y 931 :w 172 :h 14 :text "QUESTIONS OR COMMENTS?"])))
      ([BLOCK :x 798 :y 956 :w 400 :h 20 :elt 32]
       ([LINE]
        ([TEXT :x 17893/20 :y 958 :w 52.9 :h 16 :text "See our "])
        ([INLINE :x 18951/20 :y 958 :w 28 :h 16 :elt 33]
         ([TEXT :x 18951/20 :y 958 :w 28 :h 16 :text "FAQ"]))
        ([TEXT :x 19511/20 :y 958 :w 5507/60 :h 16 :text " or email us at "])
        ([INLINE :x 3202/3 :y 958 :w 392/3 :h 16 :elt 34]
         ([TEXT :x 3202/3 :y 958 :w 392/3 :h 16 :text "[EMAIL REDACTED]"]))))))))))

(define-problem p9610_v2
  :title ""
  :url "file://<REPO>/data/pages/p9610_v2/p9610_v2.html"
  :sheets firefox p9610_v2
  :fonts p9610_v2
  :layouts p9610_v2
  :features css:position css:font-size css:float empty-text float:2)

