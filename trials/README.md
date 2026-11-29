# Pupils' survey answers (29 Nov 2026 – 5 Jan 2027)

`answers.jsonl` gets one line per survey sent from `/trial.html` (the Survey pill on the home page).
Each line is anonymous: the time (to the minute) and the answers, keyed by question:

| Key | Question |
|---|---|
| q1 | Age |
| q2 | Phone |
| q3 | Exam (B2 First / for Schools) |
| q4 | Easy to know what to do (1–5) |
| q5 | Looks good (1–5) |
| q6 | Useful for the exam (1–5) |
| q7 | Fun (1–5) |
| q8, q8w | Lost or stuck? Where? |
| q9 | What they tried |
| q10, q10w | Best part, why |
| q11, q11w | Weakest part, why |
| q12 | Speaking: microphone worked? |
| q12p | Speaking: photos loaded? |
| q13 | How "Not yet" felt |
| q14 | Games: clock or no clock first |
| q15 | Reading: easy to read, or too much space at the top |
| q16 | Would use it at home |
| q17 | Would buy at €12.99 |
| q18 | What would make them more sure |
| q19 | One thing to keep |
| q20 | One thing to change |
| q21 | One word for the app |

Written by `netlify/functions/trial.js` with the GITHUB_TOKEN set in Netlify; a second copy of each survey goes to Netlify → Forms → trial.
The repo is public, so this file is too: the survey asks pupils not to write names.
