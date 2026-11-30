;; From file://<REPO>/data/pages/p16032_v1/p16032_v1.html

(define-stylesheet p16032_v1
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
   [color (rgb 58 70 80)])
  ((tag a)
   [color (rgb 58 147 224)]
   #;[text-decoration-line none]
   #;[text-decoration-style solid]
   #;[text-decoration-color currentcolor]
   #;[text-decoration-thickness auto])
  ((id page)
   [width (px 1152)]
   [margin-top (px 0)]
   [margin-right auto]
   [margin-bottom (px 0)]
   [margin-left auto]
   [padding-top (px 0)]
   [padding-right (px 0)]
   [padding-bottom (px 0)]
   [padding-left (px 0)])
  ((id header)
   [height (px 155)]
   [border-bottom-width (px 4)]
   [border-bottom-style solid]
   #;[border-bottom-color (rgb 255 255 255)]
   [position relative])
  ((id logo)
   [position absolute]
   [left (px 0)]
   [top (px 34)]
   [width (px 300)]
   [height (px 26)]
   [font-size (px 20)]
   [font-weight bold]
   [line-height (px 26)])
  ((id nav)
   [position absolute]
   [right (px 0)]
   [top (px 34)]
   [width (px 640)]
   [height (px 28)])
  ((class nav-item)
   [float right]
   [margin-left (px 34)]
   [height (px 28)]
   [font-size (px 20)]
   [line-height (px 28)]
   [font-weight bold]
   [color (rgb 58 147 224)])
  ((id footer-top)
   [padding-top (px 66)]
   [height (px 560)])
  ((id contact-col)
   [float left]
   [width (px 614)])
  ((id popular-col)
   [float left]
   [width (px 232)])
  ((id important-col)
   [float left]
   [width (px 232)])
  ((id contact-title)
   [font-size (px 38)]
   [font-weight bold]
   [margin-top (px 0)]
   [margin-right (px 0)]
   [margin-bottom (px 30)]
   [margin-left (px 0)]
   [line-height (px 50)]
   [height (px 50)])
  ((class contact-line)
   [font-size (px 20)]
   [line-height (px 30)]
   [height (px 30)])
  ((id address-title)
   [font-size (px 22)]
   [font-weight bold]
   [margin-top (px 68)]
   [margin-right (px 0)]
   [margin-bottom (px 14)]
   [margin-left (px 0)]
   [line-height (px 28)]
   [height (px 28)])
  ((class address-line)
   [font-size (px 22)]
   [line-height (px 30)]
   [height (px 30)])
  ((class col-title)
   [font-size (px 22)]
   [font-weight bold]
   [margin-top (px 8)]
   [margin-right (px 0)]
   [margin-bottom (px 28)]
   [margin-left (px 0)]
   [line-height (px 28)]
   [height (px 28)])
  ((class link-line)
   [font-size (px 20)]
   [line-height (px 26)]
   [height (px 26)])
  ((id copyright)
   [clear both]
   [padding-bottom (px 50)])
  ((class copy-line)
   [font-size (px 17)]
   [line-height (px 26)]
   [height (px 26)]))

(define-fonts p16032_v1
  [16 "serif" 400 normal 14.5 1.5 3.5 3.5 23]
  [16 "Arial, sans-serif" 400 normal 13.5 2.5 1.5 1.5 19]
  [20 "Arial, sans-serif" 700 normal 17 3 2 2 24]
  [38 "Arial, sans-serif" 700 normal 32 6 3 3 44]
  [20 "Arial, sans-serif" 400 normal 17 3 2 2 24]
  [22 "Arial, sans-serif" 700 normal 18.5 3.5 1.5 1.5 25]
  [22 "Arial, sans-serif" 400 normal 18.5 3.5 1.5 1.5 25]
  [17 "Arial, sans-serif" 400 normal 14.5 2.5 1.5 1.5 20])

(define-browser p16032_v1
  :matched true
  :w 1280
  :h 890
  :fs 16
  :fsm 12
  :scrollw 12)

