;; From file://<REPO>/data/pages/p4518_v2/p4518_v2.html

(define-stylesheet p4518_v2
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
   [background-color (rgb 255 255 255)])
  ((id hero)
   [background-color (rgb 17 17 17)]
   [height (px 612)]
   [position relative])
  ((id header)
   [position absolute]
   [left (px 48)]
   [top (px 0)]
   [width (px 1184)]
   [height (px 61)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 85 85 85)])
  ((id site-title)
   [position absolute]
   [left (px 0)]
   [top (px 14)]
   [font-family "Georgia, serif"]
   [font-size (px 24)]
   [line-height (px 32)]
   [color (rgb 255 255 255)])
  ((id nav)
   [position absolute]
   [right (px 0)]
   [top (px 22)]
   [height (px 20)])
  ((class nav-item)
   [display inline-block]
   [margin-left (px 33)]
   [font-size (px 15)]
   [line-height (px 20)]
   #;[letter-spacing (px 1)]
   [color (rgb 255 255 255)])
  ((id nav-item-1)
   [font-weight bold]
   [margin-left (px 0)])
  ((id hero-content)
   [position absolute]
   [left (px 242)]
   [top (px 262)]
   [width (px 800)])
  ((id hero-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-family "Georgia, serif"]
   [font-weight normal]
   [font-size (px 64)]
   [line-height (px 76)]
   [color (rgb 255 255 255)])
  ((id hero-address)
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 22)]
   [line-height (px 33)]
   [color (rgb 255 255 255)])
  ((id welcome)
   [padding-top (px 56)]
   [padding-right (px 0)]
   [padding-bottom (px 104)]
   [padding-left (px 0)]
   [text-align center])
  ((id welcome-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 26)]
   [margin-left (px 0)]
   [font-size (px 22)]
   [line-height (px 30)]
   [font-weight normal]
   [color (rgb 27 27 27)])
  ((id welcome-text)
   [width (px 720)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto]
   [font-size (px 16)]
   [line-height (px 24)]
   [color (rgb 85 85 85)])
  ((desc (id welcome-text) (tag p))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 24)]
   [margin-left (px 0)])
  ((id footer)
   [background-color (rgb 0 0 0)]
   [height (px 182)]
   [padding-top (px 0)]
   [text-align center]
   [position relative])
  ((id copyright)
   [position absolute]
   [left (px 0)]
   [top (px 56)]
   [width (% 100)]
   [font-size (px 14)]
   [line-height (px 20)]
   [color (rgb 170 170 170)])
  ((id footer-rule)
   [position absolute]
   [left (px 615)]
   [top (px 101)]
   [width (px 50)]
   [height (px 1)]
   [background-color (rgb 51 51 51)]))

(define-fonts p4518_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [24 "Georgia, serif" 400 normal 21 3 5 5 34]
  [15 "Arial, sans-serif" 700 normal 12.5 2.5 1.5 1.5 18]
  [15 "Arial, sans-serif" 400 normal 12.5 2.5 1.5 1.5 18]
  [64 "Georgia, serif" 400 normal 57 7 12 12 88]
  [22 "Arial, sans-serif" 400 normal 18.5 3.5 1.5 1.5 25]
  [16 "Arial, sans-serif" 700 normal 13.5 2.5 1.5 1.5 19]
  [16 "Arial, sans-serif" 700 italic 13.5 2.5 1.5 1.5 19]
  [14 "Arial, sans-serif" 400 normal 12 2 1 1 16])

(define-browser p4518_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p4518_v2
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id hero]
     ([div :num 5 :id header]
      ([div :num 6 :id site-title] "At Tyland Baptist Church...YOU are loved!") " "
      ([div :num 7 :id nav]
       ([div :num 8 :id nav-item-1 :class (nav-item)] "HOME")
       ([div :num 9 :id nav-item-2 :class (nav-item)] "ABOUT US")
       ([div :num 10 :id nav-item-3 :class (nav-item)] "SERMONS")
       ([div :num 11 :id nav-item-4 :class (nav-item)] "SUPPORT TBC"))) " "
     ([div :num 12 :id hero-content]
      ([h1 :num 13 :id hero-title] "Tyland Baptist Church")
      ([p :num 14 :id hero-address] "2818 Silver Creek Dr."
       ([br :num 15]) "Tyler, Texas 75702"
       ([br :num 16])
       ([br :num 17]) "[PHONE REDACTED]")))
    ([div :num 18 :id welcome]
     ([h2 :num 19 :id welcome-title] "Welcome!")
     ([div :num 20 :id welcome-text]
      ([p :num 21] "At Tyland Baptist Church, our mission is simple: \"To know the Lord Jesus Christ, and to make Him known.\" Both are lifelong pursuits, and we'd love to have you join us...no matter where you are along either journeys.")
      ([p :num 22]
       ([b :num 23] "\"At Tyland Baptist Church... "
        ([i :num 24] "YOU") " are "
        ([u :num 25] "Loved ") "!\""))
      ([p :num 26] "We invite you to join us anytime during "
       ([b :num 27] "our weekly worship schedule:"))
      ([p :num 28]
       ([b :num 29]
        ([u :num 30] "Sundays"))
       ([br :num 31]) "9:25 a.m. -- Prayer Meeting"
       ([br :num 32]) "9:40 a.m. -- Sunday School"
       ([br :num 33]) "10:40 a.m. -- Worship Service"
       ([br :num 34]) "6:00 p.m. -- Worship Service")
      ([p :num 35]
       ([b :num 36]
        ([u :num 37] "Wednesdays"))
       ([br :num 38]) "6:30 p.m. -- Prayer Meeting and Study")))
    ([div :num 39 :id footer]
     ([div :num 40 :id copyright] "Copyright © 2023 Tyland Baptist Church - All Rights Reserved.") " "
     ([div :num 41 :id footer-rule])))))

