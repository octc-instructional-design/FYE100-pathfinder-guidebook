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

    def checks(items, one=False):
        h = f'<div class="checks{" one" if one else ""}">'
        for name, label, desc in items:
            fields.append((name, label, 'check'))
            d = f'<span class="d">{E(desc)}</span>' if desc else ''
            h += f'<div class="opt"><span class="ck"></span><span><span class="t">{E(label)}</span>{d}</span></div>'
        return h + '</div>'

    o.append(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{TITLE}</title><style>{CSS}{EXTRA}</style></head><body>')
    o.append('<p class="kicker">Instructor planning sheet</p>'
             f'<h1>{TITLE}</h1><p class="sub-title">Plan one session, set it up, and keep a record of how it went.</p><hr class="gold-rule">')
    o.append('<div class="intro"><p>Use one sheet for each session. Type in the boxes and save a copy, or print it and fill it in by hand. '
             'The full guidance is in the Instructor Guide, Part 4: Hosting Virtual Meet-ups.</p></div>')

    # 1. The basics
    fields.append(('Title', 'Session title', 'text'))
    o.append('<div class="sec"><p class="sec-h">1. The basics</p>'
             f'<span class="lab">Session title</span>{zone(1)}<div class="two" style="margin-top:8pt">')
    o.append(f'<div><span class="lab">Date and time</span>{field("When", "Date and time", "text")}</div>')
    o.append(f'<div><span class="lab">Host</span>{field("Host", "Host", "text")}</div></div>')
    o.append('<p class="q">Who it\'s for</p>' + checks([
        ('For_all', 'Open to all FYE 100 students', 'Hosted in the FYE 100 Team and posted on the cross-course calendar'),
        ('For_section', 'My section only', 'Set up through Microsoft Education in my course')]))
    o.append('<p class="q">Counts toward</p>' + checks([
        ('Merit1', 'Merit #1', 'Due with Module 4'), ('Merit2', 'Merit #2', 'Due with Module 7'),
        ('Merit3', 'Merit #3', 'Due with Module 10'), ('NoMerit', 'Not for Merit', 'After the Module 10 deadline, or not a Merit session')]))
    o.append('</div>')

    # 2. The Merit check
    o.append('<div class="sec"><p class="sec-h">2. The Merit check</p><p class="mini">A session counts for Merit when it has all four. If you\'re not sure, ask the course coordinator.</p>')
    o.append(checks([
        ('Chk_point', 'One learning point', 'A strategy, resource, skill, or question students can think about'),
        ('Chk_part', 'Students take part', 'Introductions, a question, a short discussion'),
        ('Chk_time', 'About 30 minutes', 'Time for the learning point and some conversation'),
        ('Chk_reflect', 'Something to reflect on', 'Students can answer the Merit reflection prompts')]))
    o.append(f'<p class="q">My learning point, in one sentence</p>{field("Point", "My learning point, in one sentence", "multi", 2)}</div>')

    # 3. The 30-minute plan
    o.append('<div class="sec"><p class="sec-h">3. The 30-minute plan</p>')
    for name, when, mins, prompt, lines in [
        ('Welcome', 'Welcome', 'about 5 minutes', 'The introduction question I\'ll ask', 1),
        ('Topic', 'One topic', 'about 15 minutes', 'How I\'ll teach the learning point, and what students will do', 2),
        ('Questions', 'Open questions', 'about 10 minutes', 'A question to start the conversation if no one jumps in', 1)]:
        fields.append((name, f'{when}: {prompt}', 'multi' if lines > 1 else 'text'))
        o.append(f'<div class="step"><p class="when">{when}<i>{mins}</i></p><div><p class="mini" style="margin-top:0">{E(prompt)}</p>{zone(lines)}</div></div>')
    o.append('</div>')

    # 4. Set-up reminders
    o.append('<div class="sec"><p class="sec-h">4. Set-up reminders</p><p class="q" style="margin-top:0">Before the session</p>')
    o.append(checks([
        ('S_teams', 'Teams meeting created', 'All sections: in the FYE 100 Team. My section: through Microsoft Education in my course'),
        ('S_report', 'Attendance report on', 'Check the meeting options'),
        ('S_calendar', 'Sent to the Dean of Student Success', 'Open-to-all sessions only: date, time, link, and a one-line description'),
        ('S_announce', 'Announced in Blackboard', 'Date, time, how to join, and which Merit activity it counts toward'),
        ('S_remind', 'Reminder sent the day before', ''),
        ('S_screenshot', 'Screenshot reminder planned', 'Tell students to take one during the session, for their Merit proof'),
        ('S_record', 'Recording decided', 'If you record, say so at the start. Hold it in a Teams site if students need it later')]))
    o.append('<p class="q">After the session</p>' + checks([
        ('A_report', 'Attendance report saved', 'Teams keeps it with the meeting'),
        ('A_followup', 'Follow-up posted', 'A thank-you, and a reminder to submit the Merit reflection')]))
    o.append('</div>')

    # 5. How it went
    o.append('<div class="sec"><p class="sec-h">5. How it went</p>'
             f'<span class="lab">How many students attended</span>{field("Count", "How many students attended", "text")}'
             f'<p class="q">What worked, and what I\'d change next time</p>{field("Notes", "What worked, and what I would change next time", "multi", 2)}</div>')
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
