;; From file://<REPO>/data/pages/p8699_v1/p8699_v1.html

(define-stylesheet p8699_v1
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 255 255 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]
   [font-family "Arial, sans-serif"]
   [color (rgb 0 0 0)])
  ((id page)
   [position relative]
   [width (px 1280)]
   [height (px 720)])
  ((id header)
   [position absolute]
   [left (px 0)]
   [top (px 0)]
   [width (px 1280)]
   [height (px 130)])
  ((id logo)
   [position absolute]
   [left (px 41)]
   [top (px 4)]
   [width (px 200)]
   [height (px 116)]
   [background-color (rgb 0 0 255)])
  ((id title-small)
   [position absolute]
   [left (px 266)]
   [top (px 0)]
   [font-family "Georgia, serif"]
   [font-size (px 58)]
   [line-height (px 64)]
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-weight normal]
   #;[text-wrap-mode nowrap]
   #;[white-space-collapse collapse])
  ((id title-large)
   [position absolute]
   [left (px 60)]
   [top (px 36)]
   [font-family "Georgia, serif"]
   [font-size (px 76)]
   [line-height (px 80)]
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [font-weight normal]
   #;[text-wrap-mode nowrap]
   #;[white-space-collapse collapse])
  ((id nav)
   [position absolute]
   [left (px 41)]
   [top (px 140)]
   [width (px 580)]
   [height (px 65)]
   [background-color (rgb 0 0 0)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((class nav-item)
   [position absolute]
   [top (px 0)]
   [height (px 65)]
   [line-height (px 65)]
   [color (rgb 238 238 238)]
   [font-size (px 18)])
  ((id nav-item-1)
   [left (px 35)])
  ((id nav-item-2)
   [left (px 161)])
  ((id nav-item-3)
   [left (px 292)])
  ((id nav-item-4)
   [left (px 442)])
  ((id main)
   [position absolute]
   [left (px 90)]
   [top (px 270)]
   [width (px 512)])
  ((desc (id main) (tag h2))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 22)]
   [margin-left (px 0)]
   [font-size (px 21)]
   [line-height (px 30)]
   [font-weight bold])
  ((desc (id main) (tag p))
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 22)]
   [margin-left (px 0)]
   [font-size (px 16)]
   [line-height (px 22.5)]
   [font-weight bold])
  ((desc (id main) (and (tag p) (class gap)))
   [margin-top (px 45)])
  ((id hero-image)
   [position absolute]
   [left (px 720)]
   [top (px 305)]
   [width (px 450)]
   [height (px 300)]
   [background-color (rgb 0 0 255)]))

(define-fonts p8699_v1
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [58 "Georgia, serif" 400 normal 51.5 6.5 10.5 10.5 79]
  [76 "Georgia, serif" 400 normal 67.5 8.5 14.5 14.5 105]
  [18 "Arial, sans-serif" 400 normal 15.5 2.5 1.5 1.5 21]
  [21 "Arial, sans-serif" 700 normal 18 3 2 2 25]
  [16 "Arial, sans-serif" 700 normal 13.5 2.5 1.5 1.5 19])

(define-browser p8699_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p8699_v1
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id page]
     ([div :num 5 :id header]
      ([div :num 6 :id logo]) " "
      ([h1 :num 7 :id title-small] "Richard Kissen & Associates") " "
      ([h1 :num 8 :id title-large] "Richard Kissen & Associates")) " "
     ([div :num 9 :id nav]
      ([div :num 10 :id nav-item-1 :class (nav-item)] "HOME") " "
      ([div :num 11 :id nav-item-2 :class (nav-item)] "ABOUT") " "
      ([div :num 12 :id nav-item-3 :class (nav-item)] "SERVICES") " "
      ([div :num 13 :id nav-item-4 :class (nav-item)] "RESOURCES")) " "
     ([div :num 14 :id main]
      ([h2 :num 15] "BOOKKEEPING")
      ([p :num 16] "At Richard Kissen & Associates, we administer and provide bookkeeping assistance to our small business clients. We use the most recent and innovative accounting software to do the tasks and provide weekly, monthly and quarterly reports to the clients.")
      ([p :num 17] "Our team would love to share our extensive knowledge and bookkeeping experience to help your business succeed.")
      ([p :num 18 :class (gap)] "Do you have questions or concerns about bookkeeping? Give us a call or stop by one of our office, we'd love to start helping you today.")) " "
     ([div :num 19 :id hero-image])))))

