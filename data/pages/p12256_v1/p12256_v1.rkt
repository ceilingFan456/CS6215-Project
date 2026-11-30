;; From file://<REPO>/data/pages/p12256_v1/p12256_v1.html

(define-stylesheet p12256_v1
  ((tag html)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 17 17 17)])
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 17 17 17)])
  ((tag body)
   [font-family "Arial, sans-serif"]
   [color (rgb 255 255 255)])
  ((id page)
   [position relative]
   [width (px 1280)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto])
  ((id header)
   [position relative]
   [height (px 200)])
  ((id nav)
   [position absolute]
   [left (px 51)]
   [top (px 88)]
   [width (px 300)]
   [height (px 24)])
  ((class nav-item)
   [display block]
   [float left]
   [font-size (px 19)]
   [line-height (px 24)]
   [height (px 24)]
   [color (rgb 204 204 204)]
   [margin-right (px 24)])
  ((id nav-item-1)
   [color (rgb 255 255 255)]
   [font-weight bold])
  ((id logo)
   [position absolute]
   [left (px 555)]
   [top (px 25)]
   [width (px 270)]
   [font-family "Georgia, serif"]
   [font-style italic]
   [font-weight bold]
   [font-size (px 70)]
   [line-height (px 70)]
   [color (rgb 255 255 255)])
  ((id logo-line-1)
   [display block]
   [padding-left (px 78)])
  ((id logo-line-2)
   [display block])
  ((id main)
   [padding-top (px 0)]
   [padding-right (px 51)]
   [padding-bottom (px 0)]
   [padding-left (px 51)]
   [width (px 1178)])
  ((class row)
   [height (px 319)])
  ((id row-1)
   [margin-bottom (px 48)])
  ((class card)
   [float left]
   [height (px 319)]
   [background-color (rgb 0 0 255)])
  ((class card-left)
   [width (px 566)])
  ((class card-right)
   [width (px 567)]
   [margin-left (px 45)])
  ((id footer)
   [clear both]
   [padding-top (px 107)]
   [padding-bottom (px 101)]
   [text-align center]
   [font-size (px 17)]
   [line-height (px 20)]
   [color (rgb 153 153 153)])
  ((id to-top)
   [position absolute]
   [left (px 1180)]
   [top (px 620)]
   [width (px 60)]
   [height (px 60)]
   [background-color (rgb 42 42 238)]))

(define-fonts p12256_v1
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [19 "Arial, sans-serif" 700 normal 16 3 2 2 23]
  [19 "Arial, sans-serif" 400 normal 16 3 2 2 23]
  [70 "Georgia, serif" 700 italic 62 8 13 13 96]
  [17 "Arial, sans-serif" 400 normal 14.5 2.5 1.5 1.5 20])

(define-browser p12256_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p12256_v1
  ([html :num 0]
   ([head :num 1]
    ([meta :num 2])
    ([title :num 3])
    ([style :num 4]))
   ([body :num 5]
    ([div :num 6 :id page]
     ([div :num 7 :id header]
      ([div :num 8 :id nav]
       ([div :num 9 :id nav-item-1 :class (nav-item)] "Work")
       ([div :num 10 :id nav-item-2 :class (nav-item)] "Info")
       ([div :num 11 :id nav-item-3 :class (nav-item)] "Contact")) " "
      ([div :num 12 :id logo]
       ([div :num 13 :id logo-line-1] "Laura")
       ([div :num 14 :id logo-line-2] "Fisher")))
     ([div :num 15 :id main]
      ([div :num 16 :id row-1 :class (row)]
       ([div :num 17 :id card-1 :class (card card-left)]) " "
       ([div :num 18 :id card-2 :class (card card-right)]))
      ([div :num 19 :id row-2 :class (row)]
       ([div :num 20 :id card-3 :class (card card-left)]) " "
       ([div :num 21 :id card-4 :class (card card-right)])))
     ([div :num 22 :id footer] "Powered by Adobe Portfolio")
     ([div :num 23 :id to-top])))))

(define-layout p12256_v1 (p12256_v1 p12256_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1114 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1268 :h 1114 :elt 5]
    ([BLOCK :x 0 :y 0 :w 1280 :h 1114 :elt 6]
     ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 7]
      ([BLOCK :x 51 :y 88 :w 300 :h 24 :elt 8]
       ([BLOCK :x 51 :y 88 :w 943/20 :h 24 :elt 9]
        ([LINE]
         ([TEXT :x 51 :y 88.5 :w 943/20 :h 23 :text "Work"])))
       ([BLOCK :x 2443/20 :y 88 :w 31.7 :h 24 :elt 10]
        ([LINE]
         ([TEXT :x 2443/20 :y 88.5 :w 31.7 :h 23 :text "Info"])))
       ([BLOCK :x 3557/20 :y 88 :w 3929/60 :h 24 :elt 11]
        ([LINE]
         ([TEXT :x 3557/20 :y 88.5 :w 3929/60 :h 23 :text "Contact"]))))
      ([BLOCK :x 555 :y 25 :w 270 :h 140 :elt 12]
       ([BLOCK :x 555 :y 25 :w 270 :h 70 :elt 13]
        ([LINE]
         ([TEXT :x 633 :y 12 :w 1339/6 :h 96 :text "Laura" :features exclusion-zone])))
       ([BLOCK :x 555 :y 95 :w 270 :h 70 :elt 14]
        ([LINE]
         ([TEXT :x 555 :y 82 :w 1357/6 :h 96 :text "Fisher" :features exclusion-zone])))))
     ([BLOCK :x 0 :y 200 :w 1280 :h 686 :elt 15]
      ([BLOCK :x 51 :y 200 :w 1178 :h 319 :elt 16]
       ([BLOCK :x 51 :y 200 :w 566 :h 319 :elt 17])
       ([BLOCK :x 662 :y 200 :w 567 :h 319 :elt 18]))
      ([BLOCK :x 51 :y 567 :w 1178 :h 319 :elt 19]
       ([BLOCK :x 51 :y 567 :w 566 :h 319 :elt 20])
       ([BLOCK :x 662 :y 567 :w 567 :h 319 :elt 21])))
     ([BLOCK :x 0 :y 886 :w 1280 :h 228 :elt 22]
      ([LINE]
       ([TEXT :x 1604/3 :y 993 :w 632/3 :h 20 :text "Powered by Adobe Portfolio"])))
     ([BLOCK :x 1180 :y 620 :w 60 :h 60 :elt 23]))))))

(define-problem p12256_v1
  :title "Laura Fisher"
  :url "file://<REPO>/data/pages/p12256_v1/p12256_v1.html"
  :sheets firefox p12256_v1
  :fonts p12256_v1
  :layouts p12256_v1
  :features css:position css:float css:font-size css:clear empty-text float:1 exclusion-zone)

