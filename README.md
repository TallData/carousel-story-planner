# Carousel Story Planner

Plan a social carousel in 1–7 slides, from hook to call to action. Use Beyond Normal Media’s browser worksheet to map each slide’s purpose, draft copy, choose visuals, and hand your designer a production brief by clipboard or PDF.

## Install the agent skill

Copy the complete [carousel-story-planner folder](skills/carousel-story-planner) to `~/.agents/skills/carousel-story-planner` for Codex, or to the skills directory of a compatible Agent Skills host. Start a fresh session. The host supplies the AI. No API key goes into the worksheet.

> Use $carousel-story-planner to create a three-slide Instagram carousel for nearby brunch hosts. We offer two pastry boxes for Saturday pickup. Preorders close Thursday via our bio link. Include brief.json.

Ask for a revision such as “Move the deadline to Wednesday and preserve the visuals.” Check that the closing slide and campaign CTA agree. For an FAQ, try “Explain what to bring to a first design consultation.” For a customer story without evidence, expect a request for facts or a flagged placeholder.

## Edit a brief

Open the local worksheet and select **Import JSON**. Try the [bakery example](skills/carousel-story-planner/references/bakery.json) or save the agent's JSON block as a .json file. Preview the brief before replacing your campaign. Download your existing draft first. Import replaces all saved lengths and reopens human review checks.

Edit copy, visuals, sources and open questions. Changing length switches to separate slide notes for that length. **Download JSON** saves the active sequence and review status. Attach that file to a later agent session for another revision. Only share material you are comfortable sending to your agent provider.

## Internal beta workflow

- **Choose a campaign.** Lead generation, podcast promotion, thought leadership and client story each suggest a structure. Selecting a template sets the length only when the active sequence is blank. Add voice examples and visual constraints before handing a draft to an agent.
- **Compare revisions.** Import shows current and incoming values. Cancel keeps your draft. Replacing resets all six checks and changes Cleared assets to Pending. Save a JSON backup first. Optional template, voice, guidelines, asset and clearance fields extend version 1. Use this worksheet for extended briefs because older validators reject extra keys.
- **Check rights.** Put evidence in Source and the production reference or timecode in Asset. Replacing the reference reopens clearance. Choose No asset for a text-only treatment. Never put credentials in links. The checklist records human review and cannot establish legal permission.
- **Review changes.** Editing the brief clears previous checks. If another tab writes to the same draft, the older view pauses autosave. Download that view before reloading. Use one editing tab at a time.
- **Prepare Canva copy.** Resolve review items, fill campaign fields, copy and visual direction, clear referenced assets and photo slides, then complete the checklist. Canva CSV produces one row per slide with Page and Copy only. In Canva Bulk Create, upload the CSV and map Copy to a text element on a single-page template. Review line breaks, any protective apostrophe before a formula-like value, and image placement manually. The worksheet never uploads data to Canva.

### Check skill activation

Start a new Codex session after installation. Confirm carousel-story-planner appears in the skill list. Without naming the skill, ask “Plan a three-slide Instagram carousel for our Saturday pastry boxes. Local hosts can preorder via the bio link by Thursday. Return editable worksheet JSON.” Verify the session actually selected the skill by inspecting its skill activity or a read of SKILL.md. Validate the saved file with the command below, substituting its path for the bakery example. Discovery and valid JSON alone do not demonstrate automatic activation.

## Development checks

Run from the repository root with Node 18+ and, for the browser test, Python Playwright and Chromium installed.

```sh
node skills/carousel-story-planner/scripts/validate.cjs skills/carousel-story-planner/references/bakery.json
node sync.cjs --check
python tests/worksheet.py
```

After changing the skill maps, schema or validator, run `node sync.cjs` and commit the updated index.html. The validator also enforces the role and format sequence for each length.

[Run locally](#run-locally) · [Read the original development roadmap](ROADMAP.md)

[Open the hosted worksheet](https://bnm-story-map-copy.beyond-norma-4691.chatgpt.site) (Beyond Normal Media workspace access required).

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
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000). Serving it from localhost gives the browser the secure context needed for **Copy production brief**. Drafts stay in the browser on the device where you entered them. Copy or print a brief before starting a new campaign if you want to keep it.
