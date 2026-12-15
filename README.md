# Devansh's daily quant LinkedIn posts

A weekly scheduled task drafts a deep-dive LinkedIn post (one topic explored over a multi-week series, with verified paper citations), renders handwritten-style notes images, and saves it as a Buffer draft. Nothing is posted until Devansh approves it in chat.

- `AUTOMATION.md`: the step-by-step playbook each run follows
- `generator/render_notes.py`: turns a JSON spec into the notes image (`python3 generator/render_notes.py spec.json out.png`)
- `posts/<date>/`: spec, image, and post text for each day
- `series/`: episode plans for each deep-dive series
- `posts/log.md`: what was drafted, approved and posted
- `fonts/`: Kalam, Caveat, Shantell Sans (SIL Open Font License) and DejaVu Sans (free license), used by the renderer
