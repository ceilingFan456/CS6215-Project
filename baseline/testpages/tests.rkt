;; From file://<REPO>/baseline/testpages/gap.html

(define-stylesheet gap
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)])
  ((id a)
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 204 204 204)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id b)
   [margin-top (px 20)]
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 153 204 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]))

(define-fonts gap
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23])

(define-browser gap
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document gap
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id a] "A")
    ([div :num 5 :id b] "B"))))

(define-layout gap (gap gap)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 220 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 220 :elt 3]
    ([BLOCK :x 0 :y 0 :w 200 :h 100 :elt 4]
     ([LINE]
      ([TEXT :x 0 :y 0 :w 677/60 :h 23 :text "A"])))
    ([BLOCK :x 0 :y 120 :w 200 :h 100 :elt 5]
     ([LINE]
      ([TEXT :x 0 :y 120 :w 157/15 :h 23 :text "B"])))))))

(define-problem gap
  :title ""
  :url "file://<REPO>/baseline/testpages/gap.html"
  :sheets firefox gap
  :fonts gap
  :layouts gap
  :features float:0)

;; From file://<REPO>/baseline/testpages/overlap50.html

(define-stylesheet overlap50
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)])
  ((id a)
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 204 204 204)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id b)
   [position relative]
   [top (px -50)]
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 153 204 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]))

(define-fonts overlap50
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23])

(define-browser overlap50
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document overlap50
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id a] "A")
    ([div :num 5 :id b] "B"))))

(define-layout overlap50 (overlap50 overlap50)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 3]
    ([BLOCK :x 0 :y 0 :w 200 :h 100 :elt 4]
     ([LINE]
      ([TEXT :x 0 :y 0 :w 677/60 :h 23 :text "A"])))
    ([BLOCK :x 0 :y 50 :w 200 :h 100 :elt 5]
     ([LINE]
      ([TEXT :x 0 :y 50 :w 157/15 :h 23 :text "B"])))))))

(define-problem overlap50
  :title ""
  :url "file://<REPO>/baseline/testpages/overlap50.html"
  :sheets firefox overlap50
  :fonts overlap50
  :layouts overlap50
  :features css:position float:0)

;; From file://<REPO>/baseline/testpages/sidebar.html

(define-stylesheet sidebar
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)])
  ((id side)
   [float left]
   [width (px 300)]
   [height (px 200)]
   [background-color (rgb 204 204 204)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id main)
   [margin-left (% 40)]
   [height (px 200)]
   [background-color (rgb 153 204 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]))

(define-fonts sidebar
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23])

(define-browser sidebar
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document sidebar
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id side] "Sidebar")
    ([div :num 5 :id main] "Main content"))))

(define-layout sidebar (sidebar sidebar)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 3]
    ([BLOCK :x 0 :y 0 :w 300 :h 200 :elt 4]
     ([LINE]
      ([TEXT :x 0 :y 0 :w 1171/20 :h 23 :text "Sidebar"])))
    ([BLOCK :x 512 :y 0 :w 768 :h 200 :elt 5]
     ([LINE]
      ([TEXT :x 512 :y 0 :w 607/6 :h 23 :text "Main content"])))))))

(define-problem sidebar
  :title ""
  :url "file://<REPO>/baseline/testpages/sidebar.html"
  :sheets firefox sidebar
  :fonts sidebar
  :layouts sidebar
  :features css:float float:1)

;; From file://<REPO>/baseline/testpages/touch.html

(define-stylesheet touch
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)])
  ((id a)
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 204 204 204)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box])
  ((id b)
   [width (px 200)]
   [height (px 100)]
   [background-color (rgb 153 204 255)]
   #;[background-position-x (% 0)]
   #;[background-position-y (% 0)]
   #;[background-repeat repeat]
   #;[background-attachment scroll]
   #;[background-image none]
   #;[background-size auto]
   #;[background-origin padding-box]
   #;[background-clip border-box]))

(define-fonts touch
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23])

(define-browser touch
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document touch
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id a] "A")
    ([div :num 5 :id b] "B"))))

(define-layout touch (touch touch)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 200 :elt 3]
    ([BLOCK :x 0 :y 0 :w 200 :h 100 :elt 4]
     ([LINE]
      ([TEXT :x 0 :y 0 :w 677/60 :h 23 :text "A"])))
    ([BLOCK :x 0 :y 100 :w 200 :h 100 :elt 5]
     ([LINE]
      ([TEXT :x 0 :y 100 :w 157/15 :h 23 :text "B"])))))))

(define-problem touch
  :title ""
  :url "file://<REPO>/baseline/testpages/touch.html"
  :sheets firefox touch
  :fonts touch
  :layouts touch
  :features float:0)