(define-layout p4518_v2 (p4518_v2 p4518_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1418 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1418 :elt 3]
    ([BLOCK :x 0 :y 0 :w 1268 :h 612 :elt 4]
     ([BLOCK :x 48 :y 0 :w 1184 :h 62 :elt 5]
      ([BLOCK :x 48 :y 14 :w 472.6 :h 32 :elt 6]
       ([LINE]
        ([TEXT :x 48 :y 13 :w 472.6 :h 34 :text "At Tyland Baptist Church...YOU are loved!"])))
      ([BLOCK :x 799.1 :y 22 :w 432.9 :h 20 :elt 7]
       ([LINE]
        ([INLINE :x 799.1 :y 22 :w 49 :h 20 :elt 8]
         ([LINE]
          ([TEXT :x 799.1 :y 23 :w 49 :h 18 :text "HOME"])))
        ([INLINE :x 881.1 :y 22 :w 254/3 :h 20 :elt 9]
         ([LINE]
          ([TEXT :x 881.1 :y 23 :w 254/3 :h 18 :text "ABOUT US"])))
        ([INLINE :x 29963/30 :y 22 :w 497/6 :h 20 :elt 10]
         ([LINE]
          ([TEXT :x 29963/30 :y 23 :w 497/6 :h 18 :text "SERMONS"])))
        ([INLINE :x 1114.6 :y 22 :w 117.4 :h 20 :elt 11]
         ([LINE]
          ([TEXT :x 1114.6 :y 23 :w 117.4 :h 18 :text "SUPPORT TBC"]))))))
     ([BLOCK :x 242 :y 262 :w 800 :h 216 :elt 12]
      ([BLOCK :x 242 :y 262 :w 800 :h 76 :elt 13]
       ([LINE]
        ([TEXT :x 242 :y 256 :w 13591/20 :h 88 :text "Tyland Baptist Church"])))
      ([BLOCK :x 242 :y 346 :w 800 :h 132 :elt 14]
       ([LINE]
        ([TEXT :x 242 :y 350 :w 2509/12 :h 25 :text "2818 Silver Creek Dr."])
        ([INLINE :x 5413/12 :y 346 :w 1/60 :h 33 :elt 15]))
       ([LINE]
        ([TEXT :x 242 :y 383 :w 5503/30 :h 25 :text "Tyler, Texas 75702"])
        ([INLINE :x 12763/30 :y 379 :w 1/60 :h 33 :elt 16]))
       ([LINE]
        ([INLINE :x 242 :y 412 :w 1/60 :h 33 :elt 17]))
       ([LINE]
        ([TEXT :x 242 :y 449 :w 3263/15 :h 25 :text "[PHONE REDACTED]"])))))
    ([BLOCK :x 0 :y 612 :w 1268 :h 624 :elt 18]
     ([BLOCK :x 0 :y 668 :w 1268 :h 30 :elt 19]
      ([LINE]
       ([TEXT :x 585.3 :y 670.5 :w 97.4 :h 25 :text "Welcome!"])))
     ([BLOCK :x 274 :y 724 :w 720 :h 384 :elt 20]
      ([BLOCK :x 274 :y 724 :w 720 :h 72 :elt 21]
       ([LINE]
        ([TEXT :x 1727/6 :y 726.5 :w 41539/60 :h 19 :text "At Tyland Baptist Church, our mission is simple: \"To know the Lord Jesus Christ, and to make Him " :br ]))
       ([LINE]
        ([TEXT :x 16693/60 :y 750.5 :w 14231/20 :h 19 :text "known.\" Both are lifelong pursuits, and we'd love to have you join us...no matter where you are along " :br ]))
       ([LINE]
        ([TEXT :x 34757/60 :y 774.5 :w 1313/12 :h 19 :text "either journeys."])))
      ([BLOCK :x 274 :y 820 :w 720 :h 24 :elt 22]
       ([LINE]
        ([INLINE :x 6898/15 :y 822.5 :w 5224/15 :h 19 :elt 23]
         ([TEXT :x 6898/15 :y 822.5 :w 216.2 :h 19 :text "\"At Tyland Baptist Church... "])
         ([INLINE :x 10141/15 :y 822.5 :w 104/3 :h 19 :elt 24]
          ([TEXT :x 10141/15 :y 822.5 :w 104/3 :h 19 :text "YOU"]))
         ([TEXT :x 10661/15 :y 822.5 :w 494/15 :h 19 :text " are "])
         ([INLINE :x 2231/3 :y 822.5 :w 1031/20 :h 19 :elt 25]
          ([TEXT :x 2231/3 :y 822.5 :w 1031/20 :h 19 :text "Loved "]))
         ([TEXT :x 47713/60 :y 822.5 :w 155/12 :h 19 :text "!\""]))))
      ([BLOCK :x 274 :y 868 :w 720 :h 24 :elt 26]
       ([LINE]
        ([TEXT :x 22867/60 :y 870.5 :w 4172/15 :h 19 :text "We invite you to join us anytime during "])
        ([INLINE :x 2637/4 :y 870.5 :w 6829/30 :h 19 :elt 27]
         ([TEXT :x 2637/4 :y 870.5 :w 6829/30 :h 19 :text "our weekly worship schedule:"]))))
      ([BLOCK :x 274 :y 916 :w 720 :h 120 :elt 28]
       ([LINE]
        ([INLINE :x 12013/20 :y 918.5 :w 200/3 :h 19 :elt 29]
         ([INLINE :x 12013/20 :y 918.5 :w 200/3 :h 19 :elt 30]
          ([TEXT :x 12013/20 :y 918.5 :w 200/3 :h 19 :text "Sundays"])))
        ([INLINE :x 40039/60 :y 916 :w 1/60 :h 24 :elt 31]))
       ([LINE]
        ([TEXT :x 6439/12 :y 942.5 :w 11689/60 :h 19 :text "9:25 a.m. -- Prayer Meeting"])
        ([INLINE :x 731.4 :y 940 :w 1/60 :h 24 :elt 32]))
       ([LINE]
        ([TEXT :x 32221/60 :y 966.5 :w 2909/15 :h 19 :text "9:40 a.m. -- Sunday School"])
        ([INLINE :x 14619/20 :y 964 :w 1/60 :h 24 :elt 33]))
       ([LINE]
        ([TEXT :x 31697/60 :y 990.5 :w 211.4 :h 19 :text "10:40 a.m. -- Worship Service"])
        ([INLINE :x 44381/60 :y 988 :w 1/60 :h 24 :elt 34]))
       ([LINE]
        ([TEXT :x 2131/4 :y 1014.5 :w 202.5 :h 19 :text "6:00 p.m. -- Worship Service"])))
      ([BLOCK :x 274 :y 1060 :w 720 :h 48 :elt 35]
       ([LINE]
        ([INLINE :x 17557/30 :y 1062.5 :w 5851/60 :h 19 :elt 36]
         ([INLINE :x 17557/30 :y 1062.5 :w 5851/60 :h 19 :elt 37]
          ([TEXT :x 17557/30 :y 1062.5 :w 5851/60 :h 19 :text "Wednesdays"])))
        ([INLINE :x 2731/4 :y 1060 :w 1/60 :h 24 :elt 38]))
       ([LINE]
        ([TEXT :x 1495/3 :y 1086.5 :w 814/3 :h 19 :text "6:30 p.m. -- Prayer Meeting and Study"])))))
    ([BLOCK :x 0 :y 1236 :w 1268 :h 182 :elt 39]
     ([BLOCK :x 0 :y 1292 :w 1268 :h 20 :elt 40]
      ([LINE]
       ([TEXT :x 439.4 :y 1294 :w 389.2 :h 16 :text "Copyright © 2023 Tyland Baptist Church - All Rights Reserved."])))
     ([BLOCK :x 615 :y 1337 :w 50 :h 1 :elt 41]))))))

(define-problem p4518_v2
  :title ""
  :url "file://<REPO>/data/pages/p4518_v2/p4518_v2.html"
  :sheets firefox p4518_v2
  :fonts p4518_v2
  :layouts p4518_v2
  :features css:position css:font-size empty-text display:inline-block float:0)

