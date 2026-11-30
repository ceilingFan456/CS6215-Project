;; From file://<REPO>/data/pages/p12256_v2/p12256_v2.html

(define-stylesheet p12256_v2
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
   [color (rgb 255 255 255)]
   [width (px 1280)]
   [position relative])
  ((id header)
   [position relative]
   [height (px 200)]
   [width (px 1280)])
  ((id nav)
   [position absolute]
   [left (px 51)]
   [top (px 88)]
   [height (px 24)]
   [width (px 300)])
  ((class nav-item)
   [display inline-block]
   [font-size (px 19)]
   [line-height (px 24)]
   [color (rgb 204 204 204)]
   [margin-right (px 22)])
  ((id nav-item-1)
   [color (rgb 255 255 255)]
   [font-weight bold])
  ((id logo)
   [position absolute]
   [left (px 555)]
   [top (px 24)]
   [width (px 270)]
   [height (px 150)]
   [font-family "Georgia, serif"]
   [font-style italic]
   [font-weight bold]
   [font-size (px 72)]
   [line-height (px 70)]
   [color (rgb 255 255 255)])
  ((id logo-line-1)
   [display block]
   [padding-left (px 78)])
  ((id logo-line-2)
   [display block])
  ((id grid)
   [margin-top (px 0)]
   [margin-right (px 51)]
   [margin-bottom (px 0)]
   [margin-left (px 51)]
   [width (px 1178)]
   [height (px 685)])
  ((class row)
   [width (px 1178)]
   [height (px 319)])
  ((id row-2)
   [margin-top (px 48)])
  ((class card)
   [width (px 566)]
   [height (px 319)]
   [background-color (rgb 0 0 255)])
  ((class card-left)
   [float left])
  ((class card-right)
   [float right]
   [width (px 567)])
  ((id footer)
   [clear both]
   [height (px 228)]
   [text-align center])
  ((desc (id footer) (tag p))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 105)]
   [font-size (px 17)]
   [line-height (px 24)]
   [color (rgb 153 153 153)])
  ((id back-to-top)
   [position absolute]
   [left (px 1180)]
   [top (px 620)]
   [width (px 60)]
   [height (px 60)]
   [background-color (rgb 51 51 238)]))

(define-fonts p12256_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [19 "Arial, sans-serif" 700 normal 16 3 2 2 23]
  [19 "Arial, sans-serif" 400 normal 16 3 2 2 23]
  [72 "Georgia, serif" 700 italic 63.5 8.5 13.5 13.5 99]
  [17 "Arial, sans-serif" 400 normal 14.5 2.5 1.5 1.5 20])

(define-browser p12256_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p12256_v2
  ([html :num 0]
   ([head :num 1]
    ([meta :num 2])
    ([title :num 3])
    ([style :num 4]))
   ([body :num 5]
    ([div :num 6 :id header]
     ([div :num 7 :id nav]
      ([span :num 8 :id nav-item-1 :class (nav-item)] "Work")
      ([span :num 9 :id nav-item-2 :class (nav-item)] "Info")
      ([span :num 10 :id nav-item-3 :class (nav-item)] "Contact")) " "
     ([div :num 11 :id logo]
      ([span :num 12 :id logo-line-1] "Laura")
      ([span :num 13 :id logo-line-2] "Fisher")))
    ([div :num 14 :id grid]
     ([div :num 15 :id row-1 :class (row)]
      ([div :num 16 :id card-1 :class (card card-left)]) " "
      ([div :num 17 :id card-2 :class (card card-right)]))
     ([div :num 18 :id row-2 :class (row)]
      ([div :num 19 :id card-3 :class (card card-left)]) " "
      ([div :num 20 :id card-4 :class (card card-right)])))
    ([div :num 21 :id footer]
     ([p :num 22] "Powered by Adobe Portfolio"))
    ([div :num 23 :id back-to-top]))))

(define-layout p12256_v2 (p12256_v2 p12256_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1268 :h 1114 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 1114 :elt 5]
    ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 6]
     ([BLOCK :x 51 :y 88 :w 300 :h 24 :elt 7]
      ([LINE]
       ([INLINE :x 51 :y 88 :w 943/20 :h 24 :elt 8]
        ([LINE]
         ([TEXT :x 51 :y 88.5 :w 943/20 :h 23 :text "Work"])))
       ([INLINE :x 2403/20 :y 88 :w 31.7 :h 24 :elt 9]
        ([LINE]
         ([TEXT :x 2403/20 :y 88.5 :w 31.7 :h 23 :text "Info"])))
       ([INLINE :x 3477/20 :y 88 :w 3929/60 :h 24 :elt 10]
        ([LINE]
         ([TEXT :x 3477/20 :y 88.5 :w 3929/60 :h 23 :text "Contact"])))))
     ([BLOCK :x 555 :y 24 :w 270 :h 150 :elt 11]
      ([BLOCK :x 555 :y 24 :w 270 :h 70 :elt 12]
       ([LINE]
        ([TEXT :x 633 :y 9.5 :w 3443/15 :h 99 :text "Laura"])))
      ([BLOCK :x 555 :y 94 :w 270 :h 70 :elt 13]
       ([LINE]
        ([TEXT :x 555 :y 79.5 :w 13957/60 :h 99 :text "Fisher"])))))
    ([BLOCK :x 51 :y 200 :w 1178 :h 685 :elt 14]
     ([BLOCK :x 51 :y 200 :w 1178 :h 319 :elt 15]
      ([BLOCK :x 51 :y 200 :w 566 :h 319 :elt 16])
      ([BLOCK :x 662 :y 200 :w 567 :h 319 :elt 17]))
     ([BLOCK :x 51 :y 567 :w 1178 :h 319 :elt 18]
      ([BLOCK :x 51 :y 567 :w 566 :h 319 :elt 19])
      ([BLOCK :x 662 :y 567 :w 567 :h 319 :elt 20])))
    ([BLOCK :x 0 :y 886 :w 1280 :h 228 :elt 21]
     ([BLOCK :x 0 :y 886 :w 1280 :h 129 :elt 22]
      ([LINE]
       ([TEXT :x 1604/3 :y 993 :w 632/3 :h 20 :text "Powered by Adobe Portfolio"]))))
    ([BLOCK :x 1180 :y 620 :w 60 :h 60 :elt 23])))))

(define-problem p12256_v2
  :title "Laura Fisher"
  :url "file://<REPO>/data/pages/p12256_v2/p12256_v2.html"
  :sheets firefox p12256_v2
  :fonts p12256_v2
  :layouts p12256_v2
  :features css:position css:font-size css:float css:clear display:inline-block empty-text float:2)

