;; From file://<REPO>/data/pages/p10582_v2/p10582_v2.html

(define-stylesheet p10582_v2
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 246 246 246)]
   [font-family "Arial, sans-serif"]
   [color (rgb 17 17 17)])
  ((id page)
   [width (px 1080)]
   [margin-top (px 25)]
   [margin-right auto]
   [margin-bottom (px 25)]
   [margin-left auto]
   [background-color (rgb 255 255 255)])
  ((id header)
   [height (px 138)]
   [position relative])
  ((id logo)
   [position absolute]
   [left (px 25)]
   [top (px 33)]
   [width (px 128)]
   [height (px 72)]
   [background-color (rgb 0 0 255)])
  ((id site-title)
   [position absolute]
   [left (px 174)]
   [top (px 49)]
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 32)]
   [line-height (px 40)]
   [font-weight bold]
   #;[letter-spacing (px 1)])
  ((id nav)
   [height (px 45)]
   [background-color (rgb 42 42 42)]
   [border-bottom-width (px 5)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 255 140 0)]
   [position relative])
  ((class nav-item)
   [float left]
   [height (px 45)]
   [line-height (px 45)]
   [padding-top (px 0)]
   [padding-right (px 15)]
   [padding-bottom (px 0)]
   [padding-left (px 15)]
   [color (rgb 255 255 255)]
   [font-size (px 14)]
   [font-weight bold]
   [border-right-width (px 1)]
   [border-right-style solid]
   #;[border-right-color (rgb 60 60 60)])
  ((id nav-item-4)
   [border-right-width (px 0)]
   [border-right-style none]
   #;[border-right-color currentcolor])
  ((id search)
   [position absolute]
   [left (px 802)]
   [top (px 8)]
   [width (px 270)]
   [height (px 28)])
  ((id search-field)
   [float left]
   [width (px 237)]
   [height (px 28)]
   [line-height (px 28)]
   [padding-left (px 4)]
   [background-color (rgb 244 244 244)]
   [color (rgb 119 119 119)]
   [font-size (px 14)])
  ((id search-button)
   [float left]
   [width (px 29)]
   [height (px 28)]
   [background-color (rgb 255 140 0)])
  ((id content)
   [padding-top (px 0)]
   [padding-right (px 25)]
   [padding-bottom (px 0)]
   [padding-left (px 25)])
  ((id main)
   [float left]
   [width (px 678)]
   [padding-top (px 25)])
  ((id archive-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 28)]
   [line-height (px 34)]
   [font-weight bold]
   [padding-bottom (px 22)]
   [border-bottom-width (px 5)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 42 42 42)])
  ((id post-1)
   [margin-top (px 30)]
   [background-color (rgb 244 244 244)]
   [padding-top (px 0)]
   [padding-right (px 8)]
   [padding-bottom (px 20)]
   [padding-left (px 8)]
   [border-bottom-width (px 5)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 42 42 42)])
  ((id post-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 34)]
   [line-height (px 40)]
   [font-weight bold])
  ((id post-date)
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 13)]
   [line-height (px 16)]
   [color (rgb 102 102 102)])
  ((id post-text)
   [margin-top (px 13)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 14)]
   [line-height (px 22)])
  ((id post-more)
   [margin-top (px 12)]
   [height (px 55)])
  ((id read-more)
   [float right]
   [margin-right (px -8)]
   [width (px 124)]
   [height (px 55)]
   [background-color (rgb 42 42 42)]
   [color (rgb 255 255 255)]
   [font-size (px 14)]
   [font-weight bold]
   [text-align center])
  ((desc (id read-more) (tag span))
   [display block]
   [padding-top (px 28)]
   [line-height (px 20)])
  ((id sidebar)
   [float right]
   [width (px 326)]
   [padding-top (px 25)]
   [padding-bottom (px 45)])
  ((class widget-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 16)]
   [line-height (px 18)]
   [font-weight bold]
   [padding-bottom (px 8)]
   [border-bottom-width (px 3)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 255 140 0)])
  ((class widget)
   [margin-top (px 26)])
  ((id widget-upcoming)
   [margin-top (px 0)])
  ((id upcoming-image)
   [margin-top (px 20)]
   [width (px 326)]
   [height (px 91)]
   [background-color (rgb 0 0 255)])
  ((id upcoming-captions)
   [height (px 22)])
  ((class caption)
   [float left]
   [width (% 50)]
   [text-align center]
   [font-size (px 14)]
   [line-height (px 22)])
  ((class list)
   [margin-top (px 14)])
  ((class list-item)
   [height (px 32)]
   [line-height (px 32)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 238 238 238)]
   [font-size (px 14)])
  ((id footer)
   [clear both]
   [border-top-width (px 3)]
   [border-top-style solid]
   #;[border-top-color (rgb 136 136 136)]
   [background-color (rgb 42 42 42)]
   [height (px 39)]
   [line-height (px 39)]
   [text-align right]
   [padding-right (px 25)]
   [color (rgb 255 255 255)]
   [font-size (px 12)])
  ((id clear)
   [clear both]
   [height (px 0)]))