(define-layout p8699_v1 (p8699_v1 p8699_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 720 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 720 :elt 3]
    ([BLOCK :x 0 :y 0 :w 1280 :h 720 :elt 4]
     ([BLOCK :x 0 :y 0 :w 1280 :h 130 :elt 5]
      ([BLOCK :x 41 :y 4 :w 200 :h 116 :elt 6])
      ([BLOCK :x 266 :y 0 :w 23093/30 :h 64 :elt 7]
       ([LINE]
        ([TEXT :x 266 :y -7.5 :w 23093/30 :h 79 :text "Richard Kissen & Associates" :features exclusion-zone])))
      ([BLOCK :x 60 :y 36 :w 4035/4 :h 80 :elt 8]
       ([LINE]
        ([TEXT :x 60 :y 23.5 :w 4035/4 :h 105 :text "Richard Kissen & Associates"]))))
     ([BLOCK :x 41 :y 140 :w 580 :h 65 :elt 9]
      ([BLOCK :x 76 :y 140 :w 54 :h 65 :elt 10]
       ([LINE]
        ([TEXT :x 76 :y 162 :w 54 :h 21 :text "HOME"])))
      ([BLOCK :x 202 :y 140 :w 62 :h 65 :elt 11]
       ([LINE]
        ([TEXT :x 202 :y 162 :w 62 :h 21 :text "ABOUT"])))
      ([BLOCK :x 333 :y 140 :w 272/3 :h 65 :elt 12]
       ([LINE]
        ([TEXT :x 333 :y 162 :w 272/3 :h 21 :text "SERVICES"])))
      ([BLOCK :x 483 :y 140 :w 114 :h 65 :elt 13]
       ([LINE]
        ([TEXT :x 483 :y 162 :w 114 :h 21 :text "RESOURCES"]))))
     ([BLOCK :x 90 :y 270 :w 512 :h 343.5 :elt 14]
      ([BLOCK :x 90 :y 270 :w 512 :h 30 :elt 15]
       ([LINE]
        ([TEXT :x 90 :y 272.5 :w 157.5 :h 25 :text "BOOKKEEPING"])))
      ([BLOCK :x 90 :y 322 :w 512 :h 90 :elt 16]
       ([LINE]
        ([TEXT :x 90 :y 1295/4 :w 27211/60 :h 19 :text "At Richard Kissen & Associates, we administer and provide " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 1385/4 :w 7532/15 :h 19 :text "bookkeeping assistance to our small business clients. We use the " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 1475/4 :w 5815/12 :h 19 :text "most recent and innovative accounting software to do the tasks " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 1565/4 :w 9811/20 :h 19 :text "and provide weekly, monthly and quarterly reports to the clients."])))
      ([BLOCK :x 90 :y 434 :w 512 :h 45 :elt 17]
       ([LINE]
        ([TEXT :x 90 :y 1743/4 :w 451.7 :h 19 :text "Our team would love to share our extensive knowledge and " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 1833/4 :w 8589/20 :h 19 :text "bookkeeping experience to help your business succeed."])))
      ([BLOCK :x 90 :y 524 :w 512 :h 67.5 :elt 18]
       ([LINE]
        ([TEXT :x 90 :y 2103/4 :w 30457/60 :h 19 :text "Do you have questions or concerns about bookkeeping? Give us a " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 2193/4 :w 9429/20 :h 19 :text "call or stop by one of our office, we'd love to start helping you " :br ]))
       ([LINE]
        ([TEXT :x 90 :y 2283/4 :w 689/15 :h 19 :text "today."]))))
     ([BLOCK :x 720 :y 305 :w 450 :h 300 :elt 19]))))))

(define-problem p8699_v1
  :title ""
  :url "file://<REPO>/data/pages/p8699_v1/p8699_v1.html"
  :sheets firefox p8699_v1
  :fonts p8699_v1
  :layouts p8699_v1
  :features css:position css:font-size empty-text float:0 exclusion-zone)

