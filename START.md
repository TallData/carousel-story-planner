# Carousel Story Planner • 1.0.0
Version 1.0.0 · Worksheet brief v1 · Campaign backup v1

Back up existing drafts before upgrading. The worksheet works independently of the agent skill.

## Open the editor
Extract the distribution ZIP. Open worksheet.html in a current Chrome browser. For reliable local storage and clipboard support, serve the extracted folder with `python3 -m http.server 8000 --bind 127.0.0.1` and open http://127.0.0.1:8000/worksheet.html. Use the same address to return to your draft. File storage can vary by browser. Save a full backup before leaving.

Import bakery.json to practice. **Active brief JSON** exports one sequence for the agent. **Back up all lengths** includes every populated alternative. Import replaces your campaign, including other lengths. Check the list of affected lengths before confirming. Copy selected edits manually if you need to keep other alternatives. Restoring reopens checks and cleared assets. Keep backups and production PDFs private because they may include source and permission details.

## Claude and Claude Code

Download **claude-carousel-story-planner.zip** from the [GitHub release](https://github.com/TallData/carousel-story-planner/releases/tag/v1.0.0) or find it inside the full bundle. For Claude accounts with custom skills enabled, upload that inner ZIP, still compressed, using the Skills settings. Enable the skill and start a new chat. For Claude Code, extract the folder to `~/.claude/skills/carousel-story-planner/`. Confirm SKILL.md is directly inside that folder.

Try “Turn our Saturday library reading into a three-slide Instagram carousel. Ask neighbors to reserve at the front desk. Return the editable worksheet brief as JSON.” Save only the JSON object if the agent returns text. Import it into the worksheet. The Claude build shares the instructions and schema with Codex and omits Codex-specific metadata. Live Claude activation has not been verified.

## Codex
Extract carousel-story-planner.zip and put its single carousel-story-planner folder in ~/.agents/skills/ on a Mac or Linux machine with Codex. On Windows use the .agents/skills directory inside your user profile. Move any older version outside the skills directory first. Confirm SKILL.md and VERSION are directly inside the installed folder. Restart Codex and confirm the skill appears. To roll back, move version 1.0.0 outside the skills directory and restore your earlier folder.

Try “Plan a three-slide carousel for our Saturday library reading. Ask neighbors to reserve at the front desk. Return editable worksheet JSON.” Use only approved material with your agent provider.

For structural validation run `python3 scripts/check.py brief.json` inside the installed folder. Python 3.9+ works without Node. A working Node installation runs the JavaScript validator first. Validation errors still require correction. With Node only use `node scripts/validate.cjs brief.json`.

## Review before handoff
Keep reminders in review, actual photo references in asset and documented permissions in rights. The editor removes literal No asset placeholders and reopens contradictory permissions. For photo slides enter a real reference and supporting evidence before choosing Cleared. A typed entry cannot prove ownership.

For Canva CSV complete the campaign fields, slide copy and visual directions. Resolve every review item and clearance warning, then confirm all six checks. The local CSV contains only Page and Copy. Inspect any protective apostrophe on formula-like text. This build never uploads to Canva or publishes a campaign.

## Changing assets and importing revisions
Back up before changing an asset reference. Any edit to that reference clears its previous rights evidence. Re-enter evidence after checking coverage for the new file. Clearing a saved permission asks you to confirm the exact file and record. Cancel leaves the existing status in place. Restricted assets stay restricted on reference edits.

During import, check the deletion warning separately from the active brief change count. The PDF includes private creative decisions, sources and permissions. Only the CSV is limited to slide numbers and copy.

## License

[MIT](LICENSE) covers the original code, documentation, prompts and examples. See [NOTICE](NOTICE) for scope.
