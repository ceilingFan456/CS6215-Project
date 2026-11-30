;; From file://<REPO>/data/pages/p4518_v1/p4518_v1.html

(define-stylesheet p4518_v1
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
   [background-color (rgb 0 0 0)])
  ((id page)
   [width (px 1280)])
  ((id hero)
   [background-color (rgb 18 18 18)]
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
  ((id logo)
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
   [top (px 260)]
   [width (px 800)])
  ((id hero-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-family "Georgia, serif"]
   [font-weight normal]
   [font-size (px 68)]
   [line-height (px 80)]
   [color (rgb 255 255 255)])
  ((id hero-address)
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 23)]
   [line-height (px 33)]
   [color (rgb 255 255 255)])
  ((id main)
   [background-color (rgb 255 255 255)]
   [height (px 596)]
   [position relative])
  ((id welcome)
   [position absolute]
   [left (px 280)]
   [top (px 52)]
   [width (px 720)]
   [text-align center]
   [color (rgb 85 85 85)]
   [font-size (px 16)]
   [line-height (px 24)])
  ((desc (id welcome) (tag h2))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 26)]
   [margin-left (px 0)]
   [font-size (px 22)]
   [line-height (px 34)]
   [font-weight normal]
   [color (rgb 27 27 27)])
  ((desc (id welcome) (tag p))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 24)]
   [margin-left (px 0)])
  ((id footer)
   [background-color (rgb 0 0 0)]
   [height (px 182)]
   [position relative])
  ((id copyright)
   [position absolute]
   [left (px 0)]
   [top (px 56)]
   [width (px 1280)]
   [text-align center]
   [color (rgb 170 170 170)]
   [font-size (px 14)]
   [line-height (px 20)])
  ((id footer-rule)
   [position absolute]
   [left (px 615)]
   [top (px 101)]
   [width (px 50)]
   [height (px 1)]
   [background-color (rgb 51 51 51)]))

(define-fonts p4518_v1
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [24 "Georgia, serif" 400 normal 21 3 5 5 34]
  [15 "Arial, sans-serif" 700 normal 12.5 2.5 1.5 1.5 18]
  [15 "Arial, sans-serif" 400 normal 12.5 2.5 1.5 1.5 18]
  [68 "Georgia, serif" 400 normal 60.5 7.5 12.5 12.5 93]
  [23 "Arial, sans-serif" 400 normal 19.5 3.5 1.5 1.5 26]
  [22 "Arial, sans-serif" 400 normal 18.5 3.5 1.5 1.5 25]
  [16 "Arial, sans-serif" 700 normal 13.5 2.5 1.5 1.5 19]
  [16 "Arial, sans-serif" 700 italic 13.5 2.5 1.5 1.5 19]
  [14 "Arial, sans-serif" 400 normal 12 2 1 1 16])

(define-browser p4518_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p4518_v1
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id page]
     ([div :num 5 :id hero]
      ([div :num 6 :id header]
       ([div :num 7 :id logo] "At Tyland Baptist Church...YOU are loved!") " "
       ([div :num 8 :id nav]
        ([span :num 9 :id nav-item-1 :class (nav-item)] "HOME")
        ([span :num 10 :id nav-item-2 :class (nav-item)] "ABOUT US")
        ([span :num 11 :id nav-item-3 :class (nav-item)] "SERMONS")
        ([span :num 12 :id nav-item-4 :class (nav-item)] "SUPPORT TBC"))) " "
      ([div :num 13 :id hero-content]
       ([h1 :num 14 :id hero-title] "Tyland Baptist Church")
       ([p :num 15 :id hero-address] "2818 Silver Creek Dr."
        ([br :num 16]) "Tyler, Texas 75702"
        ([br :num 17])
        ([br :num 18]) "[PHONE REDACTED]")))
     ([div :num 19 :id main]
      ([div :num 20 :id welcome]
       ([h2 :num 21] "Welcome!")
       ([p :num 22] "At Tyland Baptist Church, our mission is simple: \"To know the Lord Jesus Christ, and to make Him known.\" Both are lifelong pursuits, and we'd love to have you join us...no matter where you are along either journeys.")
       ([p :num 23]
        ([b :num 24] "\"At Tyland Baptist Church... "
         ([i :num 25] "YOU") " are "
         ([u :num 26] "Loved ") "!\""))
       ([p :num 27] "We invite you to join us anytime during "
        ([b :num 28] "our weekly worship schedule:"))
       ([p :num 29]
        ([b :num 30]
         ([u :num 31] "Sundays"))
        ([br :num 32]) "9:25 a.m. -- Prayer Meeting"
        ([br :num 33]) "9:40 a.m. -- Sunday School"
        ([br :num 34]) "10:40 a.m. -- Worship Service"
        ([br :num 35]) "6:00 p.m. -- Worship Service")
       ([p :num 36]
        ([b :num 37]
         ([u :num 38] "Wednesdays"))
        ([br :num 39]) "6:30 p.m. -- Prayer Meeting and Study")))
     ([div :num 40 :id footer]
      ([div :num 41 :id copyright] "Copyright © 2023 Tyland Baptist Church - All Rights Reserved.") " "
      ([div :num 42 :id footer-rule]))))))

