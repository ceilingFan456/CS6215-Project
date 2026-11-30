;; From file://<REPO>/data/pages/p9610_v1/p9610_v1.html

(define-stylesheet p9610_v1
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [font-family "Arial, sans-serif"]
   [color (rgb 51 65 78)]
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
   #;[border-bottom-color (rgb 238 238 238)])
  ((id nav)
   [position absolute]
   [right (px 70)]
   [top (px 16)]
   [height (px 48)])
  ((class nav-item)
   [float left]
   [height (px 48)]
   [line-height (px 48)]
   [font-size (px 14)]
   [font-weight bold]
   [color (rgb 51 65 78)]
   [margin-left (px 33)])
  ((id nav-cta)
   [float left]
   [margin-left (px 29)]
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
   #;[border-top-left-radius (px 5)]
   #;[border-top-right-radius (px 5)]
   #;[border-bottom-right-radius (px 5)]
   #;[border-bottom-left-radius (px 5)]
   [text-align center]
   [font-size (px 14)]
   [font-weight bold]
   [color (rgb 51 65 78)])
  ((id main)
   [position relative]
   [width (px 940)]
   [height (px 636)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto])
  ((id photo)
   [position absolute]
   [left (px 0)]
   [top (px 60)]
   [width (px 235)]
   [height (px 132)]
   [background-color (rgb 0 0 255)]
   #;[border-top-left-radius (px 6)]
   #;[border-top-right-radius (px 6)]
   #;[border-bottom-right-radius (px 6)]
   #;[border-bottom-left-radius (px 6)])
  ((id bio)
   [position absolute]
   [left (px 295)]
   [top (px 60)]
   [width (px 645)])
  ((desc (id bio) (tag h1))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-family "Georgia, serif"]
   [font-size (px 42)]
   [line-height (px 48)]
   [color (rgb 51 65 78)])
  ((desc (id bio) (and (tag p) (class text)))
   [margin-top (px 34)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 16)]
   [line-height (px 24)])
  ((desc (id bio) (tag h3))
   [margin-top (px 24)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-family "Georgia, serif"]
   [font-size (px 16)]
   [line-height (px 26)])
  ((desc (id bio) (and (tag p) (class fact)))
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 16)]
   [line-height (px 24)]
   [font-style italic]
   [color (rgb 136 136 136)])
  ((id divider)
   [position absolute]
   [left (px 0)]
   [top (px 388)]
   [width (px 940)]
   [height (px 1)]
   [background-color (rgb 238 238 238)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id btn-next)
   [position absolute]
   [right (px 0)]
   [top (px 419)]
   [width (px 70)]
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
   [text-align center]
   [font-size (px 12)]
   [font-weight bold])
  ((id btn-prev)
   [position absolute]
   [right (px 94)]
   [top (px 419)]
   [width (px 98)]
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
   [text-align center]
   [font-size (px 12)]
   [font-weight bold])
  ((id cta-band)
   [position relative]
   [height (px 160)]
   [background-color (rgb 63 168 244)]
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
   [width (px 300)]
   [text-align right]
   [font-family "Georgia, serif"]
   [font-size (px 18)]
   [line-height (px 24)]
   [color (rgb 255 255 255)])
  ((id cta-button)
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
   #;[border-top-left-radius (px 5)]
   #;[border-top-right-radius (px 5)]
   #;[border-bottom-right-radius (px 5)]
   #;[border-bottom-left-radius (px 5)]
   [text-align center]
   [font-size (px 14)]
   [font-weight bold]
   [color (rgb 255 255 255)])
  ((id footer)
   [position relative]
   [height (px 150)]
   [background-color (rgb 47 68 89)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]
   [color (rgb 255 255 255)])
  ((id footer-social)
   [position absolute]
   [left (px 200)]
   [top (px 52)]
   [width (px 300)])
  ((class small-label)
   [font-size (px 12)]
   [color (rgb 170 180 190)]
   [line-height (px 14)])
  ((id social-links)
   [margin-top (px 13)]
   [height (px 20)])
  ((id social-1)
   [float left]
   [margin-left (px 30)]
   [font-size (px 14)]
   [line-height (px 20)])
  ((id social-2)
   [float left]
   [margin-left (px 54)]
   [font-size (px 14)]
   [line-height (px 20)])
  ((id footer-contact)
   [position absolute]
   [right (px 70)]
   [top (px 54)]
   [width (px 400)]
   [text-align right])
  ((desc (id footer-contact) (tag p))
   [margin-top (px 13)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 14)]
   [line-height (px 20)]
   [color (rgb 170 180 190)])
  ((desc (id footer-contact) (tag span))
   [color (rgb 255 255 255)]))