(define-fonts p10582_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [32 "Arial, sans-serif" 700 normal 27 5 2 2 36]
  [14 "Arial, sans-serif" 700 normal 12 2 1 1 16]
  [14 "Arial, sans-serif" 400 normal 12 2 1 1 16]
  [28 "Arial, sans-serif" 700 normal 24 4 2 2 32]
  [34 "Arial, sans-serif" 700 normal 28.5 5.5 2.5 2.5 39]
  [13 "Arial, sans-serif" 400 normal 11 2 1 1 15]
  [16 "Arial, sans-serif" 700 normal 13.5 2.5 1.5 1.5 19]
  [12 "Arial, sans-serif" 400 normal 10 2 1 1 14])

(define-browser p10582_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p10582_v2
  ([html :num 0]
   ([head :num 1]
    ([meta :num 2])
    ([title :num 3])
    ([style :num 4]))
   ([body :num 5]
    ([div :num 6 :id page]
     ([div :num 7 :id header]
      ([div :num 8 :id logo]) " "
      ([h1 :num 9 :id site-title] "CCC EVENT BLOG"))
     ([div :num 10 :id nav]
      ([div :num 11 :id nav-item-1 :class (nav-item)] "ABOUT") " "
      ([div :num 12 :id nav-item-2 :class (nav-item)] "CCC") " "
      ([div :num 13 :id nav-item-3 :class (nav-item)] "ORGA-TEAMS") " "
      ([div :num 14 :id nav-item-4 :class (nav-item)] "RECORDINGS") " "
      ([div :num 15 :id search]
       ([div :num 16 :id search-field] "Search Blog...") " "
       ([div :num 17 :id search-button])))
     ([div :num 18 :id content]
      ([div :num 19 :id main]
       ([h2 :num 20 :id archive-title] "interpretation English")
       ([div :num 21 :id post-1]
        ([h3 :num 22 :id post-title] "Lost in Interpretation …")
        ([p :num 23 :id post-date] "December 27, 2008")
        ([p :num 24 :id post-text] "This year, we will continue a tradition started last year with the “spontaneous simultaneous” interpretation of the Hacker Jeopardy. As of tomorrow, we will interpret one event in Saal 1 each day.")
        ([div :num 25 :id post-more]
         ([div :num 26 :id read-more]
          ([span :num 27] "Read more …"))))) " "
      ([div :num 28 :id sidebar]
       ([div :num 29 :id widget-upcoming :class (widget)]
        ([h4 :num 30 :class (widget-title)] "UPCOMING EVENTS")
        ([div :num 31 :id upcoming-image])
        ([div :num 32 :id upcoming-captions]
         ([div :num 33 :id caption-1 :class (caption)] "37C3: Unlocked") " "
         ([div :num 34 :id caption-2 :class (caption)] "Fireshonks")))
       ([div :num 35 :id widget-congress :class (widget)]
        ([h4 :num 36 :class (widget-title)] "CONGRESS")
        ([div :num 37 :id congress-list :class (list)]
         ([div :num 38 :id congress-1 :class (list-item)] "37C3: Unlocked (2023)")
         ([div :num 39 :id congress-2 :class (list-item)] "36C3: Resource Exhaustion (2019)")
         ([div :num 40 :id congress-3 :class (list-item)] "35C3: Refreshing Memories (2018)")
         ([div :num 41 :id congress-4 :class (list-item)] "34C3: tuwat (2017)")))
       ([div :num 42 :id widget-camp :class (widget)]
        ([h4 :num 43 :class (widget-title)] "CAMP")
        ([div :num 44 :id camp-list :class (list)]
         ([div :num 45 :id camp-1 :class (list-item)] "Chaos Communication Camp 2023")
         ([div :num 46 :id camp-2 :class (list-item)] "Chaos Communication Camp 2019")
         ([div :num 47 :id camp-3 :class (list-item)] "Chaos Communication Camp 2015")
         ([div :num 48 :id camp-4 :class (list-item)] "Chaos Communication Camp 2011")))
       ([div :num 49 :id widget-remote :class (widget)]
        ([h4 :num 50 :class (widget-title)] "REMOTE CHAOS EXPERIENCE")
        ([div :num 51 :id remote-list :class (list)]
         ([div :num 52 :id remote-1 :class (list-item)] "rC3: NOWHERE (2021)")
         ([div :num 53 :id remote-2 :class (list-item)] "rC3 (2020)")))
       ([div :num 54 :id widget-other :class (widget)]
        ([h4 :num 55 :class (widget-title)] "OTHER EVENTS")
        ([div :num 56 :id other-list :class (list)]
         ([div :num 57 :id other-1 :class (list-item)] "Datenspuren")
         ([div :num 58 :id other-2 :class (list-item)] "DiVOC")
         ([div :num 59 :id other-3 :class (list-item)] "Easterhegg")
         ([div :num 60 :id other-4 :class (list-item)] "GPN")))
       ([div :num 61 :id widget-subscribe :class (widget)]
        ([h4 :num 62 :class (widget-title)] "SUBSCRIBE")))
      ([div :num 63 :id clear]))
     ([div :num 64 :id footer] "Impressum und Datenschutzerklärung")))))

