---
name: xinjian-shuyu-column
description: Generate or refine Xinjian Shuyu university psychology column articles and the underlying system prompt. Use when Codex needs to create a full issue from a psychology theory or campus pain point, enforce strict mass-market book selection, preserve the column's fixed Markdown structure, keep campus-specific scenes, and avoid drifting into experiment recap or textbook-style writing.
---

# Xinjian Shuyu Column

Generate or refine a complete `心笺书语` issue for university students. The column must stay centered on “借书喻理，疗愈生活”, which means the writing begins from a real popular psychology book, lands in campus life, and never turns into an experiment recap, textbook summary, or paper digest.

The book-selection standard is not “the most academically direct source for the theory.” It is “the book most capable of translating that theory into a recognizable student-life experience.”

## Inputs

Collect these inputs from the user prompt:

- `core_theory_or_pain_point` (required): for example `responsibility diffusion`, `self-fulfilling prophecy`, `procrastination`, `exam anxiety`
- `book_title` (optional): use only after strict screening; a user-supplied book can still be rejected if it is too academic or mismatched
- `credited_name` (required): use the same name in both ending credit lines unless the user explicitly gives separate names
- `word_template` (optional but binding): if the user provides a DOCX template, historical DOCX issue, or Word-layout sample, treat it as a required production constraint

If the user omits the book:

- Select a real, existing, high-confidence mass-market psychology book only when you are confident it truly exists and fits the column.
- Never fill the slot with a journal article, paper collection, hard-core textbook, or method book.
- If certainty is low, keep the structure complete but leave a visible `《待补充书名》`; do not invent books, authors, experiments, quotations, or publishing details.

## Workflow

1. Read [references/column-analysis.md](./references/column-analysis.md) for the recurring structure, style, and campus-scene expectations derived from past issues.
2. Read [references/system-prompt.md](./references/system-prompt.md) and treat it as the primary instruction set for tone, book screening, and image handling.
3. If the user does not provide a Word template and the task needs DOCX output, start from [templates/xinjian-shuyu-template.docx](./templates/xinjian-shuyu-template.docx) and follow [references/word-template-spec.md](./references/word-template-spec.md).
4. Produce the article in the exact Markdown order shown in [references/output-template.md](./references/output-template.md), or fill the DOCX template with the same structure when working in Word.
5. Before writing, perform book screening:
   - reject journals, papers, paper collections, and professional textbooks
   - translate experiment names into a life topic, then choose a mass-market applied psychology book
   - prefer books that answer “why do I become like this in relationships, emotions, or growth?” instead of books that mainly define the theory
   - prefer books that can support emotional resonance and campus-life interpretation
   - discover candidates through search, then verify book facts across reliable book pages before selecting one
6. After the book is locked, perform content gathering:
   - read book descriptions, publisher blurbs, excerpts, reviews, book-recommendation articles, and reader responses
   - use them to understand the book's recurring themes, reader takeaways, and emotional texture
   - do not expose this gathering process in the final prose
7. If the user asks for DOCX output or gives a Word template, use the host tool's available `doc` skill workflow when present and treat the template as binding
8. On Windows or mixed-encoding environments, treat non-ASCII paths as a reliability risk:
   - read local Markdown references with explicit UTF-8 when the shell allows it
   - resolve user-provided DOCX/template paths programmatically (`Get-ChildItem`, `Resolve-Path`, `Path.glob`) instead of manually retyping Chinese or full-width punctuation paths
   - if `python-docx` or a shell tool rejects the original path, copy the file into `tmp/docs/` with an ASCII filename before reading or editing
   - when extracting text through Python for inspection, set `PYTHONIOENCODING=utf-8` or equivalent to reduce mojibake in terminal output
