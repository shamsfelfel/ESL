# Lesson 14 — notes

*The Wall That Became a Road*, written and built 24 December 2026 from
`LESSONS-13-15-BRIEF.md`. This file holds what was decided on the day, and every
place the lesson leaves the brief.

## The figures

Every source was opened again on 24 December 2026.

| Figure | Source, date | In the brief | On the day | In the lesson |
|---|---|---|---|---|
| about 61 million tonnes of rubble | UN Development Programme, in Arab News, 7 Oct 2026 | 61 million | unchanged | 61 million |
| nearly 57 million tonnes | UN News, 14 May 2026 | nearly 57 million | unchanged | nearly 57 million |
| rubble removed so far | Arab News, 7 Oct 2026, no source named | about 907,000 tonnes, 1.5% | unchanged there, but see below | **about one million tonnes**, with 907,000 kept beside it in 4.1 and 4.4 |
| about a third of that recycled | Arab News, 7 Oct 2026, no source named | about a third | unchanged | about a third, marked as having no named source |
| 7 to 14 years to finish | UN estimate, in Arab News, 7 Oct 2026 | 7 to 14 years | unchanged | 7 to 14, with the condition for seven |
| more than 14,000 tonnes of recycled debris used, 2–15 Dec | UNDP, in OCHA, 17 Dec 2026 | more than 14,000 | unchanged, and still the newest OCHA report | more than 14,000 |
| nearly 630,000 tonnes cleared | OCHA, 23 Jul 2026 | not in the brief | new | used in 4.5 |

**Why one million replaced 907,000.** UNDP's Palestine office announced the figure
itself on 23 September 2026: one million tonnes, which it called a milestone. One
million US tons is 907,000 metric tonnes. So 907,000 is almost certainly the same
announcement, converted as if UNDP had meant US tons. That is an inference, not
something either source says. The lesson gives UNDP's own number in the passage, the
true/false and the key, and keeps 907,000 in the table and in 4.4, because noticing
two numbers for one thing is what part 06 teaches.

**The UN's total has not moved in one direction.** This is what the exercise in
part 06 stands on, so all of it is here:

| When | UN total, tonnes |
|---|---|
| Oct 2025 | 55 million and 61 million, in different reports |
| Dec 2025 | 57.5 million |
| Apr 2026 | 61 million; more than 68 million in the joint UN, EU and World Bank assessment |
| May 2026 | about 57 million |
| Oct 2026 | 61 million |

The rise from 57 to 61 therefore does not show that four million tonnes were added
in five months. The key says that different counts can include different things, and
does not claim to know which reason is the true one.

**Seven years has a condition.** RTÉ, carrying Reuters on 27 April 2026, gives it:
free access for heavy machinery, and steady fuel. The passage does not use the figure.
The table in 4.1 says that it depends on something, and 4.5 sends her to find out what.

## Where the lesson leaves the brief

1. **Three sources are named but not linked.** Arab News, UN News and OCHA are cited
   by name and date. Their pages also cover the subject the brief keeps out of this
   lesson, so she is not sent to them. The three links in part 06 are RTÉ
   (27 Apr 2026), the UN's page on the UNDP debris report (19 Dec 2025) and a UN film
   script (21 Oct 2025).
2. **907,000 became one million**, for the reason above.
3. **Part 06 is 35 minutes, not 30.** It carries the exercise with the two figures as
   well as the table.

## Decisions

- **Length:** 597 words by the course's counter, inside the 585–635 band.
- **Recalled from Lesson 12:** volunteer, corridor, loose, shelf, arrange. Each is in
  the passage and in at least one exercise.
- **Safety order:** the mine-action team checks the street first and she touches
  nothing until they have. The passage says it, and a question tests it.
- **The doer is named** wherever a sentence is about a decision.
- **Section 1.1 asks about an empty room**, not about a building she has lost. There is
  a way round the passage through part 10 for a week when the subject is too close, and
  the self-report keeps Lesson 9's question.
- ***can't've* is for listening only.** She learns to hear it and is told not to write it.
- **Level:** B1+ → B2, thirteen parts, games 14–18.

## Printing the sheets on Windows

On this computer *Segoe UI Emoji* takes over the body text of the PDFs, and bold and
italics disappear. The PDFs here were built with `FONTCONFIG_FILE` pointing at a small
file that includes the normal font settings and hides that one font:

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include>C:/Program Files/GTK3-Runtime Win64/etc/fonts/fonts.conf</include>
  <selectfont><rejectfont><pattern><patelt name="family"><string>Segoe UI Emoji</string></patelt></pattern></rejectfont></selectfont>
</fontconfig>
```

`FONTCONFIG_FILE=<that file> python build.py --build`

`lesson.css` and `build.py` are unchanged. A rebuild without the setting loses the bold
and italics again. The three new lessons use the same setting; the sheets built before
them do not.

## The size of the folder

The first full build was 21.7 MB, over the limit of 20.5. The brief's 18.5 was low
because the passage is recorded five times over, so every word of a longer passage
counts five times. Three things brought it down: the passage went from 622 words to
597, the part 05 recording was cut to match its sheet, and a few spoken instructions
were shortened. The time she gets to answer is the same. There is little room left, so
anything added to the audio later has to replace something.

## Not checked by ear

Nobody has listened to the recordings. Listen first to part 05: the test depends on
hearing *might* against *might have* in a synthetic voice.

## For the README, when it is rewritten

- Lesson 14 row: B1+ → B2, 597 words, thirteen parts, five games.
- Spiral row: deductions about the past (*must have*, *might have*, *can't have*),
  coming back to Lesson 12's relative clauses in their short form.
- "Lesson 9 is the only thirteen-part lesson" is no longer true.
