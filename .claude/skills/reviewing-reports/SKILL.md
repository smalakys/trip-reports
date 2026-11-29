---
name: reviewing-reports
description: Review a finished or draft trip report in this repo without changing it - check facts against the track and the user's material, consistency between diary, tables and captions, Lithuanian language and terminology, and the page layout - then list the findings with options for the user to choose. Use it when the user asks to check, proofread, review, "patikrink", "peržiūrėk", or asks whether a report is ready to submit.
---

# Reviewing a report

**Change nothing until the user chooses.** A review is a list of findings; the user decides which to apply.
After they answer, apply exactly what they chose, rebuild (`building-reports`) and look again.

## 1. Read everything

`trip.yaml` in full, the build warnings, and the page images (`tripreport build <trip> --lang lt --png
<dir> --ppi 70`). For a quick overview of many pages, make a contact sheet and look at it:

```python
from PIL import Image
from pathlib import Path
files = sorted(Path("<dir>").glob("*.png")); w, cols = 420, 5; h = int(w * 1.414)
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * w, rows * h), "white")
for i, f in enumerate(files):
    sheet.paste(Image.open(f).convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
sheet.save("<dir>/sheet.png")
```

Then open single pages at full size where something looks off.

## 2. What to check

**Facts and consistency**
- Times in the diary against the track and the summit table; dates and weekdays ("ilgasis savaitgalis").
- Numbering and naming used the same way everywhere (camps or nights counted the same in the diary and the
  captions; the same name for the same hut, col or section).
- Each fact in one place, not repeated with different numbers.
- Grades, altitudes and names against the user's guidebook; every peak in the general table has a grade
  if its route has one.
- Who took each photo and when; what each caption says against the picture and the diary.

**Language** (the `lithuanian-terminology` and `writing-report-text` skills)
- Terms from the glossary, the "Do not write" list, compass sides as adjectives, names untranslated.
- Grammar: case endings, agreement (gender of the person), verb forms, tense and perspective kept uniform.
- Phrases that read as translated or clumsy.

**Pages**
- Cover: long titles and subtitles do not collide; the cover photo is sharp.
- No heading left alone at a page foot, no nearly empty page, the map and profile on one page, photo
  captions not running off the page, sections that should fit a page do.

## 3. Report

A numbered list, most important first. For each finding: where (section, day, caption), what is wrong,
and the fix, or two or three options when it is a matter of taste or of facts only the user knows. Say
what you checked and found fine in one line. Keep it short enough to answer item by item ("1 – taip,
2 – antras variantas, 3 – ne").
