;; From file://<REPO>/data/pages/p584_v2/p584_v2.html

(define-stylesheet p584_v2
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 239 239 244)]
   [font-family "Arial, sans-serif"])
  ((id page)
   [width (px 414)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto]
   [padding-top (px 9)])
  ((class panel)
   [background-color (rgb 255 255 255)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 200 199 204)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 200 199 204)])
  ((class title)
   [padding-left (px 17)]
   [font-size (px 18)]
   [color (rgb 0 0 0)])
  ((class text)
   [padding-left (px 17)]
   [padding-right (px 17)]
   [font-size (px 13)]
   [line-height (px 18)]
   [color (rgb 109 109 114)])
  ((class row)
   [margin-left (px 15)]
   [margin-right (px 2)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 200 199 204)]
   [height (px 46)]
   [line-height (px 46)]
   [font-size (px 18)]
   [color (rgb 0 0 0)])
  ((class center-note)
   [text-align center]
   [font-size (px 13)]
   [color (rgb 0 0 0)])
  ((class info-row)
   [height (px 23)]
   [line-height (px 23)]
   [font-size (px 13)])
  ((class info-label)
   [float left]
   [width (px 159)]
   [text-align right]
   [color (rgb 142 142 147)])
  ((class info-value)
   [margin-left (px 176)]
   [color (rgb 0 0 0)])
  ((id description-title) :style
   [height (px 46)]
   [line-height (px 46)])
  ((id description-text) :style
   [margin-top (px 12)]
   [height (px 288)])
  ((id screenshot-strip) :style
   [position relative]
   [margin-top (px 20)]
   [height (px 103)])
  ((id screenshot-1) :style
   [position absolute]
   [left (px 20)]
   [top (px 0)]
   [width (px 182)]
   [height (px 103)]
   [background-color (rgb 0 0 255)])
  ((id screenshot-2) :style
   [position absolute]
   [left (px 212)]
   [top (px 0)]
   [width (px 182)]
   [height (px 103)]
   [background-color (rgb 0 0 255)])
  ((id see-larger) :style
   [margin-top (px 24)]
   [height (px 18)])
  ((id view-screenshots) :style
   [margin-top (px 28)])
  ((id ads-1) :style
   [height (px 48)]
   [line-height (px 32)])
  ((id whats-new-title) :style
   [height (px 45)]
   [line-height (px 46)])
  ((id whats-new-text) :style
   [height (px 36)]
   [padding-bottom (px 16)])
  ((id information-panel) :style
   [margin-top (px 9)])
  ((id information-title) :style
   [height (px 44)]
   [line-height (px 44)])
  ((id info-rows) :style
   [height (px 69)])
  ((id developer-website) :style
   [margin-top (px 12)])
  ((id links-panel) :style
   [margin-top (px 9)])
  ((id submit-tweak) :style
   [height (px 46)]
   [line-height (px 46)]
   [padding-left (px 17)]
   [font-size (px 18)])
  ((id terms) :style
   [height (px 32)]
   [line-height (px 32)])
  ((id ads-2) :style
   [height (px 30)]
   [line-height (px 30)]))

(define-fonts p584_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [18 "Arial, sans-serif" 400 normal 15.5 2.5 1.5 1.5 21]
  [13 "Arial, sans-serif" 400 normal 11 2 1 1 15])

(define-browser p584_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p584_v2
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id page]
     ([div :num 5 :id description-panel :class (panel)]
      ([div :num 6 :id description-title :class (title)] "Description")
      ([div :num 7 :id description-text :class (text)] " Compatible with iOS 8 and up."
       ([br :num 8])
       ([br :num 9]) " Boost a weak signal with one touch!"
       ([br :num 10]) " Your iPhone's signal can get gradually weaker as it sits idle and moves through buildings."
       ([br :num 11]) " This app resets your signal so that your iPhone will devote its resources to a new and stronger signal. It aims to give you the strongest possible voice/data signal at your current location."
       ([br :num 12])
       ([br :num 13]) " All with one touch!"
       ([br :num 14]) " Go for the best possible call quality and faster download times!"
       ([br :num 15]) " Save time re-starting your iPhone or fiddling with utilities."
       ([br :num 16]) " Boost a weak signal with one touch!"
       ([br :num 17]) " Top 5 on Blackberry and a great value! ")
      ([div :num 18 :id screenshot-strip]
       ([div :num 19 :id screenshot-1]) " "
       ([div :num 20 :id screenshot-2]))
      ([div :num 21 :id see-larger :class (text)] "See larger Screenshots below..")
      ([div :num 22 :id view-screenshots :class (row)] "View All Screenshots"))
     ([div :num 23 :id ads-1 :class (center-note)] "Advertisements")
     ([div :num 24 :id whats-new-panel :class (panel)]
      ([div :num 25 :id whats-new-title :class (title)] "What's New")
      ([div :num 26 :id whats-new-text :class (text)] " iOS 8.4 support"
       ([br :num 27]) " iPhone 6/6+ screen size support "))
     ([div :num 28 :id information-panel :class (panel)]
      ([div :num 29 :id information-title :class (title)] "Information")
      ([div :num 30 :id info-rows]
       ([div :num 31 :id info-row-1 :class (info-row)]
        ([span :num 32 :class (info-label)] "Updated")
        ([div :num 33 :class (info-value)] "November 11, 2015"))
       ([div :num 34 :id info-row-2 :class (info-row)]
        ([span :num 35 :class (info-label)] "License")
        ([div :num 36 :class (info-value)] "Commercial Package"))
       ([div :num 37 :id info-row-3 :class (info-row)]
        ([span :num 38 :class (info-label)] "Suggested Price")
        ([div :num 39 :class (info-value)] "$ 0.99")))
      ([div :num 40 :id developer-website :class (row)] "Developer Website")
      ([div :num 41 :id more-packages :class (row)] "More Packages from Developer"))
     ([div :num 42 :id links-panel :class (panel)]
      ([div :num 43 :id submit-tweak] "Submit Your Tweak or App")
      ([div :num 44 :id follow-twitter :class (row)] "Follow @BigBoss on Twitter"))
     ([div :num 45 :id terms :class (center-note)] "Terms and Conditions")
     ([div :num 46 :id ads-2 :class (center-note)] "Advertisements")))))

