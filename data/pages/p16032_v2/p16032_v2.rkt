;; From file://<REPO>/data/pages/p16032_v2/p16032_v2.html

(define-stylesheet p16032_v2
  ((tag body)
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 0)]
   [margin-left (px 0)]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)]
   [background-color (rgb 239 247 254)]
   [font-family "Arial, sans-serif"]
   [color (rgb 58 71 80)])
  ((tag a)
   [color (rgb 45 143 224)]
   #;[text-decoration-line none]
   #;[text-decoration-style solid]
   #;[text-decoration-color currentcolor]
   #;[text-decoration-thickness auto])
  ((id page)
   [width (px 1152)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto])
  ((id header)
   [height (px 121)]
   [padding-top (px 34)]
   [border-bottom-width (px 3)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 255 255 255)])
  ((id logo)
   [float left]
   [width (px 300)]
   [height (px 28)]
   [font-size (px 20)]
   [font-weight bold]
   [color (rgb 58 71 80)]
   [line-height (px 28)])
  ((id nav)
   [float right]
   [width (px 700)]
   [height (px 28)])
  ((class nav-item)
   [float right]
   [margin-left (px 34)]
   [height (px 28)]
   [font-size (px 20)]
   [font-weight bold]
   [color (rgb 45 143 224)]
   [line-height (px 28)])
  ((id footer-top)
   [padding-top (px 70)]
   [height (px 660)])
  ((id contact-col)
   [float left]
   [width (px 614)])
  ((id contact-title)
   [font-size (px 38)]
   [font-weight bold]
   [line-height (px 46)]
   [height (px 46)])
  ((id contact-list)
   [margin-top (px 34)])
  ((class contact-item)
   [margin-left (px -18)]
   [font-size (px 20)]
   [line-height (px 30)]
   [height (px 30)])
  ((class strong)
   [font-weight bold])
  ((id address-block)
   [margin-top (px 64)])
  ((id address-title)
   [font-size (px 22)]
   [font-weight bold]
   [line-height (px 28)]
   [height (px 28)]
   [margin-bottom (px 14)])
  ((class address-line)
   [font-size (px 22)]
   [line-height (px 30)]
   [height (px 30)])
  ((id popular-col)
   [float left]
   [width (px 232)])
  ((id links-col)
   [float left]
   [width (px 200)])
  ((class col-title)
   [font-size (px 22)]
   [font-weight bold]
   [line-height (px 28)]
   [height (px 28)]
   [margin-bottom (px 30)])
  ((class col-link)
   [display block]
   [font-size (px 20)]
   [line-height (px 26)]
   [height (px 26)])
  ((id copyright)
   [margin-top (px 69)]
   [font-size (px 17)]
   [line-height (px 26)])
  ((class copyright-line)
   [height (px 26)]))

(define-fonts p16032_v2
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [20 "Arial, sans-serif" 700 normal 17 3 2 2 24]
  [38 "Arial, sans-serif" 700 normal 32 6 3 3 44]
  [20 "Arial, sans-serif" 400 normal 17 3 2 2 24]
  [22 "Arial, sans-serif" 700 normal 18.5 3.5 1.5 1.5 25]
  [22 "Arial, sans-serif" 400 normal 18.5 3.5 1.5 1.5 25]
  [17 "Arial, sans-serif" 400 normal 14.5 2.5 1.5 1.5 20])

