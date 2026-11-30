;; From file://<REPO>/data/pages/p7_v1/p7_v1.html

(define-stylesheet p7_v1
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 241 241 241)]
   [font-family "Arial, sans-serif"]
   [color (rgb 0 0 0)])
  ((id page)
   [position relative]
   [width (px 1280)]
   [height (px 1600)])
  ((id header)
   [position absolute]
   [left (px 0)]
   [top (px 0)]
   [width (px 1280)]
   [height (px 130)])
  ((id nav-primary)
   [position absolute]
   [left (px 30)]
   [top (px 21)]
   [width (px 180)])
  ((id nav-secondary)
   [position absolute]
   [left (px 242)]
   [top (px 21)]
   [width (px 120)])
  ((class nav-item)
   [display block]
   [font-size (px 20)]
   [line-height (px 25)]
   #;[letter-spacing (px 1)])
  ((id actions)
   [position absolute]
   [left (px 404)]
   [top (px 21)]
   [width (px 240)]
   [height (px 70)])
  ((class btn)
   [position absolute]
   [top (px 0)]
   [height (px 28)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 0 0 0)]
   [border-right-width (px 1)]
   [border-right-style solid]
   #;[border-right-color (rgb 0 0 0)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 0 0 0)]
   [border-left-width (px 1)]
   [border-left-style solid]
   #;[border-left-color (rgb 0 0 0)]
   #;[border-image-outset 0]
   #;[border-image-repeat stretch]
   #;[border-image-slice (% 100)]
   #;[border-image-source none]
   #;[border-image-width 1]
   #;[border-top-left-radius (px 6)]
   #;[border-top-right-radius (px 6)]
   #;[border-bottom-right-radius (px 6)]
   #;[border-bottom-left-radius (px 6)]
   [font-size (px 13)]
   [font-weight bold]
   #;[letter-spacing (px 1)]
   [line-height (px 28)]
   [text-align center])
  ((id btn-donate)
   [left (px 0)]
   [width (px 87)])
  ((id btn-newsletter)
   [left (px 106)]
   [width (px 128)])
  ((id search-line)
   [position absolute]
   [left (px 0)]
   [top (px 69)]
   [width (px 212)]
   [height (px 0)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 0 0 0)])
  ((id about-text)
   [position absolute]
   [left (px 740)]
   [top (px 21)]
   [width (px 340)]
   [font-size (px 15)]
   [line-height (px 18)]
   #;[letter-spacing (px 0.5)])
  ((id logo)
   [position absolute]
   [left (px 1158)]
   [top (px 20)]
   [width (px 92)]
   [height (px 52)]
   [background-color (rgb 0 0 255)])
  ((id title)
   [position absolute]
   [left (px 30)]
   [top (px 165)]
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 52)]
   [line-height (px 64)]
   [font-weight normal])
  ((id main)
   [position absolute]
   [left (px 100)]
   [top (px 322)]
   [width (px 510)]
   [font-size (px 20)]
   [line-height (px 25)])
  ((desc (id main) (tag h2))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 25)]
   [margin-left (px 0)]
   [font-size (px 20)]
   [line-height (px 28)])
  ((desc (id main) (tag p))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 25)]
   [margin-left (px 0)])
  ((id related)
   [position absolute]
   [left (px 666)]
   [top (px 320)]
   [width (px 514)])
  ((class section-title)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 30)]
   [line-height (px 36)]
   [font-weight normal]
   #;[letter-spacing (px 2)])
  ((id related-card)
   [position absolute]
   [left (px 0)]
   [top (px 82)]
   [width (px 514)]
   [height (px 158)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 0 0 0)])
  ((class label)
   [font-size (px 13)]
   [font-weight bold]
   #;[letter-spacing (px 1)]
   [line-height (px 16)])
  ((id related-text)
   [position absolute]
   [left (px 0)]
   [top (px 0)]
   [width (px 300)])
  ((desc (id related-text) (tag p))
   [margin-top (px 14)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 20)]
   [line-height (px 26)])
  ((id related-image)
   [position absolute]
   [left (px 319)]
   [top (px 0)]
   [width (px 195)]
   [height (px 110)]
   [background-color (rgb 0 0 255)]
   #;[border-top-left-radius (px 10)]
   #;[border-top-right-radius (px 10)]
   #;[border-bottom-right-radius (px 10)]
   #;[border-bottom-left-radius (px 10)])
  ((id explore)
   [position absolute]
   [left (px 666)]
   [top (px 861)]
   [width (px 514)])
  ((id cards)
   [position absolute]
   [left (px 100)]
   [top (px 965)]
   [width (px 1080)]
   [height (px 420)])
  ((class card)
   [position absolute]
   [top (px 0)])
  ((class card-img)
   [background-color (rgb 0 0 255)]
   #;[border-top-left-radius (px 10)]
   #;[border-top-right-radius (px 10)]
   #;[border-bottom-right-radius (px 10)]
   #;[border-bottom-left-radius (px 10)])
  ((desc (class card) (tag h3))
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-size (px 28)]
   [line-height (px 30)]
   [font-weight normal])
  ((id card-1)
   [left (px 0)]
   [width (px 330)])
  ((id card-1-image)
   [margin-top (px 61)]
   [width (px 325)]
   [height (px 183)])
  ((id card-2)
   [left (px 377)]
   [width (px 330)])
  ((id card-2-image)
   [width (px 273)]
   [height (px 244)])
  ((desc (id card-2) (tag h3))
   [font-size (px 38)]
   [line-height (px 40)])
  ((id card-3)
   [left (px 755)]
   [width (px 325)])
  ((id card-3-image)
   [width (px 183)]
   [height (px 244)])
  ((desc (class card) (class label))
   [margin-top (px 23)])
  ((id card-3-tag)
   [display inline-block]
   [margin-top (px 14)]
   [height (px 28)]
   [padding-top (px 0)]
   [padding-right (px 9)]
   [padding-bottom (px 0)]
   [padding-left (px 9)]
   [border-top-width (px 1)]
   [border-top-style solid]
   #;[border-top-color (rgb 0 0 0)]
   [border-right-width (px 1)]
   [border-right-style solid]
   #;[border-right-color (rgb 0 0 0)]
   [border-bottom-width (px 1)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 0 0 0)]
   [border-left-width (px 1)]
   [border-left-style solid]
   #;[border-left-color (rgb 0 0 0)]
   #;[border-image-outset 0]
   #;[border-image-repeat stretch]
   #;[border-image-slice (% 100)]
   #;[border-image-source none]
   #;[border-image-width 1]
   #;[border-top-left-radius (px 15)]
   #;[border-top-right-radius (px 15)]
   #;[border-bottom-right-radius (px 15)]
   #;[border-bottom-left-radius (px 15)]
   [font-size (px 13)]
   [font-weight bold]
   #;[letter-spacing (px 1)]
   [line-height (px 28)]))