(define-fonts p9610_v1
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

(define-browser p9610_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p9610_v1
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id header]
     ([div :num 5 :id nav]
      ([div :num 6 :id nav-item-1 :class (nav-item)] "ABOUT") " "
      ([div :num 7 :id nav-item-2 :class (nav-item)] "ARCHITECTS") " "
      ([div :num 8 :id nav-item-3 :class (nav-item)] "FAQ") " "
      ([div :num 9 :id nav-cta] "GET MY FLOORPLAN")))
    ([div :num 10 :id main]
     ([div :num 11 :id photo]) " "
     ([div :num 12 :id bio]
      ([h1 :num 13] "Ivan Postolov")
      ([p :num 14 :class (text)] "My career started in computer science, where I discovered and started tinkering with architectural software. I've been hooked ever since, and have become a freelance architectural designer.")
      ([h3 :num 15] "Architecture fun fact:")
      ([p :num 16 :class (fact)] "My favourite building is Burj Khalifa In Dubai, because of its unique build. The combination of steel, aluminium and glass is amazing for this wonderful tall building.")) " "
     ([div :num 17 :id divider]) " "
     ([div :num 18 :id btn-prev] "PREVIOUS") " "
     ([div :num 19 :id btn-next] "NEXT"))
    ([div :num 20 :id cta-band]
     ([div :num 21 :id cta-text] "Get your own"
      ([br :num 22]) "interactive floorplan:") " "
     ([div :num 23 :id cta-button] "GET MY FLOORPLAN"))
    ([div :num 24 :id footer]
     ([div :num 25 :id footer-social]
      ([div :num 26 :class (small-label)] "FIND US ON")
      ([div :num 27 :id social-links]
       ([div :num 28 :id social-1] "Facebook") " "
       ([div :num 29 :id social-2] "Instagram"))) " "
     ([div :num 30 :id footer-contact]
      ([div :num 31 :class (small-label)] "QUESTIONS OR COMMENTS?")
      ([p :num 32] "See our "
       ([span :num 33] "FAQ") " or email us at "
       ([span :num 34] "[EMAIL REDACTED]")))))))

