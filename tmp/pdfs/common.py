import re
def mathfix(z,i):
 z=z.replace(r'\triangle ',r'\Delta ').replace(r'\mathrm{d}',r'\dd ')
 z=re.sub(r'\\mathbf{\\dd ([a-zA-Z])}',r'\\dd \\mathbf{\1}',z)
 z=z.replace(r'\mathbf{d}',r'\dd ')
 z=re.sub(r'\\(?:mathbf|text|mathrm)\{(\\nabla(?:\\times|\\cdot)?\s*)\}',r'\1 ',z)
 z=re.sub(r'(?<![a-zA-Z\\])([a-zA-Z])e\^',r'\1\\e^',z)
 z=re.sub(r'(?<![\\a-zA-Z])i(?=\\omega|\\gamma|\\pi|k[xzr]\b|\\mathbf|\\phi|\\theta)',r'\\ii ',z)
 z=re.sub(r'(?<![a-zA-Z\\])v\s*(?=\\Delta\s*(?:\\mathbf|v))',r'\\nu ',z)
 if 104<=i<201:
  z=z.replace(r'\mathbf{R}',r'\mathrm{R}')
  z=re.sub(r'(?<![\\{a-zA-Z])R(?![a-zA-Z])',r'\\mathrm{R}',z)
  z=re.sub(r'\\mathrm\{R\}_(?:\{(?:\\text\{|\\mathrm\{|\\rm )?cr\}?\}?|cr\b)',r'\\mathrm{R}_{\\mathrm{cr}}',z)
  z=re.sub(r'(?<![a-zA-Z\\])v(?=k\^2)',r'\\nu ',z)
 z=re.sub(r'\bi(?=\((?:k|n\\phi))',r'\\ii ',z)
 z=re.sub(r'(?<![A-Za-z\\])d\|',r'\\dd |',z)
 return z
