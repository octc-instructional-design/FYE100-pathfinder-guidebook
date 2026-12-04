"""Printable, dated version of the Recommended 12-week checkpoint calendar (Reaching Out, Part 3).

usage: python3 _src/checkpoint_calendar.py
writes downloads/printables/Checkpoint-Calendar.pdf (a stable name, so links always reach the current term), dated from _src/schedule.json
(start = the Monday Module 1 opens, break_after = the module Spring Break follows).
The web page keeps its undated, week-numbered version; this file only adds dates.
Run it each term after updating schedule.json, and keep the checkpoints in step with reaching-out.html.
"""
import json, pathlib, datetime as dt, html as H
from star_forms import OUT, print_pdf

HERE = pathlib.Path(__file__).resolve().parent
S = json.loads((HERE / 'schedule.json').read_text())
START = dt.date.fromisoformat(S['start']); BREAK_AFTER = S['break_after']; TERM = S['term']


def monday(week):
    return START + dt.timedelta(weeks=week - 1 + (1 if week > BREAK_AFTER else 0))


def day(week, offset):          # 0 = Monday
    return monday(week) + dt.timedelta(days=offset)


def f(d, wd=True):
    return (f'{d:%a}, ' if wd else '') + f'{d:%b} {d.day}'


BRK = (monday(BREAK_AFTER) + dt.timedelta(weeks=1), monday(BREAK_AFTER) + dt.timedelta(weeks=1, days=6))
LAST = day(12, 7)                       # the Monday after Week 12: last day for any work
GRADES = LAST + dt.timedelta(days=2)    # 48 hours after the last deadline

# (week, goal, [(kind, text)]) — mirrors the Recommended calendar in reaching-out.html, with dates added
WEEKS = [
 (1, 'Everyone gets in', [
   ('chk', f'{f(day(1,0))} to {f(day(1,2), False)}: who hasn\'t accessed Blackboard or passed the Syllabus Acknowledgement quiz'),
   ('msg', 'A welcome note to anyone who hasn\'t started'),
   ('flag', f'By {f(day(1,3))}: Not Yet Logged Into Blackboard')]),
 (2, 'First work comes in', [
   ('chk', 'Missing Module 1 work, especially Mile Marker #1'),
   ('msg', 'The Success Coach task is a natural way to mention the coach'),
   ('kud', 'Off to a great start! for first submissions')]),
 (3, 'Weekly alerts become routine', [
   ('chk', 'Blackboard performance alerts, every week from here on'),
   ('msg', 'First, for every alert')]),
 (4, 'Merit #1 is in', [
   ('chk', 'Merit Activity #1'),
   ('flag', 'Missing / Late Assignment(s) if a student hasn\'t answered your message')]),
 (5, 'Recognize steady work', [
   ('kud', 'Keep up the good work! for students who\'ve been consistent')]),
 (6, 'Midpoint: everyone has a plan', [
   ('chk', 'Students with several zeros'),
   ('msg', 'Name what\'s missing and the catch-up date'),
   ('flag', 'Warning: Course Success Concern if passing is at risk')]),
 (7, 'Merit #2 is in', [
   ('chk', 'Merit Activity #2'),
   ('msg', 'A reminder; Merit listings thin out later')]),
 (8, 'Use Spring Break to catch up', [
   ('msg', f'{f(day(8,4))}: the catch-up announcement for Modules 1 to 7'),
   ('msg', 'Each student missing Modules 1 to 7 work, by name')]),
 ('break', 'The first window stays open', [
   ('note', f'Modules 1 to 7 close {f(day(9,1))}')]),
 (9, 'Celebrate the comebacks', [
   ('kud', 'Showing Improvement! for students who caught up'),
   ('chk', 'Who didn\'t, and what they still need')]),
 (10, 'Merit #3 is in', [
   ('chk', 'Merit Activity #3, the last one'),
   ('msg', 'A reminder to anyone still short')]),
 (11, 'Close the second window well', [
   ('msg', f'{f(day(11,4))}: the catch-up announcement for Modules 8 to 11'),
   ('msg', 'Each student missing Modules 8 to 11 work, by name'),
   ('chk', 'Students who may need an IP grade: below 70%, or facing extenuating circumstances. Start the IP conversation now, not in Week 12.')]),
 (12, 'Everyone knows where they stand', [
   ('chk', 'Students below 70% with automatic zeroes counted'),
   ('msg', f'What it takes to pass by the {f(LAST)} deadline'),
   ('kud', 'Don\'t Give Up for students pushing to the finish')]),
]
CHIP = dict(chk='Check', msg='Message', flag='Flag', kud='Kudos')