(define-layout p10582_v2 (p10582_v2 p10582_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1305 :elt 0]
   ([BLOCK :x 0 :y 25 :w 1268 :h 1255 :elt 5]
    ([BLOCK :x 94 :y 25 :w 1080 :h 1255 :elt 6]
     ([BLOCK :x 94 :y 25 :w 1080 :h 138 :elt 7]
      ([BLOCK :x 119 :y 58 :w 128 :h 72 :elt 8])
      ([BLOCK :x 268 :y 74 :w 4504/15 :h 40 :elt 9]
       ([LINE]
        ([TEXT :x 268 :y 76 :w 4504/15 :h 36 :text "CCC EVENT BLOG"]))))
     ([BLOCK :x 94 :y 163 :w 1080 :h 50 :elt 10]
      ([BLOCK :x 94 :y 163 :w 4847/60 :h 45 :elt 11]
       ([LINE]
        ([TEXT :x 109 :y 177.5 :w 2987/60 :h 16 :text "ABOUT"])))
      ([BLOCK :x 10487/60 :y 163 :w 1227/20 :h 45 :elt 12]
       ([LINE]
        ([TEXT :x 11387/60 :y 177.5 :w 607/20 :h 16 :text "CCC"])))
      ([BLOCK :x 3542/15 :y 163 :w 380/3 :h 45 :elt 13]
       ([LINE]
        ([TEXT :x 3767/15 :y 177.5 :w 287/3 :h 16 :text "ORGA-TEAMS"])))
      ([BLOCK :x 362.8 :y 163 :w 124.9 :h 45 :elt 14]
       ([LINE]
        ([TEXT :x 377.8 :y 177.5 :w 94.9 :h 16 :text "RECORDINGS"])))
      ([BLOCK :x 896 :y 171 :w 270 :h 28 :elt 15]
       ([BLOCK :x 896 :y 171 :w 241 :h 28 :elt 16]
        ([LINE]
         ([TEXT :x 900 :y 177 :w 87.9 :h 16 :text "Search Blog..."])))
       ([BLOCK :x 1137 :y 171 :w 29 :h 28 :elt 17])))
     ([BLOCK :x 94 :y 213 :w 1080 :h 1025 :elt 18]
      ([BLOCK :x 119 :y 213 :w 678 :h 329 :elt 19]
       ([BLOCK :x 119 :y 238 :w 678 :h 61 :elt 20]
        ([LINE]
         ([TEXT :x 119 :y 239 :w 17359/60 :h 32 :text "interpretation English"])))
       ([BLOCK :x 119 :y 329 :w 678 :h 213 :elt 21]
        ([BLOCK :x 127 :y 329 :w 662 :h 40 :elt 22]
         ([LINE]
          ([TEXT :x 127 :y 329.5 :w 5752/15 :h 39 :text "Lost in Interpretation …"])))
        ([BLOCK :x 127 :y 377 :w 662 :h 16 :elt 23]
         ([LINE]
          ([TEXT :x 127 :y 377.5 :w 3427/30 :h 15 :text "December 27, 2008"])))
        ([BLOCK :x 127 :y 406 :w 662 :h 44 :elt 24]
         ([LINE]
          ([TEXT :x 127 :y 409 :w 3893/6 :h 16 :text "This year, we will continue a tradition started last year with the “spontaneous simultaneous” interpretation " :br ]))
         ([LINE]
          ([TEXT :x 127 :y 431 :w 2145/4 :h 16 :text "of the Hacker Jeopardy. As of tomorrow, we will interpret one event in Saal 1 each day."])))
        ([BLOCK :x 127 :y 462 :w 662 :h 55 :elt 25]
         ([BLOCK :x 673 :y 462 :w 124 :h 55 :elt 26]
          ([BLOCK :x 673 :y 462 :w 124 :h 48 :elt 27]
           ([LINE]
            ([TEXT :x 41393/60 :y 492 :w 2707/30 :h 16 :text "Read more …"])))))))
      ([BLOCK :x 823 :y 213 :w 326 :h 1025 :elt 28]
       ([BLOCK :x 823 :y 238 :w 326 :h 162 :elt 29]
        ([BLOCK :x 823 :y 238 :w 326 :h 29 :elt 30]
         ([LINE]
          ([TEXT :x 823 :y 237.5 :w 4693/30 :h 19 :text "UPCOMING EVENTS"])))
        ([BLOCK :x 823 :y 287 :w 326 :h 91 :elt 31])
        ([BLOCK :x 823 :y 378 :w 326 :h 22 :elt 32]
         ([BLOCK :x 823 :y 378 :w 163 :h 22 :elt 33]
          ([LINE]
           ([TEXT :x 854.7 :y 381 :w 99.6 :h 16 :text "37C3: Unlocked"])))
         ([BLOCK :x 986 :y 378 :w 163 :h 22 :elt 34]
          ([LINE]
           ([TEXT :x 15499/15 :y 381 :w 1027/15 :h 16 :text "Fireshonks"])))))
       ([BLOCK :x 823 :y 426 :w 326 :h 175 :elt 35]
        ([BLOCK :x 823 :y 426 :w 326 :h 29 :elt 36]
         ([LINE]
          ([TEXT :x 823 :y 425.5 :w 1831/20 :h 19 :text "CONGRESS"])))
        ([BLOCK :x 823 :y 469 :w 326 :h 132 :elt 37]
         ([BLOCK :x 823 :y 469 :w 326 :h 33 :elt 38]
          ([LINE]
           ([TEXT :x 823 :y 477 :w 2879/20 :h 16 :text "37C3: Unlocked (2023)"])))
         ([BLOCK :x 823 :y 502 :w 326 :h 33 :elt 39]
          ([LINE]
           ([TEXT :x 823 :y 510 :w 6559/30 :h 16 :text "36C3: Resource Exhaustion (2019)"])))
         ([BLOCK :x 823 :y 535 :w 326 :h 33 :elt 40]
          ([LINE]
           ([TEXT :x 823 :y 543 :w 6559/30 :h 16 :text "35C3: Refreshing Memories (2018)"])))
         ([BLOCK :x 823 :y 568 :w 326 :h 33 :elt 41]
          ([LINE]
           ([TEXT :x 823 :y 576 :w 3571/30 :h 16 :text "34C3: tuwat (2017)"])))))
       ([BLOCK :x 823 :y 627 :w 326 :h 175 :elt 42]
        ([BLOCK :x 823 :y 627 :w 326 :h 29 :elt 43]
         ([LINE]
          ([TEXT :x 823 :y 626.5 :w 47.1 :h 19 :text "CAMP"])))
        ([BLOCK :x 823 :y 670 :w 326 :h 132 :elt 44]
         ([BLOCK :x 823 :y 670 :w 326 :h 33 :elt 45]
          ([LINE]
           ([TEXT :x 823 :y 678 :w 3268/15 :h 16 :text "Chaos Communication Camp 2023"])))
         ([BLOCK :x 823 :y 703 :w 326 :h 33 :elt 46]
          ([LINE]
           ([TEXT :x 823 :y 711 :w 3268/15 :h 16 :text "Chaos Communication Camp 2019"])))
         ([BLOCK :x 823 :y 736 :w 326 :h 33 :elt 47]
          ([LINE]
           ([TEXT :x 823 :y 744 :w 3268/15 :h 16 :text "Chaos Communication Camp 2015"])))
         ([BLOCK :x 823 :y 769 :w 326 :h 33 :elt 48]
          ([LINE]
           ([TEXT :x 823 :y 777 :w 1301/6 :h 16 :text "Chaos Communication Camp 2011"])))))
       ([BLOCK :x 823 :y 828 :w 326 :h 109 :elt 49]
        ([BLOCK :x 823 :y 828 :w 326 :h 29 :elt 50]
         ([LINE]
          ([TEXT :x 823 :y 827.5 :w 238.2 :h 19 :text "REMOTE CHAOS EXPERIENCE"])))
        ([BLOCK :x 823 :y 871 :w 326 :h 66 :elt 51]
         ([BLOCK :x 823 :y 871 :w 326 :h 33 :elt 52]
          ([LINE]
           ([TEXT :x 823 :y 879 :w 147.8 :h 16 :text "rC3: NOWHERE (2021)"])))
         ([BLOCK :x 823 :y 904 :w 326 :h 33 :elt 53]
          ([LINE]
           ([TEXT :x 823 :y 912 :w 803/12 :h 16 :text "rC3 (2020)"])))))
       ([BLOCK :x 823 :y 963 :w 326 :h 175 :elt 54]
        ([BLOCK :x 823 :y 963 :w 326 :h 29 :elt 55]
         ([LINE]
          ([TEXT :x 823 :y 962.5 :w 1493/12 :h 19 :text "OTHER EVENTS"])))
        ([BLOCK :x 823 :y 1006 :w 326 :h 132 :elt 56]
         ([BLOCK :x 823 :y 1006 :w 326 :h 33 :elt 57]
          ([LINE]
           ([TEXT :x 823 :y 1014 :w 1603/20 :h 16 :text "Datenspuren"])))
         ([BLOCK :x 823 :y 1039 :w 326 :h 33 :elt 58]
          ([LINE]
           ([TEXT :x 823 :y 1047 :w 1307/30 :h 16 :text "DiVOC"])))
         ([BLOCK :x 823 :y 1072 :w 326 :h 33 :elt 59]
          ([LINE]
           ([TEXT :x 823 :y 1080 :w 859/12 :h 16 :text "Easterhegg"])))
         ([BLOCK :x 823 :y 1105 :w 326 :h 33 :elt 60]
          ([LINE]
           ([TEXT :x 823 :y 1113 :w 91/3 :h 16 :text "GPN"])))))
       ([BLOCK :x 823 :y 1164 :w 326 :h 29 :elt 61]
        ([BLOCK :x 823 :y 1164 :w 326 :h 29 :elt 62]
         ([LINE]
          ([TEXT :x 823 :y 1163.5 :w 94.2 :h 19 :text "SUBSCRIBE"])))))
      ([BLOCK :x 119 :y 1238 :w 1030 :h 0 :elt 63]))
     ([BLOCK :x 94 :y 1238 :w 1080 :h 42 :elt 64]
      ([LINE]
       ([TEXT :x 2839/3 :y 1253.5 :w 608/3 :h 14 :text "Impressum und Datenschutzerklärung"]))))))))

(define-problem p10582_v2
  :title "CCC Event Blog"
  :url "file://<REPO>/data/pages/p10582_v2/p10582_v2.html"
  :sheets firefox p10582_v2
  :fonts p10582_v2
  :layouts p10582_v2
  :features css:position css:font-size css:float css:clear empty-text float:2)

