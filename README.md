# Carousel Story Planner • 1.0.0

Turn a campaign idea into a 1–7 slide social carousel with Beyond Normal Media’s skills for ChatGPT, Codex and Claude. Review the copy, visuals and permissions in the browser worksheet, then export a production brief or Canva-ready CSV.

[Installation](START.md) · [Changes](CHANGELOG.md) · [Release process](RELEASE.md)

## Install in ChatGPT

1. [Download carousel-story-planner.zip](https://raw.githubusercontent.com/TallData/carousel-story-planner/851d5a3b08f805efe0f37b19fb1884dfa86ace96/downloads/carousel-story-planner.zip) and keep it zipped. Use the skill ZIP, not the full worksheet bundle.
2. In a workspace with skill uploads enabled, open [ChatGPT Skills](https://chatgpt.com/skills) or go to **Plugins → Skills**.
3. Choose **Add skill → Upload from your computer** and select the ZIP. Wait for **Skill uploaded** and confirm `carousel-story-planner` appears in the list.
4. Start a new chat and try either prompt below.

### Example prompts

**LinkedIn**

> Plan a three-slide LinkedIn carousel for event organizers showing how one conference panel can become several pieces of content. End with an invitation to book a discovery call. Include visual direction and a downloadable editable worksheet JSON brief. Leave approvals unchecked.

**Instagram**

> Create a three-slide Instagram carousel inviting neighbors to a free Saturday library reading. Ask them to reserve a seat at the front desk. Flag missing details for review and include brief.json.

**Automatic activation verified in ChatGPT.** In a live LinkedIn test, ChatGPT selected the skill without being asked by name. The downloaded brief passed validation with three slides, the discovery call CTA and all six approvals unchecked.

To check your run, expand **Worked for…** and open the tool details. Look for **Used carousel-story-planner skill**. If it doesn’t appear, try starting your prompt with “Use Carousel Story Planner.”

Download the JSON and choose **Import JSON** in the [browser worksheet](https://raw.githubusercontent.com/TallData/carousel-story-planner/851d5a3b08f805efe0f37b19fb1884dfa86ace96/downloads/carousel-story-planner-1.0.0.zip) after extracting the full bundle. Review facts and image permissions before approving the brief.

## Claude and Claude Code

Download **claude-carousel-story-planner.zip** from the [GitHub release](https://github.com/TallData/carousel-story-planner/releases/tag/v1.0.0) or find it inside the full bundle. For Claude accounts with custom skills enabled, upload that inner ZIP, still compressed, using the Skills settings. Enable the skill and start a new chat. For Claude Code, extract the folder to `~/.claude/skills/carousel-story-planner/`. Confirm SKILL.md is directly inside that folder.

Try “Turn our Saturday library reading into a three-slide Instagram carousel. Ask neighbors to reserve at the front desk. Return the editable worksheet brief as JSON.” Save only the JSON object if the agent returns text. Import it into the worksheet. The Claude build shares the instructions and schema with Codex and omits Codex-specific metadata. Live Claude activation has not been verified.

## Codex

Copy the complete [carousel-story-planner folder](skills/carousel-story-planner) to `~/.agents/skills/carousel-story-planner` for Codex, or to the skills directory of a compatible Agent Skills host. Start a fresh session. The host supplies the AI. No API key goes into the worksheet.

> Use $carousel-story-planner to create a three-slide Instagram carousel for nearby brunch hosts. We offer two pastry boxes for Saturday pickup. Preorders close Thursday via our bio link. Include brief.json.

Ask for a revision such as “Move the deadline to Wednesday and preserve the visuals.” Check that the closing slide and campaign CTA agree. For an FAQ, try “Explain what to bring to a first design consultation.” For a customer story without evidence, expect a request for facts or a flagged placeholder.

## Edit a brief

Open the local worksheet and select **Import JSON**. Try the [bakery example](skills/carousel-story-planner/references/bakery.json) or save the agent's JSON block as a .json file. Preview the brief before replacing your campaign. Download your existing draft first. Import replaces all saved lengths and reopens human review checks.

Edit copy, visuals, sources and open questions. Changing length switches to separate slide notes for that length. **Active brief JSON** saves the active sequence and review status. Attach that file to a later agent session for another revision. Only share material you are comfortable sending to your agent provider.

## Production workflow

- **Choose a campaign.** Lead generation, podcast promotion, thought leadership and client story each suggest a structure. Selecting a template sets the length only when the active sequence is blank. Add voice examples and visual constraints before handing a draft to an agent.
- **Compare revisions.** Import shows current and incoming values. Cancel keeps your draft. Replacing resets all six checks and changes Cleared assets to Pending. Use **Back up all lengths** before importing. To restore, use **Import JSON** with carousel-all-lengths.json. Preview lists replaced and missing lengths. Only the active sequence gets a field comparison. Recheck permissions after every restore. Optional template, voice, guidelines, asset, rights and clearance fields extend version 1. Use this worksheet for extended briefs because older validators reject extra keys.
- **Check rights.** Keep editorial evidence in Source, the production reference or timecode in Asset and the permission record in Rights. Editing any of these or the visual direction reopens clearance. Changing the asset reference also clears its rights evidence. Photo slides require a cleared reference and rights evidence. Choose No asset only for non-Photo text-only slides. Never put credentials in links. The checklist records human review and cannot establish legal permission.
- **Review changes.** Editing the brief clears previous checks. If another tab writes to the same draft, the older view pauses autosave. Download that view before reloading. Use one editing tab at a time.
- **Prepare Canva copy.** Resolve review items, fill campaign fields, copy and visual direction, clear referenced assets and photo slides, then complete the checklist. Canva CSV produces one row per slide with Page and Copy only. In Canva Bulk Create, upload the CSV and map Copy to a text element on a single-page template. Review line breaks, any protective apostrophe before a formula-like value, and image placement manually. The worksheet never uploads data to Canva.

### Check Codex skill activation

Start a new Codex session after installation. Confirm carousel-story-planner appears in the skill list. Without naming the skill, ask “Plan a three-slide Instagram carousel for our Saturday pastry boxes. Local hosts can preorder via the bio link by Thursday. Return editable worksheet JSON.” Verify the session actually selected the skill by inspecting its skill activity or a read of SKILL.md. Validate the saved file with the command below, substituting its path for the bakery example. Discovery and valid JSON alone do not demonstrate automatic activation.

## Development checks

Run from the repository root with Node 18+, Python 3.9+, Codex CLI, Playwright, Chromium and pdftotext installed. For brief validation alone run python3 skills/carousel-story-planner/scripts/check.py brief.json. Python handles validation if Node cannot start.

```sh
node skills/carousel-story-planner/scripts/validate.cjs skills/carousel-story-planner/references/bakery.json
node sync.cjs --check
python tests/check_install.py
python tests/worksheet.py
python tests/rc2.py
```

After changing the skill maps, schema or validator, run `node sync.cjs` and commit the updated index.html. The validator also enforces the role and format sequence for each length.

[Run locally](#run-locally) · [Read the original development roadmap](ROADMAP.md)


## How a small business can use it

1. **Set one goal.** Name the campaign, write who it is for and what they need, and pick one next action, such as booking an appointment, placing a preorder, or saving a checklist.
2. **Choose a length.** Use 1 slide for a simple announcement, 2–3 for a quick tip or offer, or 4–7 for a story that needs context, proof, or a takeaway.
3. **Write one job per slide.** Fill in a headline or notes for each prompt. Use the suggested mix of photos, text, and diagrams to keep the carousel easy to follow.
4. **Review before design.** Use the checklist to confirm image permissions, source claims and quotes, and check that the final call to action matches the goal.
5. **Hand off the brief.** Select **Copy production brief** for a plain-text summary of the campaign and slide notes, or use **Export PDF** to open the browser's print dialog. Use the brief to build the final slides in Canva or another design tool.

## Example: A bakery taking weekend preorders

**Goal:** Get more Saturday pickup orders. **Audience:** Nearby customers planning a weekend gathering. **Call to action:** Preorder by Thursday through the bakery's link in bio.

| Slide | Job | Draft copy or visual |
| --- | --- | --- |
| 1 | Hook | “Hosting brunch this weekend?” with a photo of the pastry box. |
| 2 | Insight | “Pick one of two pastry boxes and collect it Saturday morning.” |
| 3 | Response | “Preorder by Thursday. Use the link in our bio.” |

## Run locally

This is a single static HTML page. The worksheet uses built-in prompts and local browser storage for drafts. It needs no build step, API key, or AI service.

From the repository root, run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Serving it from localhost gives the browser the secure context needed for **Copy production brief**. Drafts stay in the browser on the device where you entered them. Select **Back up all lengths** before starting a new campaign if you want to keep it.

## License

[MIT](LICENSE) covers the original code, documentation, prompts and examples. See [NOTICE](NOTICE) for scope.
