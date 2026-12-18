// Build from the project root:  typst compile --root . Book/main.typ Manuscript/BOOK.pdf
// Check pages:  python3 book-memory-bank/Production/Scripts/page_fill.py Book/main.typ --budget 40
#import "template.typ": *
#show: book.with(title: "Sample Exam Notes", header: [Sample course], footer: [Sample notes])

#cover(title: [Sample\ Exam Notes], subtitle: [Units I–II  /  Solved questions],
  top-line: [Course name  /  Paper code], bottom-line: [Theory paper  /  Session])
#contents()

#include "00_guide.typ"
#include "01_unit1.typ"