(define-browser p16032_v2
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p16032_v2
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id page]
     ([div :num 5 :id header]
      ([div :num 6 :id logo] "FAIRBURN PRIMARY") " "
      ([div :num 7 :id nav]
       ([a :num 8 :id nav-item-4 :class (nav-item)] "Information for Parents") " "
       ([a :num 9 :id nav-item-3 :class (nav-item)] "Our Team") " "
       ([a :num 10 :id nav-item-2 :class (nav-item)] "Our School") " "
       ([a :num 11 :id nav-item-1 :class (nav-item)] "Home")))
     ([div :num 12 :id footer-top]
      ([div :num 13 :id contact-col]
       ([div :num 14 :id contact-title] "Get in touch")
       ([div :num 15 :id contact-list]
        ([div :num 16 :id contact-item-1 :class (contact-item)] "• Contact: "
         ([span :num 17 :class (strong)] "[NAME REDACTED]"))
        ([div :num 18 :id contact-item-2 :class (contact-item)] "• Email: "
         ([a :num 19 :class (strong)] "[EMAIL REDACTED]"))
        ([div :num 20 :id contact-item-3 :class (contact-item)] "• Phone: "
         ([a :num 21 :class (strong)] "[PHONE REDACTED]"))
        ([div :num 22 :id contact-item-4 :class (contact-item)] "• Mobile: "
         ([a :num 23 :class (strong)] "[PHONE REDACTED]")))
       ([div :num 24 :id address-block]
        ([div :num 25 :id address-title] "Our Address")
        ([div :num 26 :id address-line-1 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 27 :id address-line-2 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 28 :id address-line-3 :class (address-line)] "Fairburn,")
        ([div :num 29 :id address-line-4 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 30 :id address-line-5 :class (address-line)] "Opening times: 9-3.30pm (32.5 hours)")
        ([div :num 31 :id address-line-6 :class (address-line)] "School Office hours: 8.45am- 4pm"))
       ([div :num 32 :id copyright]
        ([div :num 33 :id copyright-line-1 :class (copyright-line)] "All Content (c) Fairburn Primary 2023. All applicable rights reserved.")
        ([div :num 34 :id copyright-line-2 :class (copyright-line)] "Site design and development by "
         ([a :num 35] "Internet inspired")))) " "
      ([div :num 36 :id popular-col]
       ([div :num 37 :id popular-title :class (col-title)] "Popular pages")
       ([a :num 38 :id popular-link-1 :class (col-link)] "Teaching Staff")
       ([a :num 39 :id popular-link-2 :class (col-link)] "School Governors")
       ([a :num 40 :id popular-link-3 :class (col-link)] "News")
       ([a :num 41 :id popular-link-4 :class (col-link)] "Events")) " "
      ([div :num 42 :id links-col]
       ([div :num 43 :id links-title :class (col-title)] "Important links")
       ([a :num 44 :id important-link-1 :class (col-link)] "Privacy Policy")
       ([a :num 45 :id important-link-2 :class (col-link)] "Contact Us")))))))

