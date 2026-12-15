# Daily LinkedIn post: playbook

Each daily run follows these steps exactly. A post goes out at **08:00 UTC** every day on the Buffer LinkedIn channel "Devansh Arora".

## Fixed IDs
- Buffer organization: `6b212e21975068a12af1b64d` ("My organization", account timezone Asia/Kolkata, so 08:00 UTC = 13:30 +05:30)
- Buffer LinkedIn channel: `6b212e89b77058c040d0088a`

## Topics (rotate; never repeat a sub-topic already in `posts/log.md`)
1. Machine Learning and Financial Markets
2. Derivative Pricing
3. Asset Pricing
4. Quant Investing
5. Risk Management and Volatility Models

Pick the topic that has gone longest without a post (see the log), then a specific, concrete sub-topic within it (one model, result, or idea, e.g. "Black-Scholes delta hedging P&L", "Fama-French 5-factor", "purged k-fold CV for financial ML").

## Steps
1. Today's date (UTC) is `D`. If `posts/D/` already exists and `posts/log.md` lists `D` as scheduled, stop: nothing to do.
2. Write `posts/D/spec.json` for the handwritten notes image (format in the docstring of `generator/render_notes.py`):
   - `title`: short topic name in CAPS (fits in the cloud, max ~22 chars)
   - `tag`: `DAY-N` where N = number of entries in the log + 1
   - `author`: `By Devansh Arora`
   - `banner`: the sub-topic
   - 6 to 9 blocks mixing heading, text, def, formula, arrow, and one closing box. Keep every math claim correct. Greek letters and sub/superscripts are fine.
3. Render: `python3 generator/render_notes.py posts/D/spec.json posts/D/notes.png`, then **look at the PNG**. Text must not overflow the footer line, the title must sit inside the cloud, nothing overlapping. Fix the spec and re-render if needed.
4. Write `posts/D/post.md`: the LinkedIn text, 180 to 300 words. A hook first line, plain explanation, the key formula or result, one practical implication, a question to the reader, 4 to 6 hashtags ending with `#QuantNotes`. No hype, no emojis spam, no invented statistics: every number must be standard and checkable.
5. Upload the PNG to Buffer (`upload_client_file`, from a copy in `/mnt/user-data/outputs/`), then `create_post` on the channel above with `schedulingType: automatic`, `mode: customScheduled`, `dueAt: <D>T13:30:00+05:30`, the post text, and the image with alt text. If the run is already past 08:00 UTC, use `mode: shareNow` instead.
6. Append a line to `posts/log.md`: `| D | topic | sub-topic | buffer post id |`.
7. Commit `posts/D/` and the log, push to `main`.
