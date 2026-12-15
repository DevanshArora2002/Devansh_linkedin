# Devansh's daily quant LinkedIn posts

A daily scheduled task writes a LinkedIn post on ML & markets, derivative pricing, asset pricing, quant investing, or risk/volatility models, renders a handwritten-style notes image for it, and schedules it through Buffer for 08:00 UTC.

- `AUTOMATION.md`: the step-by-step playbook each run follows
- `generator/render_notes.py`: turns a JSON spec into the notes image (`python3 generator/render_notes.py spec.json out.png`)
- `posts/<date>/`: spec, image, and post text for each day
- `posts/log.md`: what was posted, used to rotate topics and avoid repeats
- `fonts/`: Kalam, Caveat, Shantell Sans (SIL Open Font License) and DejaVu Sans (free license), used by the renderer