(define-layout p16032_v2 (p16032_v2 p16032_v2)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 888 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 888 :elt 3]
    ([BLOCK :x 64 :y 0 :w 1152 :h 888 :elt 4]
     ([BLOCK :x 64 :y 0 :w 1152 :h 158 :elt 5]
      ([BLOCK :x 64 :y 34 :w 300 :h 28 :elt 6]
       ([LINE]
        ([TEXT :x 64 :y 36 :w 200.4 :h 24 :text "FAIRBURN PRIMARY"])))
      ([BLOCK :x 516 :y 34 :w 700 :h 28 :elt 7]
       ([BLOCK :x 994.9 :y 34 :w 221.1 :h 28 :elt 8]
        ([LINE]
         ([TEXT :x 994.9 :y 36 :w 221.1 :h 24 :text "Information for Parents"])))
       ([BLOCK :x 17381/20 :y 34 :w 1837/20 :h 28 :elt 9]
        ([LINE]
         ([TEXT :x 17381/20 :y 36 :w 1837/20 :h 24 :text "Our Team"])))
       ([BLOCK :x 727.3 :y 34 :w 431/4 :h 28 :elt 10]
        ([LINE]
         ([TEXT :x 727.3 :y 36 :w 431/4 :h 24 :text "Our School"])))
       ([BLOCK :x 9566/15 :y 34 :w 1667/30 :h 28 :elt 11]
        ([LINE]
         ([TEXT :x 9566/15 :y 36 :w 1667/30 :h 24 :text "Home"])))))
     ([BLOCK :x 64 :y 158 :w 1152 :h 730 :elt 12]
      ([BLOCK :x 64 :y 228 :w 614 :h 607 :elt 13]
       ([BLOCK :x 64 :y 228 :w 614 :h 46 :elt 14]
        ([LINE]
         ([TEXT :x 64 :y 229 :w 6649/30 :h 44 :text "Get in touch"])))
       ([BLOCK :x 64 :y 308 :w 614 :h 120 :elt 15]
        ([BLOCK :x 46 :y 308 :w 632 :h 30 :elt 16]
         ([LINE]
          ([TEXT :x 46 :y 311 :w 98.1 :h 24 :text "• Contact: "])
          ([INLINE :x 144.1 :y 311 :w 2267/12 :h 24 :elt 17]
           ([TEXT :x 144.1 :y 311 :w 2267/12 :h 24 :text "[NAME REDACTED]"]))))
        ([BLOCK :x 46 :y 338 :w 632 :h 30 :elt 18]
         ([LINE]
          ([TEXT :x 46 :y 341 :w 4753/60 :h 24 :text "• Email: "])
          ([INLINE :x 7513/60 :y 341 :w 5767/30 :h 24 :elt 19]
           ([TEXT :x 7513/60 :y 341 :w 5767/30 :h 24 :text "[EMAIL REDACTED]"]))))
        ([BLOCK :x 46 :y 368 :w 632 :h 30 :elt 20]
         ([LINE]
          ([TEXT :x 46 :y 371 :w 87 :h 24 :text "• Phone: "])
          ([INLINE :x 133 :y 371 :w 3017/15 :h 24 :elt 21]
           ([TEXT :x 133 :y 371 :w 3017/15 :h 24 :text "[PHONE REDACTED]"]))))
        ([BLOCK :x 46 :y 398 :w 632 :h 30 :elt 22]
         ([LINE]
          ([TEXT :x 46 :y 401 :w 5287/60 :h 24 :text "• Mobile: "])
          ([INLINE :x 8047/60 :y 401 :w 3017/15 :h 24 :elt 23]
           ([TEXT :x 8047/60 :y 401 :w 3017/15 :h 24 :text "[PHONE REDACTED]"])))))
       ([BLOCK :x 64 :y 492 :w 614 :h 222 :elt 24]
        ([BLOCK :x 64 :y 492 :w 614 :h 28 :elt 25]
         ([LINE]
          ([TEXT :x 64 :y 493.5 :w 533/4 :h 25 :text "Our Address"])))
        ([BLOCK :x 64 :y 534 :w 614 :h 30 :elt 26]
         ([LINE]
          ([TEXT :x 64 :y 536.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 564 :w 614 :h 30 :elt 27]
         ([LINE]
          ([TEXT :x 64 :y 566.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 594 :w 614 :h 30 :elt 28]
         ([LINE]
          ([TEXT :x 64 :y 596.5 :w 2641/30 :h 25 :text "Fairburn,"])))
        ([BLOCK :x 64 :y 624 :w 614 :h 30 :elt 29]
         ([LINE]
          ([TEXT :x 64 :y 626.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 654 :w 614 :h 30 :elt 30]
         ([LINE]
          ([TEXT :x 64 :y 656.5 :w 22307/60 :h 25 :text "Opening times: 9-3.30pm (32.5 hours)"])))
        ([BLOCK :x 64 :y 684 :w 614 :h 30 :elt 31]
         ([LINE]
          ([TEXT :x 64 :y 686.5 :w 6669/20 :h 25 :text "School Office hours: 8.45am- 4pm"]))))
       ([BLOCK :x 64 :y 783 :w 614 :h 52 :elt 32]
        ([BLOCK :x 64 :y 783 :w 614 :h 26 :elt 33]
         ([LINE]
          ([TEXT :x 64 :y 786 :w 10259/20 :h 20 :text "All Content (c) Fairburn Primary 2023. All applicable rights reserved."])))
        ([BLOCK :x 64 :y 809 :w 614 :h 26 :elt 34]
         ([LINE]
          ([TEXT :x 64 :y 812 :w 7397/30 :h 20 :text "Site design and development by "])
          ([INLINE :x 9317/30 :y 812 :w 1828/15 :h 20 :elt 35]
           ([TEXT :x 9317/30 :y 812 :w 1828/15 :h 20 :text "Internet inspired"]))))))
      ([BLOCK :x 678 :y 228 :w 232 :h 162 :elt 36]
       ([BLOCK :x 678 :y 228 :w 232 :h 28 :elt 37]
        ([LINE]
         ([TEXT :x 678 :y 229.5 :w 4547/30 :h 25 :text "Popular pages"])))
       ([BLOCK :x 678 :y 286 :w 232 :h 26 :elt 38]
        ([LINE]
         ([TEXT :x 678 :y 287 :w 379/3 :h 24 :text "Teaching Staff"])))
       ([BLOCK :x 678 :y 312 :w 232 :h 26 :elt 39]
        ([LINE]
         ([TEXT :x 678 :y 313 :w 4801/30 :h 24 :text "School Governors"])))
       ([BLOCK :x 678 :y 338 :w 232 :h 26 :elt 40]
        ([LINE]
         ([TEXT :x 678 :y 339 :w 3001/60 :h 24 :text "News"])))
       ([BLOCK :x 678 :y 364 :w 232 :h 26 :elt 41]
        ([LINE]
         ([TEXT :x 678 :y 365 :w 3667/60 :h 24 :text "Events"]))))
      ([BLOCK :x 910 :y 228 :w 200 :h 110 :elt 42]
       ([BLOCK :x 910 :y 228 :w 200 :h 28 :elt 43]
        ([LINE]
         ([TEXT :x 910 :y 229.5 :w 157.7 :h 25 :text "Important links"])))
       ([BLOCK :x 910 :y 286 :w 200 :h 26 :elt 44]
        ([LINE]
         ([TEXT :x 910 :y 287 :w 1867/15 :h 24 :text "Privacy Policy"])))
       ([BLOCK :x 910 :y 312 :w 200 :h 26 :elt 45]
        ([LINE]
         ([TEXT :x 910 :y 313 :w 98.9 :h 24 :text "Contact Us"]))))))))))

(define-problem p16032_v2
  :title ""
  :url "file://<REPO>/data/pages/p16032_v2/p16032_v2.html"
  :sheets firefox p16032_v2
  :fonts p16032_v2
  :layouts p16032_v2
  :features css:float css:font-size empty-text float:4)

