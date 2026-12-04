"""Virtual Meet-up Planner: a fillable, printable planning sheet for instructors who host a meet-up.
One sheet, front and back: plan on the front, run and reflect on the back.

usage: python3 _src/meetup_planner.py      (writes downloads/printables/Virtual-Meet-up-Planner.pdf)
Same method as star_forms.py: answer zones print with background #fefefe (#fcfcfc for checkboxes),
and form fields are laid over them in reading order after printing. Answer zones here are soft boxes
on a tinted panel, with no ruled lines.
"""
import html as H, os
from star_forms import CSS, OUT, print_pdf

ESSENTIAL = {1: 'Communication', 2: 'Critical & Creative Thinking', 3: 'Quantitative Reasoning', 4: 'Interpersonal Relations',
             5: 'Adaptability & Leadership', 6: 'Professionalism', 7: 'Civic Engagement', 8: 'Collaboration & Teamwork',
             9: 'Knowledge Application', 10: 'Information Literacy'}
BE = ('Safe', 'Honest', 'Critical', 'Responsible', 'Reflective')

E = lambda s: H.escape(s, quote=False)
STEM = 'Virtual-Meet-up-Planner'
TITLE = 'Virtual Meet-up Planner'
LINE = 18  # points per line of writing space

EXTRA = """
body { padding-top: 0; }
h1 { margin-bottom: 2pt; }
.gold-rule { margin: 8pt 0 10pt; }
.sec { margin-top: 13pt; break-inside: avoid; }
.sec:first-of-type { margin-top: 0; }
.sec-h { font-size: 13pt; font-weight: 700; color: #00467f; margin-bottom: 8pt; }
.panel { background: #e9eff5; border-radius: 6pt; padding: 10pt 12pt; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.fzone { background: #fefefe; }
.row3 { display: flex; gap: 14pt; }
.row3 > div { flex: 1; }
.row3 > div.wide { flex: 2; }
.lab { margin-bottom: 4pt; }
.k { font-weight: 700; color: #00467f; font-size: 11pt; }
.hint { font-style: italic; color: #444; font-size: 9.8pt; margin: 0 0 5pt; }
.mini { font-size: 9.8pt; color: #333; margin: -4pt 0 8pt; }
.checks { display: grid; gap: 9pt 16pt; margin: 2pt 0 0; }
.checks.two { grid-template-columns: 1fr 1fr; }
.checks.five { grid-template-columns: repeat(5, 1fr); }
.checks.sk .opt .t { font-size: 9.8pt; }
.opt { display: grid; grid-template-columns: 15pt 1fr; gap: 3pt; align-items: start; }
.opt .t { font-size: 10.2pt; line-height: 1.3; }
.ck { display: inline-block; width: 10pt; height: 10pt; margin-top: 2pt; background: #fcfcfc; outline: 1pt solid #7a8794; outline-offset: -1pt; }
.obj { display: grid; grid-template-columns: 112pt 1fr; gap: 10pt; }
.obj + .obj { margin-top: 10pt; }
.opt .t.sm { font-size: 9.4pt; }
.subq { font-weight: 700; font-size: 11pt; margin: 14pt 0 6pt; }
.subq:first-child { margin-top: 0; }
.subq span { font-weight: 400; font-style: italic; color: #444; font-size: 9.8pt; }
.step { display: grid; grid-template-columns: 100pt 1fr; gap: 12pt; }
.step + .step { margin-top: 12pt; }
.step .when { font-weight: 700; color: #00467f; font-size: 11pt; line-height: 1.3; }
.step .when i { display: block; font-weight: 400; font-style: italic; color: #444; font-size: 9.6pt; }
.back { break-before: page; }
"""


