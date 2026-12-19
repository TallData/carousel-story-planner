# Carousel Story Planner

Plan a social carousel in 1–7 slides, from hook to call to action. Use Beyond Normal Media’s browser worksheet to map each slide’s purpose, draft copy, choose visuals, and hand your designer a production brief by clipboard or PDF.

[Run locally](#run-locally) · [Explore the proposed agent skill and app roadmap](ROADMAP.md)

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
