# Weekly LinkedIn deep dive: playbook

One post a week, in a **series** that explores one topic in depth (current series: `series/01-volatility-models.md`). Every post cites real, verified papers. **Nothing is published or scheduled without Devansh's explicit approval in chat.**

## Fixed IDs
- Buffer organization: `6b212e21975068a12af1b64d` ("My organization", timezone Asia/Kolkata)
- Buffer LinkedIn channel: `6b212e89b77058c040d0088a` ("Devansh Arora")
- Post time: 08:00 UTC = 13:30 +05:30

## Part A: weekly draft run (Saturday)
1. Read `posts/log.md` and the current series file. The next episode is the first one not marked posted or scheduled. If a draft from an earlier week is still "awaiting approval", do not draft a new one: remind Devansh of the pending draft (resend its text and images) and stop.
2. **Pick the post day at random** among the weekdays (Monday to Friday) of the coming week, never a weekend (use `python3 -c "import random; print(random.choice([...]))"`). Post date `D`, time 08:00 UTC.
3. **Research and verify citations.** For each paper you will cite, run a web search and confirm authors, year, exact title, journal, volume, issue, pages and DOI from the publisher/DOI/JSTOR/SSRN page. Record the source URL for each in `posts/D/citations.md`. Cite 2 to 4 papers. Any reference you cannot verify is dropped, never guessed.
4. **Write the content in depth.** This is a deep dive, not an overview:
   - Show the key derivation step by step (each step on its own line), and state assumptions.
   - Give intuition and one concrete practical implication (risk, pricing, or trading).
   - Every formula and number must be correct and standard. Re-derive every result yourself and check numbers with a quick Python calculation.
   - Link back to last week's episode in one line, and tease next week's in one line.
5. **Notes images**: `posts/D/spec.json` with `{"pages": [page1, page2]}` (two pages; one is fine for a light episode). Title in the cloud = series name in caps; `tag` = `WEEK-N` (N = row count of the log + 1); `banner` = episode title. Page 1: concept + intuition. Page 2: the derivation + a closing box + a `refs` block with the verified short citations. Render with `python3 generator/render_notes.py posts/D/spec.json posts/D/notes.png` (produces `notes-1.png`, `notes-2.png`), then **open each PNG** and check: no text past the footer line, title inside the cloud, no overlaps. Fix and re-render as needed.
6. **Post text** `posts/D/post.md`: 250 to 400 words. Hook line; the idea; the derivation in brief (key equations); the practical implication; a "References" section listing the verified papers (Author (Year). Title. Journal.); a question to readers; 4 to 6 hashtags ending with `#QuantNotes`. No invented statistics.
7. **Save to Buffer as a DRAFT only**: copy the PNGs to `/mnt/user-data/outputs/`, upload each with `upload_client_file`, then `create_post` (or `edit_post` when the series file says to rework an existing draft) with `saveToDraft: true`, `schedulingType: automatic`, both images with alt text. Never use `shareNow`, `customScheduled` or `addToQueue` in this part.
8. Append to `posts/log.md`: `| D | series | episode | buffer post id | awaiting approval |`. Commit and push to `main`.
9. **Ask for approval**: with SendUserMessage send the full post text, the proposed post date, and the verified references with their source links; send the images with SendUserFile. End by asking: approve as is, request changes, or pick another day. Then stop.

## Part B: when Devansh replies (in that run's conversation or any other chat)
- **Approve**: `edit_post` on the draft with `mode: customScheduled`, `dueAt: <D>T13:30:00+05:30`, `saveToDraft: false`. If D is now in the past or within 2 hours, ask which day instead. Update the log status to `scheduled`, commit, push, and confirm the date and time.
- **Changes requested**: apply them, re-render, re-upload, update the draft, update the repo, and ask again. Never schedule edited content without a fresh approval.
- **Reject / skip**: leave it as a Buffer draft, mark the log `skipped`; that episode is drafted again next week.