def build():
    o, fields = [], []

    def box(name, tip, lines):
        fields.append((name, tip, 'multi' if lines > 1 else 'text'))
        return f'<div class="fzone" style="height:{lines * LINE + 8}pt"></div>'

    def checks(items, cls):
        h = f'<div class="checks {cls}">'
        for name, label in items:
            fields.append((name, label, 'check'))
            h += f'<div class="opt"><span class="ck"></span><span class="t">{E(label)}</span></div>'
        return h + '</div>'

    o.append(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{TITLE}</title><style>{CSS}{EXTRA}</style></head><body>')
    o.append('<p class="kicker">Instructor planning sheet</p>'
             f'<h1>{TITLE}</h1><p class="sub-title">Plan on the front. Run it and reflect on the back. Guidance: Instructor Guide, Part 4.</p><hr class="gold-rule">')

    # FRONT: the session and what students will get out of it
    o.append('<div class="sec"><p class="sec-h">The session</p><div class="panel"><div class="row3">')
    o.append(f'<div class="wide"><p class="lab">Title</p>{box("Title", "Session title", 1)}</div>')
    o.append(f'<div><p class="lab">Date and time</p>{box("When", "Date and time", 1)}</div>')
    o.append(f'<div><p class="lab">Host</p>{box("Host", "Host", 1)}</div></div>')
    o.append('<p class="subq">Who it\'s for</p>' + checks([
        ('For_all', 'All FYE 100 students (FYE 100 Team)'),
        ('For_section', 'My section (through Microsoft Education)')], 'two') + '</div></div>')

    o.append('<div class="sec"><p class="sec-h">Learning objectives</p>'
             '<p class="mini">To count for Merit, a session needs a learning point, students taking part, about 30 minutes, and something to reflect on.</p>'
             '<div class="panel">')
    for name, k, hint in [('Learn', "What they'll learn", 'Students will learn...'),
                          ('Do', "What they'll do", 'Students will...'),
                          ('Matters', 'Why it matters', 'This matters because...')]:
        o.append(f'<div class="obj"><div><p class="k">{E(k)}</p><p class="hint">{E(hint)}</p></div>{box(name, k, 2)}</div>')
    o.append('</div></div>')

    o.append('<div class="sec"><p class="sec-h">Skills this session builds</p><div class="panel">'
             '<p class="subq">10 Essential Skills <span>Check the one or two that fit best.</span></p>'
             + checks([(f'ES{n}', f'{n}\u00a0{t}') for n, t in ESSENTIAL.items()], 'five sk')
             + '<p class="subq">AI literacy <span>If it\'s part of the session.</span></p>'
             + checks([(f'BE_{b}', f'Be {b}') for b in BE], 'five') + '</div></div>')

    # BACK: the plan, set-up, notes, and how it went
    o.append('<div class="back"><div class="sec"><p class="sec-h">The 30-minute plan</p><div class="panel">')
    for name, when, mins, hint, lines in [
        ('Welcome', 'Welcome', 'about 5 minutes', 'The introduction question I\'ll ask', 2),
        ('Topic', 'One topic', 'about 15 minutes', 'How I\'ll teach it, and what students will do', 4),
        ('Questions', 'Open questions', 'about 10 minutes', 'A question to start the conversation', 2)]:
        o.append(f'<div class="step"><p class="when">{when}<i>{mins}</i></p><div><p class="hint">{E(hint)}</p>{box(name, f"{when}: {hint}", lines)}</div></div>')
    o.append('</div></div>')

    o.append('<div class="sec"><p class="sec-h">Set-up</p><div class="panel">' + checks([
        ('S_teams', 'Teams meeting set up, attendance report on'),
        ('S_calendar', 'On the cross-course calendar (all sections)'),
        ('S_announce', 'Announced in Blackboard'),
        ('S_screenshot', 'Screenshot reminder for Merit proof')], 'two') + '</div></div>')

    o.append(f'<div class="sec"><p class="sec-h">Notes</p><div class="panel">{box("Notes", "Notes", 5)}</div></div>')

    o.append('<div class="sec"><p class="sec-h">How it went</p><div class="panel"><div class="row3">'
             f'<div style="flex:0 0 90pt"><p class="lab">Attended</p>{box("Count", "How many students attended", 1)}</div>'
             f'<div><p class="lab">What worked, and what I\'d change</p>{box("Change", "What worked, and what I would change", 3)}</div>'
             '</div></div></div></div>')
    o.append('</body></html>')

    base = OUT / STEM
    base.with_suffix('.html').write_text(''.join(o), encoding='utf-8')
    return base, fields


def add_fields(base, fields):
    """Lay a form field over each answer zone, in reading order. No borders are drawn: the soft boxes are the fields."""
    import pdfplumber, pymupdf as fitz
    zones = []
    with pdfplumber.open(str(base) + '.print.pdf') as pdf:
        for i, pg in enumerate(pdf.pages):
            for r in pg.rects:
                c = r.get('non_stroking_color')
                if c and len(c) == 3 and all(abs(v - 0.9961) < 0.002 for v in c) and r['height'] > 10:
                    zones.append((i, round(r['top']), r['x0'], r['top'], r['x1'], r['bottom']))
                elif c and len(c) == 3 and all(abs(v - 0.9882) < 0.002 for v in c) and 6 < r['height'] < 16:
                    zones.append((i, round(r['top']), r['x0'], r['top'], r['x1'], r['bottom']))
    zones.sort(key=lambda z: (z[0], z[1] // 4, z[2]))
    assert len(zones) == len(fields), (len(zones), len(fields))
    doc = fitz.open(str(base) + '.print.pdf')
    for (pg, _, x0, t, x1, b), (name, tip, kind) in zip(zones, fields):
        w = fitz.Widget(); w.field_name = name; w.field_label = tip; w.border_width = 0
        if kind == 'check':
            w.field_type = fitz.PDF_WIDGET_TYPE_CHECKBOX; w.field_value = False
            w.rect = fitz.Rect(x0, t, x1, b)
        else:
            w.field_type = fitz.PDF_WIDGET_TYPE_TEXT; w.text_fontsize = 11
            w.rect = fitz.Rect(x0 + 5, t + 3, x1 - 5, b - 3)
            if kind == 'multi': w.field_flags = fitz.PDF_TX_FIELD_IS_MULTILINE
        doc[pg].add_widget(w)
    doc.set_metadata({'title': TITLE, 'author': 'Owensboro Community & Technical College',
                      'subject': 'FYE 100 instructor planning sheet for virtual meet-ups'})
    doc.save(str(base) + '.pdf', garbage=3, deflate=True)
    os.remove(str(base) + '.print.pdf'); base.with_suffix('.html').unlink()
    d = fitz.open(str(base) + '.pdf')
    print(base.name + '.pdf', d.page_count, 'pages,', sum(len(list(p.widgets())) for p in d), 'fields')


if __name__ == '__main__':
    base, fields = build()
    print_pdf(base)
    add_fields(base, fields)