(define-fonts p7_v1
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [20 "Arial, sans-serif" 400 normal 17 3 2 2 24]
  [13 "Arial, sans-serif" 700 normal 11 2 1 1 15]
  [15 "Arial, sans-serif" 400 normal 12.5 2.5 1.5 1.5 18]
  [52 "Arial, sans-serif" 400 normal 44 8 4 4 60]
  [20 "Arial, sans-serif" 700 normal 17 3 2 2 24]
  [20 "Arial, sans-serif" 400 italic 17 3 2 2 24]
  [30 "Arial, sans-serif" 400 normal 25.5 4.5 2.5 2.5 35]
  [28 "Arial, sans-serif" 400 normal 24 4 2 2 32]
  [38 "Arial, sans-serif" 400 normal 32 6 3 3 44])

(define-browser p7_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p7_v1
  ([html :num 0]
   ([head :num 1]
    ([meta :num 2])
    ([title :num 3])
    ([style :num 4]))
   ([body :num 5]
    ([div :num 6 :id page]
     ([div :num 7 :id header]
      ([div :num 8 :id nav-primary]
       ([span :num 9 :id nav-item-1 :class (nav-item)] "INITIATIVES")
       ([span :num 10 :id nav-item-2 :class (nav-item)] "EXHIBITIONS")
       ([span :num 11 :id nav-item-3 :class (nav-item)] "LEARNING")) " "
      ([div :num 12 :id nav-secondary]
       ([span :num 13 :id nav-item-4 :class (nav-item)] "About")
       ([span :num 14 :id nav-item-5 :class (nav-item)] "Shop")
       ([span :num 15 :id nav-item-6 :class (nav-item)] "Support")) " "
      ([div :num 16 :id actions]
       ([div :num 17 :id btn-donate :class (btn)] "DONATE") " "
       ([div :num 18 :id btn-newsletter :class (btn)] "NEWSLETTER") " "
       ([div :num 19 :id search-line])) " "
      ([div :num 20 :id about-text] "Independent Curators International supports the work of curators to help create stronger art communities through experimentation, collaboration, and international engagement.") " "
      ([div :num 21 :id logo])) " "
     ([h1 :num 22 :id title] "Bisagra") " "
     ([div :num 23 :id main]
      ([h2 :num 24] "Based in Peru. Active since 2014")
      ([p :num 25]
       ([i :num 26] "Bisagra") " is a project by Andrés Pereira Paz, Christian Luza, Eliana Otta, Florencia Portocarrero, Iosu Aramburu, Kenji Quispe, Maria José Murillo and Miguel A. López.")
      ([p :num 27]
       ([i :num 28] "Bisagra") " functions as a meeting point in the fragmented world of the visual arts in Lima and the region, creating connections among its different manifestations, as well as other areas of research and creation. Heir to previous experiences of some of its members’ collective work (such as "
       ([i :num 29] "La Culpable, La Casa Rosa,") " and "
       ([i :num 30] "Charla Parásita") " ), Bisagra seeks to function as a space capable of embracing and circulating ideas, projects and experiments that share an interest in flexible exchanges with a critical and humorous spirit.")) " "
     ([div :num 31 :id related]
      ([h2 :num 32 :class (section-title)] "RELATED")
      ([div :num 33 :id related-card]
       ([div :num 34 :id related-text]
        ([div :num 35 :class (label)] "EXHIBITION")
        ([p :num 36] "Publishing Against the Grain")) " "
       ([div :num 37 :id related-image]))) " "
     ([div :num 38 :id explore]
      ([h2 :num 39 :class (section-title)] "EXPLORE")) " "
     ([div :num 40 :id cards]
      ([div :num 41 :id card-1 :class (card)]
       ([div :num 42 :id card-1-image :class (card-img)])
       ([div :num 43 :class (label)] "JOURNAL")
       ([h3 :num 44] "Leah Gordon & Andre Eugene Report on Trinidad")) " "
      ([div :num 45 :id card-2 :class (card)]
       ([div :num 46 :id card-2-image :class (card-img)])
       ([div :num 47 :class (label)] "INITIATIVE")
       ([h3 :num 48] "New Orleans")) " "
      ([div :num 49 :id card-3 :class (card)]
       ([div :num 50 :id card-3-image :class (card-img)])
       ([div :num 51 :class (label)] "RECORD")
       ([h3 :num 52] "Notes from Addis Ababa")
       ([div :num 53 :id card-3-tag] "ADDIS ABABA, ETHIOPIA 12:40:53 PM")))))))