(define-layout p4518_v1 (p4518_v1 p4518_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1390 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1390 :elt 3]
    ([BLOCK :x 0 :y 0 :w 1280 :h 1390 :elt 4]
     ([BLOCK :x 0 :y 0 :w 1280 :h 612 :elt 5]
      ([BLOCK :x 48 :y 0 :w 1184 :h 62 :elt 6]
       ([BLOCK :x 48 :y 14 :w 472.6 :h 32 :elt 7]
        ([LINE]
         ([TEXT :x 48 :y 13 :w 472.6 :h 34 :text "At Tyland Baptist Church...YOU are loved!"])))
       ([BLOCK :x 799.1 :y 22 :w 432.9 :h 20 :elt 8]
        ([LINE]
         ([INLINE :x 799.1 :y 22 :w 49 :h 20 :elt 9]
          ([LINE]
           ([TEXT :x 799.1 :y 23 :w 49 :h 18 :text "HOME"])))
         ([INLINE :x 881.1 :y 22 :w 254/3 :h 20 :elt 10]
          ([LINE]
           ([TEXT :x 881.1 :y 23 :w 254/3 :h 18 :text "ABOUT US"])))
         ([INLINE :x 29963/30 :y 22 :w 497/6 :h 20 :elt 11]
          ([LINE]
           ([TEXT :x 29963/30 :y 23 :w 497/6 :h 18 :text "SERMONS"])))
         ([INLINE :x 1114.6 :y 22 :w 117.4 :h 20 :elt 12]
          ([LINE]
           ([TEXT :x 1114.6 :y 23 :w 117.4 :h 18 :text "SUPPORT TBC"]))))))
      ([BLOCK :x 242 :y 260 :w 800 :h 220 :elt 13]
       ([BLOCK :x 242 :y 260 :w 800 :h 80 :elt 14]
        ([LINE]
         ([TEXT :x 242 :y 253.5 :w 21661/30 :h 93 :text "Tyland Baptist Church"])))
       ([BLOCK :x 242 :y 348 :w 800 :h 132 :elt 15]
        ([LINE]
         ([TEXT :x 242 :y 351.5 :w 3278/15 :h 26 :text "2818 Silver Creek Dr."])
         ([INLINE :x 6908/15 :y 348 :w 1/60 :h 33 :elt 16]))
        ([LINE]
         ([TEXT :x 242 :y 384.5 :w 191.7 :h 26 :text "Tyler, Texas 75702"])
         ([INLINE :x 433.7 :y 381 :w 1/60 :h 33 :elt 17]))
        ([LINE]
         ([INLINE :x 242 :y 414 :w 1/60 :h 33 :elt 18]))
        ([LINE]
         ([TEXT :x 242 :y 450.5 :w 4549/20 :h 26 :text "[PHONE REDACTED]"])))))
     ([BLOCK :x 0 :y 612 :w 1280 :h 596 :elt 19]
      ([BLOCK :x 280 :y 664 :w 720 :h 468 :elt 20]
       ([BLOCK :x 280 :y 664 :w 720 :h 34 :elt 21]
        ([LINE]
         ([TEXT :x 591.3 :y 668.5 :w 97.4 :h 25 :text "Welcome!"])))
       ([BLOCK :x 280 :y 724 :w 720 :h 72 :elt 22]
        ([LINE]
         ([TEXT :x 1763/6 :y 726.5 :w 41539/60 :h 19 :text "At Tyland Baptist Church, our mission is simple: \"To know the Lord Jesus Christ, and to make Him " :br ]))
        ([LINE]
         ([TEXT :x 17053/60 :y 750.5 :w 14231/20 :h 19 :text "known.\" Both are lifelong pursuits, and we'd love to have you join us...no matter where you are along " :br ]))
        ([LINE]
         ([TEXT :x 35117/60 :y 774.5 :w 1313/12 :h 19 :text "either journeys."])))
       ([BLOCK :x 280 :y 820 :w 720 :h 24 :elt 23]
        ([LINE]
         ([INLINE :x 6988/15 :y 822.5 :w 5224/15 :h 19 :elt 24]
          ([TEXT :x 6988/15 :y 822.5 :w 216.2 :h 19 :text "\"At Tyland Baptist Church... "])
          ([INLINE :x 10231/15 :y 822.5 :w 104/3 :h 19 :elt 25]
           ([TEXT :x 10231/15 :y 822.5 :w 104/3 :h 19 :text "YOU"]))
          ([TEXT :x 10751/15 :y 822.5 :w 494/15 :h 19 :text " are "])
          ([INLINE :x 2249/3 :y 822.5 :w 1031/20 :h 19 :elt 26]
           ([TEXT :x 2249/3 :y 822.5 :w 1031/20 :h 19 :text "Loved "]))
          ([TEXT :x 48073/60 :y 822.5 :w 155/12 :h 19 :text "!\""]))))
       ([BLOCK :x 280 :y 868 :w 720 :h 24 :elt 27]
        ([LINE]
         ([TEXT :x 23227/60 :y 870.5 :w 4172/15 :h 19 :text "We invite you to join us anytime during "])
         ([INLINE :x 2661/4 :y 870.5 :w 6829/30 :h 19 :elt 28]
          ([TEXT :x 2661/4 :y 870.5 :w 6829/30 :h 19 :text "our weekly worship schedule:"]))))
       ([BLOCK :x 280 :y 916 :w 720 :h 120 :elt 29]
        ([LINE]
         ([INLINE :x 12133/20 :y 918.5 :w 200/3 :h 19 :elt 30]
          ([INLINE :x 12133/20 :y 918.5 :w 200/3 :h 19 :elt 31]
           ([TEXT :x 12133/20 :y 918.5 :w 200/3 :h 19 :text "Sundays"])))
         ([INLINE :x 40399/60 :y 916 :w 1/60 :h 24 :elt 32]))
        ([LINE]
         ([TEXT :x 6511/12 :y 942.5 :w 11689/60 :h 19 :text "9:25 a.m. -- Prayer Meeting"])
         ([INLINE :x 737.4 :y 940 :w 1/60 :h 24 :elt 33]))
        ([LINE]
         ([TEXT :x 32581/60 :y 966.5 :w 2909/15 :h 19 :text "9:40 a.m. -- Sunday School"])
         ([INLINE :x 14739/20 :y 964 :w 1/60 :h 24 :elt 34]))
        ([LINE]
         ([TEXT :x 32057/60 :y 990.5 :w 211.4 :h 19 :text "10:40 a.m. -- Worship Service"])
         ([INLINE :x 44741/60 :y 988 :w 1/60 :h 24 :elt 35]))
        ([LINE]
         ([TEXT :x 2155/4 :y 1014.5 :w 202.5 :h 19 :text "6:00 p.m. -- Worship Service"])))
       ([BLOCK :x 280 :y 1060 :w 720 :h 48 :elt 36]
        ([LINE]
         ([INLINE :x 17737/30 :y 1062.5 :w 5851/60 :h 19 :elt 37]
          ([INLINE :x 17737/30 :y 1062.5 :w 5851/60 :h 19 :elt 38]
           ([TEXT :x 17737/30 :y 1062.5 :w 5851/60 :h 19 :text "Wednesdays"])))
         ([INLINE :x 2755/4 :y 1060 :w 1/60 :h 24 :elt 39]))
        ([LINE]
         ([TEXT :x 1513/3 :y 1086.5 :w 814/3 :h 19 :text "6:30 p.m. -- Prayer Meeting and Study"])))))
     ([BLOCK :x 0 :y 1208 :w 1280 :h 182 :elt 40]
      ([BLOCK :x 0 :y 1264 :w 1280 :h 20 :elt 41]
       ([LINE]
        ([TEXT :x 445.4 :y 1266 :w 389.2 :h 16 :text "Copyright © 2023 Tyland Baptist Church - All Rights Reserved."])))
      ([BLOCK :x 615 :y 1309 :w 50 :h 1 :elt 42])))))))

(define-problem p4518_v1
  :title ""
  :url "file://<REPO>/data/pages/p4518_v1/p4518_v1.html"
  :sheets firefox p4518_v1
  :fonts p4518_v1
  :layouts p4518_v1
  :features css:position css:font-size empty-text display:inline-block float:0)

