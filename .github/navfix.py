import re, pathlib

NAV = ('<nav><a href="/">Home</a><a href="/loan-calculator.html">Loan</a>'
       '<a href="/bmi-calculator.html">BMI</a><a href="/percentage-calculator.html">Percent</a>'
       '<a href="/unit-converter.html">Units</a><a href="/date-calculator.html">Dates</a>'
       '<a href="/compound-interest.html">Growth</a><a href="/discount-calculator.html">Discount</a>'
       '<a href="/tax-calculator.html">Tax</a><a href="/salary-calculator.html">Salary</a>'
       '<a href="/age-calculator.html">Age</a><a href="/about.html">About</a></nav>')

FL = ('<div class="fl"><a href="/">Home</a><a href="/loan-calculator.html">Loan</a>'
      '<a href="/bmi-calculator.html">BMI</a><a href="/percentage-calculator.html">Percent</a>'
      '<a href="/unit-converter.html">Units</a><a href="/date-calculator.html">Dates</a>'
      '<a href="/compound-interest.html">Growth</a><a href="/discount-calculator.html">Discount</a>'
      '<a href="/tax-calculator.html">Tax</a><a href="/salary-calculator.html">Salary</a>'
      '<a href="/age-calculator.html">Age</a><a href="/about.html">About</a>'
      '<a href="/privacy.html">Privacy</a></div>')

PAGES = ['loan-calculator.html', 'bmi-calculator.html', 'percentage-calculator.html',
         'unit-converter.html', 'date-calculator.html', 'compound-interest.html']

for name in PAGES:
    p = pathlib.Path(name)
    s = p.read_text(encoding='utf-8')
    s2, n1 = re.subn(r'<nav>.*?</nav>', NAV, s, count=1, flags=re.S)
    s2, n2 = re.subn(r'<div class="fl">.*?</div>', FL, s2, count=1, flags=re.S)
    p.write_text(s2, encoding='utf-8')
    print(name, 'nav', n1, 'footer', n2, 'bytes', len(s2))