(define-document p16032_v1
  ([html :num 0]
   ([head :num 1]
    ([style :num 2]))
   ([body :num 3]
    ([div :num 4 :id page]
     ([div :num 5 :id header]
      ([div :num 6 :id logo] "FAIRBURN PRIMARY") " "
      ([div :num 7 :id nav]
       ([div :num 8 :id nav-item-4 :class (nav-item)]
        ([a :num 9] "Information for Parents")) " "
       ([div :num 10 :id nav-item-3 :class (nav-item)]
        ([a :num 11] "Our Team")) " "
       ([div :num 12 :id nav-item-2 :class (nav-item)]
        ([a :num 13] "Our School")) " "
       ([div :num 14 :id nav-item-1 :class (nav-item)]
        ([a :num 15] "Home"))))
     ([div :num 16 :id footer-top]
      ([div :num 17 :id contact-col]
       ([div :num 18 :id contact-title] "Get in touch")
       ([div :num 19 :id contact-list]
        ([div :num 20 :id contact-line-1 :class (contact-line)] "• Contact: "
         ([b :num 21] "[NAME REDACTED]"))
        ([div :num 22 :id contact-line-2 :class (contact-line)] "• Email: "
         ([b :num 23]
          ([a :num 24] "[EMAIL REDACTED]")))
        ([div :num 25 :id contact-line-3 :class (contact-line)] "• Phone: "
         ([b :num 26]
          ([a :num 27] "[PHONE REDACTED]")))
        ([div :num 28 :id contact-line-4 :class (contact-line)] "• Mobile: "
         ([b :num 29]
          ([a :num 30] "[PHONE REDACTED]"))))
       ([div :num 31 :id address-title] "Our Address")
       ([div :num 32 :id address]
        ([div :num 33 :id address-line-1 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 34 :id address-line-2 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 35 :id address-line-3 :class (address-line)] "Fairburn,")
        ([div :num 36 :id address-line-4 :class (address-line)] "[ADDRESS REDACTED]")
        ([div :num 37 :id address-line-5 :class (address-line)] "Opening times: 9-3.30pm (32.5 hours)")
        ([div :num 38 :id address-line-6 :class (address-line)] "School Office hours: 8.45am- 4pm"))) " "
      ([div :num 39 :id popular-col]
       ([div :num 40 :id popular-title :class (col-title)] "Popular pages")
       ([div :num 41 :id popular-links]
        ([div :num 42 :id popular-link-1 :class (link-line)]
         ([a :num 43] "Teaching Staff"))
        ([div :num 44 :id popular-link-2 :class (link-line)]
         ([a :num 45] "School Governors"))
        ([div :num 46 :id popular-link-3 :class (link-line)]
         ([a :num 47] "News"))
        ([div :num 48 :id popular-link-4 :class (link-line)]
         ([a :num 49] "Events")))) " "
      ([div :num 50 :id important-col]
       ([div :num 51 :id important-title :class (col-title)] "Important links")
       ([div :num 52 :id important-links]
        ([div :num 53 :id important-link-1 :class (link-line)]
         ([a :num 54] "Privacy Policy"))
        ([div :num 55 :id important-link-2 :class (link-line)]
         ([a :num 56] "Contact Us")))))
     ([div :num 57 :id copyright]
      ([div :num 58 :id copy-line-1 :class (copy-line)] "All Content © Fairburn Primary 2023 . All applicable rights reserved.")
      ([div :num 59 :id copy-line-2 :class (copy-line)] "Site design & development by "
       ([a :num 60] "Internet inspired") " ."))))))

