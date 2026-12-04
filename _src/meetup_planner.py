"""Virtual Meet-up Planner: a fillable, printable planning sheet for instructors who host a meet-up.

usage: python3 _src/meetup_planner.py      (writes downloads/printables/Virtual-Meet-up-Planner.pdf)
Uses the same method and styles as star_forms.py: answer zones print with background #fefefe
(#fcfcfc for checkboxes), and form fields are laid over them in reading order after printing.
"""
import html as H
from star_forms import CSS, OUT, zone, print_pdf, add_fields

ESSENTIAL = {1: 'Communication', 2: 'Critical & Creative Thinking', 3: 'Quantitative Reasoning', 4: 'Interpersonal Relations',
             5: 'Adaptability & Leadership', 6: 'Professionalism', 7: 'Civic Engagement', 8: 'Collaboration & Teamwork',
             9: 'Knowledge Application', 10: 'Information Literacy'}

E = lambda s: H.escape(s, quote=False)
STEM = 'Virtual-Meet-up-Planner'
TITLE = 'Virtual Meet-up Planner'

EXTRA = """
body { padding-top: 0; }
.gold-rule { margin: 6pt 0 6pt; }
h1 { margin-bottom: 2pt; }
.q { margin: 8pt 0 3pt; }
.sec { margin-top: 10pt; break-inside: avoid; }
.sec-h { font-size: 12.5pt; font-weight: 700; color: #00467f; border-bottom: 1.2pt solid #e7a614; padding-bottom: 2pt; margin-bottom: 8pt; }
.two { display: flex; gap: 20pt; }
.two > div { flex: 1; }
.checks { display: grid; grid-template-columns: 1fr 1fr; gap: 6pt 20pt; margin: 4pt 0 2pt; }
.checks.one { grid-template-columns: 1fr; }
.checks .opt span.t { font-size: 10.6pt; }
.checks .opt span.d { font-size: 9.6pt; color: #333; display: block; }
.mini { font-size: 9.8pt; font-style: italic; color: #333; margin: 2pt 0 4pt; }
.step { display: grid; grid-template-columns: 96pt 1fr; gap: 10pt; margin-top: 6pt; break-inside: avoid; }
.step .when { font-weight: 700; color: #00467f; font-size: 10.4pt; line-height: 1.3; }
.checks.four { grid-template-columns: repeat(4, 1fr); gap: 5pt 10pt; }
.checks.four .opt span.t { font-size: 9.6pt; line-height: 1.25; }
.checks.five { grid-template-columns: repeat(5, 1fr); gap: 5pt 10pt; }
.checks.five .opt span.t { font-size: 9.6pt; line-height: 1.25; }
.obj { display: grid; grid-template-columns: 112pt 1fr; gap: 10pt; align-items: end; margin-top: 4pt; }
.obj .k { font-weight: 700; font-size: 10.4pt; color: #00467f; line-height: 1.2; padding-bottom: 4pt; }
.obj .k i { display: block; font-weight: 400; font-style: italic; color: #333; font-size: 9pt; }
.step .when i { display: block; font-weight: 400; color: #333; font-size: 9.4pt; }
"""


def build():
    o, fields = [], []

    def field(name, tip, kind, lines=1):
        fields.append((name, tip, kind))
        return zone(lines)

    def checks(items, cls=''):
        h = f'<div class="checks {cls}">'
        for name, label, desc in items:
            fields.append((name, label, 'check'))
            d = f'<span class="d">{E(desc)}</span>' if desc else ''
            h += f'<div class="opt"><span class="ck"></span><span><span class="t">{E(label)}</span>{d}</span></div>'
        return h + '</div>'

    o.append(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{TITLE}</title><style>{CSS}{EXTRA}</style></head><body>')
    o.append('<p class="kicker">Instructor planning sheet</p>'
             f'<h1>{TITLE}</h1><p class="sub-title">One page per session. Guidance: Instructor Guide, Part 4.</p><hr class="gold-rule">')

    # The session
    o.append('<div class="sec" style="margin-top:0"><p class="sec-h">The session</p>')
    o.append(f'<div class="two"><div style="flex:2"><span class="lab">Title</span>{field("Title", "Session title", "text")}</div>')
    o.append(f'<div><span class="lab">Date and time</span>{field("When", "Date and time", "text")}</div>')
    o.append(f'<div><span class="lab">Host</span>{field("Host", "Host", "text")}</div></div>')
    o.append('<p class="q">Who it\'s for</p>' + checks([
        ('For_all', 'All FYE 100 students (in the FYE 100 Team)', ''),
        ('For_section', 'My section (through Microsoft Education)', '')]) + '</div>')

    # Learning objectives
    o.append('<div class="sec"><p class="sec-h">Learning objectives</p>'
             '<p class="mini" style="margin-bottom:0">To count for Merit: a learning point, students taking part, about 30 minutes, and something to reflect on.</p>')
    for name, k, hint in [("Learn", "What they'll learn", "Students will learn..."), ("Do", "What they'll do", "Students will..."),
                          ("Matters", "Why it matters", "This matters because...")]:
        o.append(f'<div class="obj"><p class="k">{E(k)}<i>{E(hint)}</i></p>{field(name, k, "text")}</div>')
    o.append('<p class="q">10 Essential Skills <span class="mini" style="font-weight:400">Check the one or two this session builds.</span></p>')
    o.append(checks([(f'ES{n}', f'{n} {H.unescape(t)}', '') for n, t in ESSENTIAL.items()], 'five'))
    o.append('<p class="q">AI literacy, if relevant</p>')
    o.append(checks([(f'BE_{b}', f'Be {b}', '') for b in ('Safe', 'Honest', 'Critical', 'Responsible', 'Reflective')], 'five'))
    o.append('<p class="q">How the 30 minutes will go <span class="mini" style="font-weight:400">Welcome (5) · Topic (15) · Questions (10)</span></p>'
             f'{field("Plan", "How the 30 minutes will go", "multi", 2)}</div>')

    # Set-up
    o.append('<div class="sec"><p class="sec-h">Set-up and afterward</p>' + checks([
        ('S_teams', 'Teams meeting, attendance report on', ''),
        ('S_calendar', 'On the cross-course calendar (all sections)', ''),
        ('S_announce', 'Announced in Blackboard', ''),
        ('S_screenshot', 'Students reminded to screenshot', '')], 'four'))

    # Afterward
    o.append('<div class="two" style="margin-top:8pt">'
             f'<div style="flex:0 0 120pt"><span class="lab">Attended</span>{field("Count", "How many students attended", "text")}</div>'
             f'<div><span class="lab">Next time I\'d</span>{field("Notes", "What I would change next time", "text")}</div></div></div>')
    o.append('</body></html>')

    base = OUT / STEM
    base.with_suffix('.html').write_text(''.join(o), encoding='utf-8')
    return base, fields


if __name__ == '__main__':
    base, fields = build()
    print_pdf(base)
    add_fields(base, TITLE, fields)
    import pymupdf as fitz, os
    p = str(base) + '.pdf'; d = fitz.open(p)
    d.set_metadata({'title': TITLE, 'author': 'Owensboro Community & Technical College', 'subject': 'FYE 100 instructor planning sheet for virtual meet-ups'})
    d.save(p + '.tmp', garbage=3, deflate=True); d.close(); os.replace(p + '.tmp', p)