(define-layout p7_v1 (p7_v1 p7_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1600 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1600 :elt 5]
    ([BLOCK :x 0 :y 0 :w 1280 :h 1600 :elt 6]
     ([BLOCK :x 0 :y 0 :w 1280 :h 130 :elt 7]
      ([BLOCK :x 30 :y 21 :w 180 :h 75 :elt 8]
       ([BLOCK :x 30 :y 21 :w 180 :h 25 :elt 9]
        ([LINE]
         ([TEXT :x 30 :y 21.5 :w 1859/15 :h 24 :text "INITIATIVES"])))
       ([BLOCK :x 30 :y 46 :w 180 :h 25 :elt 10]
        ([LINE]
         ([TEXT :x 30 :y 46.5 :w 2753/20 :h 24 :text "EXHIBITIONS"])))
       ([BLOCK :x 30 :y 71 :w 180 :h 25 :elt 11]
        ([LINE]
         ([TEXT :x 30 :y 71.5 :w 3307/30 :h 24 :text "LEARNING"]))))
      ([BLOCK :x 242 :y 21 :w 120 :h 75 :elt 12]
       ([BLOCK :x 242 :y 21 :w 120 :h 25 :elt 13]
        ([LINE]
         ([TEXT :x 242 :y 21.5 :w 1717/30 :h 24 :text "About"])))
       ([BLOCK :x 242 :y 46 :w 120 :h 25 :elt 14]
        ([LINE]
         ([TEXT :x 242 :y 46.5 :w 3041/60 :h 24 :text "Shop"])))
       ([BLOCK :x 242 :y 71 :w 120 :h 25 :elt 15]
        ([LINE]
         ([TEXT :x 242 :y 71.5 :w 4621/60 :h 24 :text "Support"]))))
      ([BLOCK :x 404 :y 21 :w 240 :h 70 :elt 16]
       ([BLOCK :x 404 :y 21 :w 89 :h 30 :elt 17]
        ([LINE]
         ([TEXT :x 8371/20 :y 28.5 :w 59.9 :h 15 :text "DONATE"])))
       ([BLOCK :x 510 :y 21 :w 130 :h 30 :elt 18]
        ([LINE]
         ([TEXT :x 2101/4 :y 28.5 :w 99.5 :h 15 :text "NEWSLETTER"])))
       ([BLOCK :x 404 :y 90 :w 212 :h 1 :elt 19]))
      ([BLOCK :x 740 :y 21 :w 340 :h 72 :elt 20]
       ([LINE]
        ([TEXT :x 740 :y 21 :w 18913/60 :h 18 :text "Independent Curators International supports " :br ]))
       ([LINE]
        ([TEXT :x 740 :y 39 :w 19909/60 :h 18 :text "the work of curators to help create stronger art " :br ]))
       ([LINE]
        ([TEXT :x 740 :y 57 :w 5449/20 :h 18 :text "communities through experimentation, " :br ]))
       ([LINE]
        ([TEXT :x 740 :y 75 :w 1273/4 :h 18 :text "collaboration, and international engagement."])))
      ([BLOCK :x 1158 :y 20 :w 92 :h 52 :elt 21]))
     ([BLOCK :x 30 :y 165 :w 176.3 :h 64 :elt 22]
      ([LINE]
       ([TEXT :x 30 :y 167 :w 176.3 :h 60 :text "Bisagra"])))
     ([BLOCK :x 100 :y 322 :w 510 :h 453 :elt 23]
      ([BLOCK :x 100 :y 322 :w 510 :h 28 :elt 24]
       ([LINE]
        ([TEXT :x 100 :y 324 :w 4667/15 :h 24 :text "Based in Peru. Active since 2014"])))
      ([BLOCK :x 100 :y 375 :w 510 :h 100 :elt 25]
       ([LINE]
        ([INLINE :x 100 :y 375.5 :w 67.8 :h 24 :elt 26]
         ([TEXT :x 100 :y 375.5 :w 67.8 :h 24 :text "Bisagra"]))
        ([TEXT :x 167.8 :y 375.5 :w 2387/6 :h 24 :text " is a project by Andrés Pereira Paz, Christian " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 400.5 :w 6184/15 :h 24 :text "Luza, Eliana Otta, Florencia Portocarrero, Iosu " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 425.5 :w 489 :h 24 :text "Aramburu, Kenji Quispe, Maria José Murillo and Miguel " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 450.5 :w 1689/20 :h 24 :text "A. López."])))
      ([BLOCK :x 100 :y 500 :w 510 :h 250 :elt 27]
       ([LINE]
        ([INLINE :x 100 :y 500.5 :w 67.8 :h 24 :elt 28]
         ([TEXT :x 100 :y 500.5 :w 67.8 :h 24 :text "Bisagra"]))
        ([TEXT :x 167.8 :y 500.5 :w 24937/60 :h 24 :text " functions as a meeting point in the fragmented " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 525.5 :w 7268/15 :h 24 :text "world of the visual arts in Lima and the region, creating " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 550.5 :w 7646/15 :h 24 :text "connections among its different manifestations, as well as " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 575.5 :w 5681/12 :h 24 :text "other areas of research and creation. Heir to previous " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 600.5 :w 27671/60 :h 24 :text "experiences of some of its members’ collective work " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 625.5 :w 4867/60 :h 24 :text "(such as "])
        ([INLINE :x 10867/60 :y 625.5 :w 3751/15 :h 24 :elt 29]
         ([TEXT :x 10867/60 :y 625.5 :w 3751/15 :h 24 :text "La Culpable, La Casa Rosa,"]))
        ([TEXT :x 25871/60 :y 625.5 :w 889/20 :h 24 :text " and "])
        ([INLINE :x 14269/30 :y 625.5 :w 707/12 :h 24 :elt 30]
         ([TEXT :x 14269/30 :y 625.5 :w 707/12 :h 24 :text "Charla " :br ])))
       ([LINE]
        ([INLINE :x 100 :y 650.5 :w 1467/20 :h 24 :elt 30]
         ([TEXT :x 100 :y 650.5 :w 1467/20 :h 24 :text "Parásita"]))
        ([TEXT :x 3467/20 :y 650.5 :w 424.5 :h 24 :text " ), Bisagra seeks to function as a space capable " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 675.5 :w 12703/30 :h 24 :text "of embracing and circulating ideas, projects and " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 700.5 :w 14803/30 :h 24 :text "experiments that share an interest in flexible exchanges " :br ]))
       ([LINE]
        ([TEXT :x 100 :y 725.5 :w 1807/6 :h 24 :text "with a critical and humorous spirit."]))))
     ([BLOCK :x 666 :y 320 :w 514 :h 36 :elt 31]
      ([BLOCK :x 666 :y 320 :w 514 :h 36 :elt 32]
       ([LINE]
        ([TEXT :x 666 :y 320.5 :w 901/6 :h 35 :text "RELATED"])))
      ([BLOCK :x 666 :y 402 :w 514 :h 159 :elt 33]
       ([BLOCK :x 666 :y 402 :w 300 :h 56 :elt 34]
        ([BLOCK :x 666 :y 402 :w 300 :h 16 :elt 35]
         ([LINE]
          ([TEXT :x 666 :y 402.5 :w 5063/60 :h 15 :text "EXHIBITION"])))
        ([BLOCK :x 666 :y 432 :w 300 :h 26 :elt 36]
         ([LINE]
          ([TEXT :x 666 :y 433 :w 15137/60 :h 24 :text "Publishing Against the Grain"]))))
       ([BLOCK :x 985 :y 402 :w 195 :h 110 :elt 37])))
     ([BLOCK :x 666 :y 861 :w 514 :h 36 :elt 38]
      ([BLOCK :x 666 :y 861 :w 514 :h 36 :elt 39]
       ([LINE]
        ([TEXT :x 666 :y 861.5 :w 623/4 :h 35 :text "EXPLORE"]))))
     ([BLOCK :x 100 :y 965 :w 1080 :h 420 :elt 40]
      ([BLOCK :x 100 :y 965 :w 330 :h 381 :elt 41]
       ([BLOCK :x 100 :y 1026 :w 325 :h 183 :elt 42])
       ([BLOCK :x 100 :y 1232 :w 330 :h 16 :elt 43]
        ([LINE]
         ([TEXT :x 100 :y 1232.5 :w 4189/60 :h 15 :text "JOURNAL"])))
       ([BLOCK :x 100 :y 1256 :w 330 :h 90 :elt 44]
        ([LINE]
         ([TEXT :x 100 :y 1255 :w 8171/30 :h 32 :text "Leah Gordon & Andre " :br ]))
        ([LINE]
         ([TEXT :x 100 :y 1285 :w 6817/30 :h 32 :text "Eugene Report on " :br ]))
        ([LINE]
         ([TEXT :x 100 :y 1315 :w 1201/12 :h 32 :text "Trinidad"]))))
      ([BLOCK :x 477 :y 965 :w 330 :h 331 :elt 45]
       ([BLOCK :x 477 :y 965 :w 273 :h 244 :elt 46])
       ([BLOCK :x 477 :y 1232 :w 330 :h 16 :elt 47]
        ([LINE]
         ([TEXT :x 477 :y 1232.5 :w 1132/15 :h 15 :text "INITIATIVE"])))
       ([BLOCK :x 477 :y 1256 :w 330 :h 40 :elt 48]
        ([LINE]
         ([TEXT :x 477 :y 1254 :w 6589/30 :h 44 :text "New Orleans"]))))
      ([BLOCK :x 855 :y 965 :w 325 :h 365 :elt 49]
       ([BLOCK :x 855 :y 965 :w 183 :h 244 :elt 50])
       ([BLOCK :x 855 :y 1232 :w 325 :h 16 :elt 51]
        ([LINE]
         ([TEXT :x 855 :y 1232.5 :w 3739/60 :h 15 :text "RECORD"])))
       ([BLOCK :x 855 :y 1256 :w 325 :h 30 :elt 52]
        ([LINE]
         ([TEXT :x 855 :y 1255 :w 6069/20 :h 32 :text "Notes from Addis Ababa"])))
       ([ANON]
        ([LINE]
         ([INLINE :x 855 :y 1300 :w 17483/60 :h 30 :elt 53]
          ([LINE]
           ([TEXT :x 865 :y 1307.5 :w 16283/60 :h 15 :text "ADDIS ABABA, ETHIOPIA 12:40:53 PM"]))))))))))))

(define-problem p7_v1
  :title "Bisagra"
  :url "file://<REPO>/data/pages/p7_v1/p7_v1.html"
  :sheets firefox p7_v1
  :fonts p7_v1
  :layouts p7_v1
  :features css:position css:font-size empty-text display:inline-block float:0)

