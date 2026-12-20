# From worksheet to reusable carousel planner

**First release goal** — A small business owner can describe an offer in chat, revise one slide, and give a designer a usable brief without access to Beyond Normal Media’s workspace.

## What works today

The seven story maps in [index.html](index.html) already encode editorial decisions. A three-slide offer moves from hook to insight to response. Six slides introduce a proof step. Preserve those decisions and the browser’s free, local workflow.

The maps, storage and text export all live in the page. Agents have no standalone instructions or structured brief to exchange. Copy omits review status, and Reset clears all storage for the origin. The hosted link requires workspace access. The repository has no automated tests or explicit reuse license.

## Proposed milestones in delivery order

### 1. Define the brief and test the existing maps

Extract the seven maps into one JSON resource shared by the worksheet and skill. Define a versioned schema for project, goal, audience, need, CTA, ordered slides and unresolved checks. Give each slide a role, format, copy, visual direction and optional evidence source. Keep human approval separate from generated suggestions.

**Done when** automated tests cover lengths 1–7, reject mismatched counts and preserve the closing action, including the combined message and CTA on a single slide. Use the [bakery example](README.md#example-a-bakery-taking-weekend-preorders) as the first fixture.

### 2. Pilot an installable skill

Package SKILL.md, maps, schema, sample prompts and expected briefs together. Document installation for one tested agent host. Ask only for missing essentials, recommend the shortest suitable map, draft the brief and support targeted edits. Return readable text by default and JSON for the worksheet. Leave unsupported proof and image rights open for review.

**Done when** a fresh install handles a bakery preorder, a service FAQ and a customer story with no verified quote. Changing the bakery deadline updates every affected reference and preserves unrelated copy. A missing testimonial never becomes invented proof.

### 3. Make the worksheet the review app

Add validated JSON import, preview before replacing drafts, and export with unresolved checks. Render imported text safely. Limit Reset to planner keys, handle unavailable storage and clipboard access, and make Canva and logo instructions optional.

**Done when** an agent brief survives import, edit, reload and export without losing fields. Invalid files leave the current draft intact. Test keyboard navigation, mobile layout, long text in print and preservation of unrelated storage.

### 4. Release to outside users

Have the owner choose reuse terms and clear any brand assets. Provide an accessible HTTPS demo, a versioned skill download, installation guide, sample brief and privacy note distinguishing local drafts from data submitted to an agent host.

**Proposed pilot target** — Four of five external testers complete and export a usable brief within ten minutes unaided. Ask designers to flag missing copy, unclear visual instructions and unsupported claims. Fix any data loss or fabricated evidence before wider release.

## When to add a hosted agent app

Track where testers struggle. If transferring files repeatedly blocks completion, expose validation and brief rendering through an MCP tool and embed the editor in the chosen host. Reuse the same schema and test cases. Defer accounts, cloud storage, direct Canva creation and social publishing until users demonstrate a need for each.