(define-layout p16032_v1 (p16032_v1 p16032_v1)
 ([VIEW :w 1280]
  ([BLOCK :x 0 :y 0 :w 1280 :h 887 :elt 0]
   ([BLOCK :x 0 :y 0 :w 1280 :h 887 :elt 3]
    ([BLOCK :x 64 :y 0 :w 1152 :h 887 :elt 4]
     ([BLOCK :x 64 :y 0 :w 1152 :h 159 :elt 5]
      ([BLOCK :x 64 :y 34 :w 300 :h 26 :elt 6]
       ([LINE]
        ([TEXT :x 64 :y 35 :w 200.4 :h 24 :text "FAIRBURN PRIMARY"])))
      ([BLOCK :x 576 :y 34 :w 640 :h 28 :elt 7]
       ([BLOCK :x 994.9 :y 34 :w 221.1 :h 28 :elt 8]
        ([LINE]
         ([INLINE :x 994.9 :y 36 :w 221.1 :h 24 :elt 9]
          ([TEXT :x 994.9 :y 36 :w 221.1 :h 24 :text "Information for Parents"]))))
       ([BLOCK :x 17381/20 :y 34 :w 1837/20 :h 28 :elt 10]
        ([LINE]
         ([INLINE :x 17381/20 :y 36 :w 1837/20 :h 24 :elt 11]
          ([TEXT :x 17381/20 :y 36 :w 1837/20 :h 24 :text "Our Team"]))))
       ([BLOCK :x 727.3 :y 34 :w 431/4 :h 28 :elt 12]
        ([LINE]
         ([INLINE :x 727.3 :y 36 :w 431/4 :h 24 :elt 13]
          ([TEXT :x 727.3 :y 36 :w 431/4 :h 24 :text "Our School"]))))
       ([BLOCK :x 9566/15 :y 34 :w 1667/30 :h 28 :elt 14]
        ([LINE]
         ([INLINE :x 9566/15 :y 36 :w 1667/30 :h 24 :elt 15]
          ([TEXT :x 9566/15 :y 36 :w 1667/30 :h 24 :text "Home"]))))))
     ([BLOCK :x 64 :y 159 :w 1152 :h 626 :elt 16]
      ([BLOCK :x 64 :y 225 :w 614 :h 490 :elt 17]
       ([BLOCK :x 64 :y 225 :w 614 :h 50 :elt 18]
        ([LINE]
         ([TEXT :x 64 :y 228 :w 6649/30 :h 44 :text "Get in touch"])))
       ([BLOCK :x 64 :y 305 :w 614 :h 120 :elt 19]
        ([BLOCK :x 64 :y 305 :w 614 :h 30 :elt 20]
         ([LINE]
          ([TEXT :x 64 :y 308 :w 1851/20 :h 24 :text "• Contact: "])
          ([INLINE :x 3131/20 :y 308 :w 2267/12 :h 24 :elt 21]
           ([TEXT :x 3131/20 :y 308 :w 2267/12 :h 24 :text "[NAME REDACTED]"]))))
        ([BLOCK :x 64 :y 335 :w 614 :h 30 :elt 22]
         ([LINE]
          ([TEXT :x 64 :y 338 :w 221/3 :h 24 :text "• Email: "])
          ([INLINE :x 413/3 :y 338 :w 5767/30 :h 24 :elt 23]
           ([INLINE :x 413/3 :y 338 :w 5767/30 :h 24 :elt 24]
            ([TEXT :x 413/3 :y 338 :w 5767/30 :h 24 :text "[EMAIL REDACTED]"])))))
        ([BLOCK :x 64 :y 365 :w 614 :h 30 :elt 25]
         ([LINE]
          ([TEXT :x 64 :y 368 :w 1629/20 :h 24 :text "• Phone: "])
          ([INLINE :x 2909/20 :y 368 :w 3017/15 :h 24 :elt 26]
           ([INLINE :x 2909/20 :y 368 :w 3017/15 :h 24 :elt 27]
            ([TEXT :x 2909/20 :y 368 :w 3017/15 :h 24 :text "[PHONE REDACTED]"])))))
        ([BLOCK :x 64 :y 395 :w 614 :h 30 :elt 28]
         ([LINE]
          ([TEXT :x 64 :y 398 :w 2477/30 :h 24 :text "• Mobile: "])
          ([INLINE :x 4397/30 :y 398 :w 3017/15 :h 24 :elt 29]
           ([INLINE :x 4397/30 :y 398 :w 3017/15 :h 24 :elt 30]
            ([TEXT :x 4397/30 :y 398 :w 3017/15 :h 24 :text "[PHONE REDACTED]"]))))))
       ([BLOCK :x 64 :y 493 :w 614 :h 28 :elt 31]
        ([LINE]
         ([TEXT :x 64 :y 494.5 :w 533/4 :h 25 :text "Our Address"])))
       ([BLOCK :x 64 :y 535 :w 614 :h 180 :elt 32]
        ([BLOCK :x 64 :y 535 :w 614 :h 30 :elt 33]
         ([LINE]
          ([TEXT :x 64 :y 537.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 565 :w 614 :h 30 :elt 34]
         ([LINE]
          ([TEXT :x 64 :y 567.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 595 :w 614 :h 30 :elt 35]
         ([LINE]
          ([TEXT :x 64 :y 597.5 :w 2641/30 :h 25 :text "Fairburn,"])))
        ([BLOCK :x 64 :y 625 :w 614 :h 30 :elt 36]
         ([LINE]
          ([TEXT :x 64 :y 627.5 :w 7369/30 :h 25 :text "[ADDRESS REDACTED]"])))
        ([BLOCK :x 64 :y 655 :w 614 :h 30 :elt 37]
         ([LINE]
          ([TEXT :x 64 :y 657.5 :w 22307/60 :h 25 :text "Opening times: 9-3.30pm (32.5 hours)"])))
        ([BLOCK :x 64 :y 685 :w 614 :h 30 :elt 38]
         ([LINE]
          ([TEXT :x 64 :y 687.5 :w 6669/20 :h 25 :text "School Office hours: 8.45am- 4pm"])))))
      ([BLOCK :x 678 :y 225 :w 232 :h 168 :elt 39]
       ([BLOCK :x 678 :y 233 :w 232 :h 28 :elt 40]
        ([LINE]
         ([TEXT :x 678 :y 234.5 :w 4547/30 :h 25 :text "Popular pages"])))
       ([BLOCK :x 678 :y 289 :w 232 :h 104 :elt 41]
        ([BLOCK :x 678 :y 289 :w 232 :h 26 :elt 42]
         ([LINE]
          ([INLINE :x 678 :y 290 :w 379/3 :h 24 :elt 43]
           ([TEXT :x 678 :y 290 :w 379/3 :h 24 :text "Teaching Staff"]))))
        ([BLOCK :x 678 :y 315 :w 232 :h 26 :elt 44]
         ([LINE]
          ([INLINE :x 678 :y 316 :w 4801/30 :h 24 :elt 45]
           ([TEXT :x 678 :y 316 :w 4801/30 :h 24 :text "School Governors"]))))
        ([BLOCK :x 678 :y 341 :w 232 :h 26 :elt 46]
         ([LINE]
          ([INLINE :x 678 :y 342 :w 3001/60 :h 24 :elt 47]
           ([TEXT :x 678 :y 342 :w 3001/60 :h 24 :text "News"]))))
        ([BLOCK :x 678 :y 367 :w 232 :h 26 :elt 48]
         ([LINE]
          ([INLINE :x 678 :y 368 :w 3667/60 :h 24 :elt 49]
           ([TEXT :x 678 :y 368 :w 3667/60 :h 24 :text "Events"]))))))
      ([BLOCK :x 910 :y 225 :w 232 :h 116 :elt 50]
       ([BLOCK :x 910 :y 233 :w 232 :h 28 :elt 51]
        ([LINE]
         ([TEXT :x 910 :y 234.5 :w 157.7 :h 25 :text "Important links"])))
       ([BLOCK :x 910 :y 289 :w 232 :h 52 :elt 52]
        ([BLOCK :x 910 :y 289 :w 232 :h 26 :elt 53]
         ([LINE]
          ([INLINE :x 910 :y 290 :w 1867/15 :h 24 :elt 54]
           ([TEXT :x 910 :y 290 :w 1867/15 :h 24 :text "Privacy Policy"]))))
        ([BLOCK :x 910 :y 315 :w 232 :h 26 :elt 55]
         ([LINE]
          ([INLINE :x 910 :y 316 :w 98.9 :h 24 :elt 56]
           ([TEXT :x 910 :y 316 :w 98.9 :h 24 :text "Contact Us"])))))))
     ([BLOCK :x 64 :y 785 :w 1152 :h 102 :elt 57]
      ([BLOCK :x 64 :y 785 :w 1152 :h 26 :elt 58]
       ([LINE]
        ([TEXT :x 64 :y 788 :w 15311/30 :h 20 :text "All Content © Fairburn Primary 2023 . All applicable rights reserved."])))
      ([BLOCK :x 64 :y 811 :w 1152 :h 26 :elt 59]
       ([LINE]
        ([TEXT :x 64 :y 814 :w 4591/20 :h 20 :text "Site design & development by "])
        ([INLINE :x 5871/20 :y 814 :w 1828/15 :h 20 :elt 60]
         ([TEXT :x 5871/20 :y 814 :w 1828/15 :h 20 :text "Internet inspired"]))
        ([TEXT :x 4985/12 :y 814 :w 283/30 :h 20 :text " ."])))))))))

(define-problem p16032_v1
  :title ""
  :url "file://<REPO>/data/pages/p16032_v1/p16032_v1.html"
  :sheets firefox p16032_v1
  :fonts p16032_v1
  :layouts p16032_v1
  :features css:position css:font-size css:float css:clear empty-text float:4)