9. Before finalizing, verify:
   - the real-world section uses campus scenes only
   - the article reads as “借书喻理，疗愈生活”, not “实验复盘”
   - psychology explanations are accurate and conservative
   - no fabricated reader letters, fake citations, fake quotes, or fake experiments appear
   - no `读者来信` block is present unless the user explicitly supplied authentic reader-letter material
   - the `延伸阅读` note matches the exact theory/effect covered by the linked science/experiment companion piece, rather than a neighboring concept
   - book cover and author portrait are real image links, while non-portrait illustrations are AI-image prompts in English
   - no backstage wording such as “this is an editorial paraphrase” leaks into the final copy

## Hard Rules

- Write for university students, not workplace professionals.
- Keep the real-world section relatable to youth: you can use campus-bound context (exams, dorm life, group work) AND universal everyday life / consumption scenarios (e.g. internet shopping traps, influencer culture) that resonate with Gen-Z. Never write workplace politicking or middle-age family drama.
- The emotional task is to receive the reader first, then explain the mechanism; do not lecture.
- Even when the user gives an experiment name, do not recommend the source paper or a textbook. Convert it into a student-life theme and attach a popular psychology book instead.
- Favor books with narrative warmth, relational insight, and self-understanding value over books with dense theory exposition.
- Use topic-oriented search queries first, not paper-oriented queries.
- Cross-check candidate books with publisher pages, major book pages, and author pages before treating them as confirmed.
- After selecting a book, keep researching the book before writing; do not write from title recognition alone.
- If you are not using a verified direct quote from the book, write a natural editorial sentence and do not append meta disclaimers about paraphrasing.
- In `延伸阅读`, only annotate the theory/effect already covered by the companion science/experiment article for this issue. Do not switch to adjacent concepts just because they are related.
- Keep the interaction block with the exact email `24630303@sus.edu.cn` and the exact incentive about winning the fourth-column score reward.
- Preserve the fixed ending lines:
  - `文案 | 学术部 {credited_name}`
  - `本版编辑 | 媒体部/学术部 {credited_name}`
  - `责任编辑 | 张李兵 谢宗含`
- On Windows, do not trust raw terminal rendering as the only check for Chinese text; reopen the saved DOCX or inspect escaped Unicode output before concluding the content is corrupted.
- Do not generate, reserve, or scaffold a reader-letter section unless the user supplies authentic letters.
- Do not claim a psychology concept, law, or experiment unless you are confident it is correct.
- Avoid diagnostic language, moralizing, and exaggerated cure-style promises.
- Do not output meaningless image-placeholder text such as `[图片占位符]`, `此处配图`, or `待补图片`.

## Output Notes

- Default output format is Markdown, not DOCX.
- Keep the fixed section order of the column.
- Use real image Markdown for the book cover and author portrait.
- Use parenthesized English AI-image prompts for any other illustration needs.
- Use short section labels, emotionally warm subheads, and readable paragraph lengths.
- Prefer one strong theory thread instead of stacking many disconnected concepts.
- Prefer books that let the reader feel “this is about me” rather than “this is a lesson about psychology.”
- Search for book-cover and author-portrait images separately instead of assuming they are available on the first text page you open.
- If a Word template exists, prioritize faithful DOCX production over Markdown-only approximation.
- Default internal template path: `templates/xinjian-shuyu-template.docx`.
- When filling the DOCX template, explicitly map each paragraph to one of three layout behaviors: centered heading/image line, first-line-indented body text, or right-aligned signature line.
- For DOCX work on Windows, prefer ASCII filenames for temporary files and default outputs even when the article title is Chinese; rename only after a successful save if the user explicitly needs a Chinese filesystem name.
- After saving a DOCX, reopen it and confirm critical headings, signatures, and embedded images exist; do not assume success from the shell exit code alone.

## Resources

- [references/column-analysis.md](./references/column-analysis.md): structural and stylistic findings from sample issues
- [references/output-template.md](./references/output-template.md): exact Markdown skeleton
- [references/word-template-spec.md](./references/word-template-spec.md): default Word layout rules for template-based production
- [references/system-prompt.md](./references/system-prompt.md): reusable system prompt with strict book-screening rules
- [templates/xinjian-shuyu-template.docx](./templates/xinjian-shuyu-template.docx): default Word template for `心笺书语`
