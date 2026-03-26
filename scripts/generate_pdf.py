#!/usr/bin/env python3
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import mm
from xml.sax.saxutils import escape

src = os.path.join(os.path.dirname(__file__), '..', 'docs', 'summary.md')
out = os.path.join(os.path.dirname(__file__), '..', 'docs', 'summary.pdf')

with open(src, 'r', encoding='utf-8') as f:
    lines = [l.rstrip('\n') for l in f]

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='MyHeading1', parent=styles['Heading1'], fontSize=18, spaceAfter=6))
styles.add(ParagraphStyle(name='MyHeading2', parent=styles['Heading2'], fontSize=14, spaceAfter=4))
styles.add(ParagraphStyle(name='MyBody', parent=styles['BodyText'], fontSize=11, leading=14))

flowables = []
for line in lines:
    s = line.strip()
    if not s:
        flowables.append(Spacer(1, 6))
        continue
    if s.startswith('# '):
        text = escape(s[2:])
        flowables.append(Paragraph(text, styles['MyHeading1']))
    elif s.startswith('## '):
        text = escape(s[3:])
        flowables.append(Paragraph(text, styles['MyHeading2']))
    elif s.startswith('- '):
        # simple bullet handling
        text = '&bull; ' + escape(s[2:])
        flowables.append(Paragraph(text, styles['MyBody']))
    else:
        flowables.append(Paragraph(escape(s), styles['MyBody']))

os.makedirs(os.path.dirname(out), exist_ok=True)
doc = SimpleDocTemplate(out, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=20*mm, bottomMargin=20*mm)
doc.build(flowables)
print('Wrote', out)