(define-layout p584_v2 (p584_v2 p584_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1140 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1140 :elt 3]
    ([BLOCK :x 427 :y 0 :w 414 :h 1140 :elt 4]
     ([BLOCK :x 427 :y 9 :w 414 :h 588 :elt 5]
      ([BLOCK :x 427 :y 10 :w 414 :h 46 :elt 6]
       ([LINE]
        ([TEXT :x 444 :y 22.5 :w 1351/15 :h 21 :text "Description"])))
      ([BLOCK :x 427 :y 68 :w 414 :h 288 :elt 7]
       ([LINE]
        ([TEXT :x 444 :y 69.5 :w 3513/20 :h 15 :text " Compatible with iOS 8 and up."])
        ([INLINE :x 12393/20 :y 68 :w 1/60 :h 18 :elt 8]))
       ([LINE]
        ([INLINE :x 444 :y 86 :w 1/60 :h 18 :elt 9]))
       ([LINE]
        ([TEXT :x 444 :y 105.5 :w 827/4 :h 15 :text " Boost a weak signal with one touch!"])
        ([INLINE :x 2603/4 :y 104 :w 1/60 :h 18 :elt 10]))
       ([LINE]
        ([TEXT :x 444 :y 123.5 :w 364.9 :h 15 :text " Your iPhone's signal can get gradually weaker as it sits idle and " :br ]))
       ([LINE]
        ([TEXT :x 444 :y 141.5 :w 1735/12 :h 15 :text "moves through buildings."])
        ([INLINE :x 7063/12 :y 140 :w 1/60 :h 18 :elt 11]))
       ([LINE]
        ([TEXT :x 444 :y 159.5 :w 21121/60 :h 15 :text " This app resets your signal so that your iPhone will devote its " :br ]))
       ([LINE]
        ([TEXT :x 444 :y 177.5 :w 5368/15 :h 15 :text "resources to a new and stronger signal. It aims to give you the " :br ]))
       ([LINE]
        ([TEXT :x 444 :y 195.5 :w 2069/6 :h 15 :text "strongest possible voice/data signal at your current location."])
        ([INLINE :x 4733/6 :y 194 :w 1/60 :h 18 :elt 12]))
       ([LINE]
        ([INLINE :x 444 :y 212 :w 1/60 :h 18 :elt 13]))
       ([LINE]
        ([TEXT :x 444 :y 231.5 :w 1583/15 :h 15 :text " All with one touch!"])
        ([INLINE :x 8243/15 :y 230 :w 1/60 :h 18 :elt 14]))
       ([LINE]
        ([TEXT :x 444 :y 249.5 :w 5411/15 :h 15 :text " Go for the best possible call quality and faster download times!"])
        ([INLINE :x 12071/15 :y 248 :w 1/60 :h 18 :elt 15]))
       ([LINE]
        ([TEXT :x 444 :y 267.5 :w 326.7 :h 15 :text " Save time re-starting your iPhone or fiddling with utilities."])
        ([INLINE :x 770.7 :y 266 :w 1/60 :h 18 :elt 16]))
       ([LINE]
        ([TEXT :x 444 :y 285.5 :w 827/4 :h 15 :text " Boost a weak signal with one touch!"])
        ([INLINE :x 2603/4 :y 284 :w 1/60 :h 18 :elt 17]))
       ([LINE]
        ([TEXT :x 444 :y 303.5 :w 13361/60 :h 15 :text " Top 5 on Blackberry and a great value! "])))
      ([BLOCK :x 427 :y 376 :w 414 :h 103 :elt 18]
       ([BLOCK :x 447 :y 376 :w 182 :h 103 :elt 19])
       ([BLOCK :x 639 :y 376 :w 182 :h 103 :elt 20]))
      ([BLOCK :x 427 :y 503 :w 414 :h 18 :elt 21]
       ([LINE]
        ([TEXT :x 444 :y 504.5 :w 180 :h 15 :text "See larger Screenshots below.."])))
      ([BLOCK :x 442 :y 549 :w 397 :h 47 :elt 22]
       ([LINE]
        ([TEXT :x 442 :y 562.5 :w 10127/60 :h 21 :text "View All Screenshots"]))))
     ([BLOCK :x 427 :y 597 :w 414 :h 48 :elt 23]
      ([LINE]
       ([TEXT :x 35351/60 :y 605.5 :w 5377/60 :h 15 :text "Advertisements"])))
     ([BLOCK :x 427 :y 645 :w 414 :h 99 :elt 24]
      ([BLOCK :x 427 :y 646 :w 414 :h 45 :elt 25]
       ([LINE]
        ([TEXT :x 444 :y 658.5 :w 1432/15 :h 21 :text "What's New"])))
      ([BLOCK :x 427 :y 691 :w 414 :h 52 :elt 26]
       ([LINE]
        ([TEXT :x 444 :y 692.5 :w 2711/30 :h 15 :text " iOS 8.4 support"])
        ([INLINE :x 16031/30 :y 691 :w 1/60 :h 18 :elt 27]))
       ([LINE]
        ([TEXT :x 444 :y 710.5 :w 1117/6 :h 15 :text " iPhone 6/6+ screen size support "]))))
     ([BLOCK :x 427 :y 753 :w 414 :h 221 :elt 28]
      ([BLOCK :x 427 :y 754 :w 414 :h 44 :elt 29]
       ([LINE]
        ([TEXT :x 444 :y 765.5 :w 1081/12 :h 21 :text "Information"])))
      ([BLOCK :x 427 :y 798 :w 414 :h 69 :elt 30]
       ([BLOCK :x 427 :y 798 :w 414 :h 23 :elt 31]
        ([BLOCK :x 427 :y 798 :w 159 :h 23 :elt 32]
         ([LINE]
          ([TEXT :x 3221/6 :y 802 :w 295/6 :h 15 :text "Updated"])))
        ([BLOCK :x 603 :y 798 :w 238 :h 23 :elt 33]
         ([LINE]
          ([TEXT :x 603 :y 802 :w 1699/15 :h 15 :text "November 11, 2015"]))))
       ([BLOCK :x 427 :y 821 :w 414 :h 23 :elt 34]
        ([BLOCK :x 427 :y 821 :w 159 :h 23 :elt 35]
         ([LINE]
          ([TEXT :x 32471/60 :y 825 :w 2689/60 :h 15 :text "License"])))
        ([BLOCK :x 603 :y 821 :w 238 :h 23 :elt 36]
         ([LINE]
          ([TEXT :x 603 :y 825 :w 3707/30 :h 15 :text "Commercial Package"]))))
       ([BLOCK :x 427 :y 844 :w 414 :h 23 :elt 37]
        ([BLOCK :x 427 :y 844 :w 159 :h 23 :elt 38]
         ([LINE]
          ([TEXT :x 5887/12 :y 848 :w 1145/12 :h 15 :text "Suggested Price"])))
        ([BLOCK :x 603 :y 844 :w 238 :h 23 :elt 39]
         ([LINE]
          ([TEXT :x 603 :y 848 :w 217/6 :h 15 :text "$ 0.99"])))))
      ([BLOCK :x 442 :y 879 :w 397 :h 47 :elt 40]
       ([LINE]
        ([TEXT :x 442 :y 892.5 :w 151.8 :h 21 :text "Developer Website"])))
      ([BLOCK :x 442 :y 926 :w 397 :h 47 :elt 41]
       ([LINE]
        ([TEXT :x 442 :y 939.5 :w 253.2 :h 21 :text "More Packages from Developer"]))))
     ([BLOCK :x 427 :y 983 :w 414 :h 95 :elt 42]
      ([BLOCK :x 427 :y 984 :w 414 :h 46 :elt 43]
       ([LINE]
        ([TEXT :x 444 :y 996.5 :w 212.5 :h 21 :text "Submit Your Tweak or App"])))
      ([BLOCK :x 442 :y 1030 :w 397 :h 47 :elt 44]
       ([LINE]
        ([TEXT :x 442 :y 1043.5 :w 13463/60 :h 21 :text "Follow @BigBoss on Twitter"]))))
     ([BLOCK :x 427 :y 1078 :w 414 :h 32 :elt 45]
      ([LINE]
       ([TEXT :x 34267/60 :y 1086.5 :w 3773/30 :h 15 :text "Terms and Conditions"])))
     ([BLOCK :x 427 :y 1110 :w 414 :h 30 :elt 46]
      ([LINE]
       ([TEXT :x 35351/60 :y 1117.5 :w 5377/60 :h 15 :text "Advertisements"]))))))))

(define-problem p584_v2
  :title ""
  :url "file://<REPO>/data/pages/p584_v2/p584_v2.html"
  :sheets firefox p584_v2
  :fonts p584_v2
  :layouts p584_v2
  :features css:font-size css:float empty-text float:2 css:position)