(define-layout p9610_v1 (p9610_v1 p9610_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1026 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1026 :elt 3]
    ([BLOCK :x 0 :y 0 :w 1268 :h 80 :elt 4]
     ([BLOCK :x 722.2 :y 16 :w 475.8 :h 48 :elt 5]
      ([BLOCK :x 755.2 :y 16 :w 2987/60 :h 48 :elt 6]
       ([LINE]
        ([TEXT :x 755.2 :y 32 :w 2987/60 :h 16 :text "ABOUT"])))
      ([BLOCK :x 50279/60 :y 16 :w 2707/30 :h 48 :elt 7]
       ([LINE]
        ([TEXT :x 50279/60 :y 32 :w 2707/30 :h 16 :text "ARCHITECTS"])))
      ([BLOCK :x 57673/60 :y 16 :w 1727/60 :h 48 :elt 8]
       ([LINE]
        ([TEXT :x 57673/60 :y 32 :w 1727/60 :h 16 :text "FAQ"])))
      ([BLOCK :x 1019 :y 16 :w 179 :h 48 :elt 9]
       ([LINE]
        ([TEXT :x 62171/60 :y 32 :w 4339/30 :h 16 :text "GET MY FLOORPLAN"])))))
    ([BLOCK :x 164 :y 80 :w 940 :h 636 :elt 10]
     ([BLOCK :x 164 :y 140 :w 235 :h 132 :elt 11])
     ([BLOCK :x 459 :y 140 :w 645 :h 260 :elt 12]
      ([BLOCK :x 459 :y 140 :w 645 :h 48 :elt 13]
       ([LINE]
        ([TEXT :x 459 :y 135 :w 17291/60 :h 58 :text "Ivan Postolov"])))
      ([BLOCK :x 459 :y 222 :w 645 :h 72 :elt 14]
       ([LINE]
        ([TEXT :x 459 :y 224.5 :w 35813/60 :h 19 :text "My career started in computer science, where I discovered and started tinkering with " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 248.5 :w 11591/20 :h 19 :text "architectural software. I've been hooked ever since, and have become a freelance " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 272.5 :w 4697/30 :h 19 :text "architectural designer."])))
      ([BLOCK :x 459 :y 318 :w 645 :h 26 :elt 15]
       ([LINE]
        ([TEXT :x 459 :y 319.5 :w 2111/12 :h 23 :text "Architecture fun fact:"])))
      ([BLOCK :x 459 :y 352 :w 645 :h 48 :elt 16]
       ([LINE]
        ([TEXT :x 459 :y 354.5 :w 38321/60 :h 19 :text "My favourite building is Burj Khalifa In Dubai, because of its unique build. The combination " :br ]))
       ([LINE]
        ([TEXT :x 459 :y 378.5 :w 15077/30 :h 19 :text "of steel, aluminium and glass is amazing for this wonderful tall building."]))))
     ([BLOCK :x 164 :y 468 :w 940 :h 1 :elt 17])
     ([BLOCK :x 908 :y 499 :w 102 :h 36 :elt 18]
      ([LINE]
       ([TEXT :x 928 :y 510 :w 62 :h 14 :text "PREVIOUS"])))
     ([BLOCK :x 1030 :y 499 :w 74 :h 36 :elt 19]
      ([LINE]
       ([TEXT :x 1051 :y 510 :w 32 :h 14 :text "NEXT"]))))
    ([BLOCK :x 0 :y 716 :w 1268 :h 160 :elt 20]
     ([BLOCK :x 679 :y 772 :w 300 :h 48 :elt 21]
      ([LINE]
       ([TEXT :x 51769/60 :y 771 :w 697/6 :h 26 :text "Get your own"])
       ([INLINE :x 58739/60 :y 772 :w 1/60 :h 24 :elt 22]))
      ([LINE]
       ([TEXT :x 47821/60 :y 795 :w 10919/60 :h 26 :text "interactive floorplan:"])))
     ([BLOCK :x 1019 :y 772 :w 179 :h 48 :elt 23]
      ([LINE]
       ([TEXT :x 62171/60 :y 788 :w 4339/30 :h 16 :text "GET MY FLOORPLAN"]))))
    ([BLOCK :x 0 :y 876 :w 1268 :h 150 :elt 24]
     ([BLOCK :x 200 :y 928 :w 300 :h 47 :elt 25]
      ([BLOCK :x 200 :y 928 :w 300 :h 14 :elt 26]
       ([LINE]
        ([TEXT :x 200 :y 928 :w 208/3 :h 14 :text "FIND US ON"])))
      ([BLOCK :x 200 :y 955 :w 300 :h 20 :elt 27]
       ([BLOCK :x 230 :y 955 :w 922/15 :h 20 :elt 28]
        ([LINE]
         ([TEXT :x 230 :y 957 :w 922/15 :h 16 :text "Facebook"])))
       ([BLOCK :x 5182/15 :y 955 :w 1867/30 :h 20 :elt 29]
        ([LINE]
         ([TEXT :x 5182/15 :y 957 :w 1867/30 :h 16 :text "Instagram"])))))
     ([BLOCK :x 798 :y 930 :w 400 :h 47 :elt 30]
      ([BLOCK :x 798 :y 930 :w 400 :h 14 :elt 31]
       ([LINE]
        ([TEXT :x 1026 :y 930 :w 172 :h 14 :text "QUESTIONS OR COMMENTS?" :features exclusion-zone])))
      ([BLOCK :x 798 :y 957 :w 400 :h 20 :elt 32]
       ([LINE]
        ([TEXT :x 17893/20 :y 959 :w 52.9 :h 16 :text "See our "])
        ([INLINE :x 18951/20 :y 959 :w 28 :h 16 :elt 33]
         ([TEXT :x 18951/20 :y 959 :w 28 :h 16 :text "FAQ"]))
        ([TEXT :x 19511/20 :y 959 :w 5507/60 :h 16 :text " or email us at "])
        ([INLINE :x 3202/3 :y 959 :w 392/3 :h 16 :elt 34]
         ([TEXT :x 3202/3 :y 959 :w 392/3 :h 16 :text "[EMAIL REDACTED]"]))))))))))

(define-problem p9610_v1
  :title ""
  :url "file://<REPO>/data/pages/p9610_v1/p9610_v1.html"
  :sheets firefox p9610_v1
  :fonts p9610_v1
  :layouts p9610_v1
  :features css:position css:float css:font-size empty-text float:1 exclusion-zone)

