#let accent = rgb("31568A")
#let accent-2 = rgb("2B7A78")
#let ink = rgb("1B3140")
#let dark = rgb("183A49")
#let muted = rgb("4C6167")
#let line-color = rgb("C9D6D6")
#let pale = rgb("EFF5F4")
#let pale-blue = rgb("F2F6FA")
#let gold = rgb("C59A45")

#let course-document(
  title: "数学算法三周自学课程",
  links: (),
  body,
) = {
  set page(
    paper: "a4",
    margin: (x: 16.6mm, top: 17.3mm, bottom: 16.5mm),
    header: context if counter(page).get().first() > 1 [
      #set text(size: 8.8pt, fill: muted)
      #title
      #h(1fr)
      #for (target, name) in links [
        #link(target)[#text(fill: accent)[#name]]
        #h(8pt)
      ]
      #v(-3pt)
      #line(length: 100%, stroke: 0.6pt + line-color)
    ],
    footer: context if counter(page).get().first() > 1 [
      #line(length: 100%, stroke: 0.6pt + line-color)
      #v(-2pt)
      #text(size: 8.7pt, fill: muted)[MATHEMATICAL ALGORITHMS #h(1fr) 算法自学 #h(12pt) #counter(page).display("1")]
    ],
  )
  set text(
    font: ("Libertinus Serif", "SimSun"),
    size: 11.7pt,
    fill: ink,
    lang: "zh",
    region: "CN",
  )
  set par(justify: true, leading: 1.05em, spacing: 1.08em)
  show strong: set text(
    font: ("Microsoft YaHei", "Libertinus Serif"),
    weight: "bold",
  )
  show heading.where(level: 1): it => block(above: 5pt, below: 14pt)[
    #text(
      font: "Microsoft YaHei",
      size: 20pt,
      weight: "bold",
      fill: dark,
      it.body,
    )
  ]
  show heading.where(level: 2): it => block(above: 15pt, below: 8pt)[
    #text(
      font: "Microsoft YaHei",
      size: 12.4pt,
      weight: "bold",
      fill: accent,
      it.body,
    )
  ]
  show heading.where(level: 3): it => block(above: 11pt, below: 6pt)[
    #text(
      font: "Microsoft YaHei",
      size: 10.8pt,
      weight: "bold",
      fill: accent-2,
      it.body,
    )
  ]
  show raw.where(block: true): it => block(
    width: 100%,
    inset: 10pt,
    fill: rgb("F3F7F8"),
    stroke: (left: 2pt + accent),
    radius: 1.5pt,
    it,
  )
  show figure.where(kind: image): it => block(above: 10pt, below: 10pt, breakable: false)[
    #it
  ]
  show figure.caption: it => block(above: 4pt, below: 10pt)[
    #set text(size: 9.2pt, fill: muted, font: "Microsoft YaHei")
    #it.body
  ]
  show math.equation.where(block: true): set block(above: 10pt, below: 10pt)
  body
}

#let cover(
  title: "",
  subtitle: "",
  volume: "",
  links: (),
) = {
  page(header: none, footer: none, margin: (x: 22mm, top: 24mm, bottom: 20mm))[
    #set text(font: ("Libertinus Serif", "SimSun"), lang: "zh", region: "CN")
    #v(20%)
    #align(center)[
      #line(length: 34%, stroke: 1.2pt + accent)
      #v(24pt)
      #text(
        font: "Microsoft YaHei",
        size: 27pt,
        weight: "bold",
        fill: dark,
        title,
      )
      #v(18pt)
      #text(font: "Microsoft YaHei", size: 13pt, fill: accent, subtitle)
      #v(16pt)
      #text(size: 11.4pt, fill: muted, volume)
      #v(34pt)
      #line(length: 20%, stroke: 0.6pt + line-color)
      #v(18pt)
      #for (target, name) in links [
        #link(target)[#text(fill: accent, font: "Microsoft YaHei", name)]
        #h(18pt)
      ]
      #v(54pt)
      #text(size: 9.5pt, fill: muted)[三周自学课程　/　从模型到算法　/　把计算结果变成可复核证据]
    ]
  ]
  pagebreak()
}

#let page-ref(target) = context {
  let number = counter(page).at(target).first()
  link(target)[#number]
}

#let note(title, body) = block(
  width: 100%,
  inset: (x: 11pt, y: 9pt),
  fill: pale,
  stroke: (left: 2pt + accent-2),
  radius: 1.5pt,
  above: 13pt,
  below: 10pt,
  breakable: false,
)[
  #set par(leading: 0.86em)
  #text(fill: accent-2, weight: "bold", size: 10pt, font: "Microsoft YaHei", title)
  #h(9pt)
  #body
]

#let warn(title, body) = block(
  width: 100%,
  inset: (x: 11pt, y: 9pt),
  fill: rgb("FFF8EA"),
  stroke: (left: 2pt + gold),
  radius: 1.5pt,
  above: 13pt,
  below: 10pt,
  breakable: false,
)[
  #set par(leading: 0.86em)
  #text(fill: gold.darken(25%), weight: "bold", size: 10pt, font: "Microsoft YaHei", title)
  #h(9pt)
  #body
]

#let code-card(title, body) = block(
  width: 100%,
  inset: 11pt,
  fill: rgb("F3F7F8"),
  stroke: 0.7pt + line-color,
  radius: 2pt,
  above: 10pt,
  below: 10pt,
  breakable: false,
)[
  #text(font: "Microsoft YaHei", weight: "bold", size: 10.5pt, fill: accent, title)
  #v(3pt)
  #body
]

#let compact-table(columns, ..cells) = block(above: 8pt, below: 8pt)[
  #set text(size: 9.8pt)
  #set par(leading: 0.48em, justify: false)
  #table(
    columns: columns,
    inset: (x: 5.4pt, y: 6.5pt),
    stroke: (x: none, top: none, bottom: 0.45pt + rgb("CAD8D8")),
    align: left + horizon,
    fill: (x, y) => if y == 0 { dark } else if calc.odd(y) { rgb("F2F6F7") },
    ..cells.pos().enumerate().map(((i, cell)) => {
      if i < columns.len() {
        text(font: "Microsoft YaHei", weight: "bold", size: 8.9pt, fill: white, cell)
      } else {
        cell
      }
    }),
  )
]