CSS = """
@page { size: Letter; margin: 0.5in; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Liberation Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.4; color: #111; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.kicker { font-size: 9pt; font-weight: 700; color: #7a5500; letter-spacing: .12em; text-transform: uppercase; }
h1 { font-size: 21pt; color: #00467f; line-height: 1.15; margin: 3pt 0 2pt; }
.sub { color: #00467f; font-style: italic; font-size: 11pt; }
.rec { display: inline-block; background: #e7a614; color: #011d41; font-weight: 800; font-size: 8.4pt; letter-spacing: .1em; text-transform: uppercase; border-radius: 3pt; padding: 1pt 6pt; margin-right: 6pt; vertical-align: 1pt; }
.intro { margin: 8pt 0 6pt; font-size: 9.8pt; }
.key { display: flex; flex-wrap: wrap; gap: 4pt 16pt; margin: 4pt 0 10pt; font-size: 9pt; color: #333; }
.chip { display: inline-block; font-size: 7.6pt; font-weight: 800; letter-spacing: .05em; text-transform: uppercase; border-radius: 3pt; padding: 1pt 5pt; white-space: nowrap; }
.chk { background: #e6f0f8; color: #00467f; } .msg { background: #ede7f6; color: #4a2f86; }
.flag { background: #fde4cf; color: #8a3b00; } .kud { background: #e3f3e5; color: #1f6b2a; }
.dates { display: flex; gap: 14pt; font-size: 9.4pt; background: #f3f6f9; border-radius: 4pt; padding: 6pt 10pt; margin-bottom: 10pt; }
.dates b { color: #00467f; }
.wk { display: grid; grid-template-columns: 96pt 1fr; gap: 10pt; padding: 7pt 0; border-top: .6pt solid #d6dee6; break-inside: avoid; }
.wk .when b { display: block; color: #00467f; font-size: 10.5pt; }
.wk .when span { display: block; font-size: 8.8pt; color: #444; }
.wk .goal { font-weight: 700; font-size: 10.4pt; margin-bottom: 3pt; }
.wk ul { list-style: none; display: grid; gap: 2.5pt; }
.wk li { display: grid; grid-template-columns: 52pt 1fr; gap: 6pt; align-items: baseline; font-size: 9.6pt; }
.wk.brk { background: #fff6df; border-top: 0; border-radius: 4pt; padding: 7pt 8pt; margin: 3pt -8pt; }
.wk.brk li { grid-template-columns: 1fr; }
.end { margin-top: 10pt; font-size: 9pt; color: #333; border-top: 1.2pt solid #e7a614; padding-top: 6pt; }
"""


def build():
    e = lambda s: H.escape(s, quote=False)
    title = f'Checkpoint Calendar: {TERM}'
    o = [f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{e(title)}</title><style>{CSS}</style></head><body>',
         '<p class="kicker">FYE 100 · Instructor printable</p>', f'<h1>{e(title)}</h1>',
         '<p class="sub">Reaching out: one goal a week, and the checkpoints that serve it.</p>',
         '<p class="intro"><span class="rec">Recommended</span>A shared starting point, not a requirement. Adjust it to your section, '
         'and check in more often if you like. Full guidance: Instructor Guide, Part 3: Reaching Out.</p>',
         '<div class="key">' + ''.join(f'<span><span class="chip {k}">{v}</span> {d}</span>' for k, v, d in [
             ('chk', 'Check', 'what to look for'), ('msg', 'Message', 'your own outreach'),
             ('flag', 'Flag', 'Starfish flag'), ('kud', 'Kudos', 'Starfish kudos')]) + '</div>',
         f'<div class="dates"><span><b>Week 1:</b> {f(START)}</span><span><b>Spring Break:</b> {f(BRK[0], False)} to {f(BRK[1], False)}</span>'
         f'<span><b>Last day for any work:</b> {f(LAST)}</span><span><b>Grades due:</b> {f(GRADES)}</span></div>']
    for wk, goal, items in WEEKS:
        if wk == 'break':
            o.append(f'<div class="wk brk"><p class="when"><b>Spring Break</b><span>{f(BRK[0], False)} to {f(BRK[1], False)}</span></p>'
                     f'<div><p class="goal">{e(goal)}</p><ul>' + ''.join(f'<li>{e(t)}</li>' for _, t in items) + '</ul></div></div>')
            continue
        m = monday(wk)
        lis = ''.join(f'<li><span><span class="chip {k}">{CHIP[k]}</span></span><span>{e(t)}</span></li>' for k, t in items)
        o.append(f'<div class="wk"><p class="when"><b>Week {wk}</b><span>{f(m, False)} to {f(m + dt.timedelta(days=6), False)}</span>'
                 f'<span>Module {wk}</span></p><div><p class="goal">{e(goal)}</p><ul>{lis}</ul></div></div>')
    o.append('<p class="end">Blackboard performance alerts: 2 missed assignments, or 7 days since last login. '
             'Starfish: one flag at a time, written to the student. Exact due dates are on the course calendar in Blackboard.</p></body></html>')
    base = OUT / 'Checkpoint-Calendar'
    base.with_suffix('.html').write_text(''.join(o), encoding='utf-8')
    return base, title


if __name__ == '__main__':
    import os, pymupdf as fitz
    base, title = build()
    print_pdf(base)
    p = str(base) + '.pdf'
    d = fitz.open(str(base) + '.print.pdf')
    d.set_metadata({'title': title, 'author': 'Owensboro Community & Technical College', 'subject': 'FYE 100 recommended checkpoint calendar'})
    d.save(p, garbage=3, deflate=True); d.close()
    os.remove(str(base) + '.print.pdf'); base.with_suffix('.html').unlink()
    print(pathlib.Path(p).name, fitz.open(p).page_count, 'pages')
