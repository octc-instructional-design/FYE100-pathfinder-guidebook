"""Virtual Meet-up Planner: a fillable, printable planning sheet for instructors who host a meet-up.

usage: python3 _src/meetup_planner.py      (writes downloads/printables/Virtual-Meet-up-Planner.pdf)
Uses the same method and styles as star_forms.py: answer zones print with background #fefefe
(#fcfcfc for checkboxes), and form fields are laid over them in reading order after printing.
"""
import html as H
from star_forms import CSS, OUT, zone, print_pdf, add_fields

E = lambda s: H.escape(s, quote=False)
STEM = 'Virtual-Meet-up-Planner'
TITLE = 'Virtual Meet-up Planner'

EXTRA = """
.sec { margin-top: 13pt; break-inside: avoid; }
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
.step .when i { display: block; font-weight: 400; color: #333; font-size: 9.4pt; }
"""


def build():
    o, fields = [], []

    def field(name, tip, kind, lines=1):
        fields.append((name, tip, kind))
        return zone(lines)

    def checks(items):
        h = '<div class="checks">'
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
        ('For_all', 'All FYE 100 students', 'Hosted in the FYE 100 Team'),
        ('For_section', 'My section', 'Through Microsoft Education in my course')]) + '</div>')

    # Learning point and plan
    o.append('<div class="sec"><p class="sec-h">The plan</p>'
             '<p class="mini">To count for Merit, a session needs one learning point, students taking part, about 30 minutes, and something to reflect on.</p>'
             f'<p class="q" style="margin-top:4pt">My learning point</p>{field("Point", "My learning point", "multi", 2)}'
             '<p class="q">How the 30 minutes will go</p><p class="mini" style="margin-top:0">Welcome (5) · Topic (15) · Questions (10)</p>'
             f'{field("Plan", "How the 30 minutes will go", "multi", 3)}</div>')

    # Set-up
    o.append('<div class="sec"><p class="sec-h">Set-up</p>' + checks([
        ('S_teams', 'Teams meeting set up', 'Attendance report on'),
        ('S_calendar', 'Posted to the cross-course calendar', 'All-sections sessions only'),
        ('S_announce', 'Announced in Blackboard', 'Date, time, and how to join'),
        ('S_screenshot', 'Screenshot reminder', 'Students take one during the session for Merit proof')]) + '</div>')

    # Afterward
    o.append('<div class="sec"><p class="sec-h">Afterward</p><div class="two">'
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
