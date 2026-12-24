# Lesson 13 — decisions and departures

Written with the lesson, on 24 December 2026. The brief is
[LESSONS-13-15-BRIEF.md](LESSONS-13-15-BRIEF.md) and the approved passage is
[LESSON-13-DRAFT.md](LESSON-13-DRAFT.md). This file records what was decided
on the way, and where the lesson differs from either.

## Sources, opened again on 24 December 2026

No figure in the draft had moved.

| Fact | Page | Found |
|---|---|---|
| 17% of cash in use replaced every year; none in Gaza since 2023 | Mondoweiss, 14 Oct 2026 | as in the draft, from Sami al-Khaldi |
| commission of 10% on worn notes; charging it and refusing a legal note are both offences | Mondoweiss, 14 Oct 2026 | as in the draft, from Ismail al-Thawabta |
| Israel has not let new notes in | Mondoweiss, 14 Oct 2026; Al Jazeera, 28 Aug 2026 | Mondoweiss says it outright; Al Jazeera says entry is "severely restricted". Part 06 shows both |
| more than 50 bank branches destroyed | Palestine Monetary Authority, in Al Jazeera, 28 Aug 2026 | as in the draft |
| 72% had trouble reaching markets; 95% of those named cash shortages and money problems | WFP, in OCHA, 17 Dec 2026 | as in the draft: asked in November, down from 79% in October |

Three facts were added from pages that were read:

- the fee for getting cash had fallen to 0% (Chamber of Commerce, in OCHA,
  18 Sept 2026). It is only in part 06, where 4.3 sets it beside the 10%;
- a wallet needs an identity card (people named in Al Jazeera, 28 Aug 2026);
- a mender in Nuseirat charges one or two shekels for a twenty (AFP, in
  Al-Monitor, 28 Nov 2025). The passage's "one coin" rests on this.

Four other pages refused to open (Palinfo, Mada Masr, Palestine Uncensored,
Electronic Intifada). Nothing in the lesson rests on them.

## The passage

631 words by the course's counter; the draft had 622. Three changes:

- *Israel has not let new notes in* was added, so that a sentence about a
  decision names who decided. 4.6 asks her to find it.
- The law sentence now reads *it is against the law to charge one, or to refuse
  a worn note that is still legal*. The draft's version left it unclear whether
  the media office or the writer was saying the second half.
- The trader *had stopped accepting screenshots*; the draft had *stopped
  trusting*. In the recording the *p* of *stopped* was lost before *trusting*,
  and a speech recogniser wrote "stocked". Before a vowel it is clear. The same
  change was made in L2, 3.3, 3.6 and question 2.

## Teaching decisions

- 3.6 teaches *stop* and *try* only. *Remember*, *forget*, *regret* and *get used
  to* are left for Lesson 15, which can point back to 3.6.
- Part 05 has a second test, on meaning. The first can be passed by ear alone.
  *Stopped to trust* is not used as a pair: nobody says it.
- Questions 5 and 10 have a real trap each (*the old system*, *suspicious*). The
  key explains both. The answers are C A D B C B D A C B.
- 4.5 keeps *according to* out of the verb table, because it is not a verb.
- Eight words have drawings: banknote, tape, wallet, transfer, coin, a person for
  trader, a calendar for salary, a browser window for screenshot.
- 7.3 keeps Lesson 9's question about whether the subject was too close, and adds
  one about the length, since this is the first passage above 600 words.
- Part 07 no longer says that ten questions are the size of a real TOEFL set. The
  test changed in January 2026. Lessons 5 to 8 and 10 to 12 still say it.

## Audio, and the size of the folder

The first full build came to 21.4 MB, and the check stops at 20.5. Both readings,
the slow reading, every test item and the 45-second speaking slots were kept. What
went was waiting time, which the pause button gives back:

| Part | Before | Now |
|---|---|---|
| 02, after each question | 10 s | 9 s |
| 03, after each example / recalled word | 3 s / 5 s | 2 s / 4 s |
| 05, after a repeated line / in the tests | 3 s / 4 s | 2 s / 3 s |
| 07, between options / after a question | 0.6 s / 8 s | 0.4 s / 6 s |
| 08, after each sentence | 7 s | 5 s |
| 11, after each question | 15 s | 12 s |

Part 07 also stopped reading out "A. At A, B. At B" for question 7, and part 05
lost one extra example, *He told her to avoid it*.

With these cuts the folder is 20.36 MB.

All nine numbered recordings were transcribed by a speech recogniser and compared
with the script. No line was missing or wrong, and every *to* and *-ing* pair in
part 05 was heard with the right ending. It made small slips, as it always does,
and one of them came back in all three readings: *at the next shop* was written
"shot". No person has listened to the audio, so how natural it sounds is not
checked, and that phrase is the first one to listen to.

## Building on Windows

`lesson.css` names Segoe UI Emoji among the text fonts. On Windows WeasyPrint then
sets whole paragraphs in it, and every bold and italic word disappears. The sheets
here were built with that one font hidden. Neither `lesson.css` nor `build.py` was
changed. The setting is an environment variable on the build command,
`FONTCONFIG_FILE=<path to a file with this in it>`:

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include>C:/Program Files/GTK3-Runtime Win64/etc/fonts/fonts.conf</include>
  <selectfont><rejectfont><pattern><patelt name="family"><string>Segoe UI Emoji</string></patelt></pattern></rejectfont></selectfont>
</fontconfig>
```

Lessons 13 to 15 use the same file. Lessons 1 to 9 were built on Windows without
it and have the same missing bold; 10 to 12 use Liberation Serif and do not. They
were left alone.

The renderer also drops bold inside italics (`*a **b** c*`). This lesson writes
`*a* **b** *c*`.

## Checked before the push

- A second reader worked through the lesson without the key and gave the same
  answers for part 07, the blanks and true/false. Its remarks on wording led to
  most of the late corrections.
- All 28 pages of `00-lesson.pdf` were read as pictures.

## For the README

Thirteen parts, five games numbered 14 to 18, a passage of 631 words, seven
sessions. New grammar: verb patterns, and *stop* and *try* with both forms.
