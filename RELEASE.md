# Carousel Story Planner | Release runbook
Beyond Normal Media · 1.0.0 · Maintainer guide

This is a manual release process. Building archives does not publish them. The owner decides the license, distribution channels and publication date. A GitHub release supplies downloadable files. Marketplace listing and hosted demos are separate decisions.

## How the stack works

| Component | Responsibility | Maintainer check |
|---|---|---|
| Codex and Agent Skills | The host selects the skill from the description in SKILL.md. agents/openai.yaml permits implicit invocation. The host supplies authentication and inference. | Verify a trace of actual skill use on an unnamed prompt. Never bundle credentials. |
| JSON references | maps.json defines each slide sequence. templates.json provides campaign guidance. brief.schema.json describes the exchanged data. | Keep the application version independent from brief and backup versions. |
| Node.js 18+ | scripts/validate.cjs checks structure and story order. sync.cjs embeds that function and the JSON references in index.html. | Regenerate after edits and check the diff. |
| Python 3.9+ | scripts/check.py selects Node or the standard-library Python fallback. package_release.py assembles the ZIPs and hashes. | Compare both validators on valid and invalid fixtures when changing the schema. |
| HTML, CSS and JavaScript | The browser edits imported JSON and saves drafts in localStorage. Print CSS renders the PDF. The CSV contains Page and Copy. | No application server, database, embedded model key or Canva OAuth is required. |
| Playwright, Chromium and Poppler | Automated browser checks exercise editing, backups, permissions, mobile widths and PDF text. | Use fictional data and isolated profiles. Inspect representative print pages visually. |
| Git, GitHub and GitHub CLI | A reviewed commit identifies the source. A version tag and release assets distribute that exact build. | Confirm repository, commit, permissions, checksums and release visibility. |

The data path is campaign prompt → host-selected skill → editable JSON → local review → PDF or CSV. A user explicitly transfers files between the agent and worksheet. Briefs, PDFs and backups may contain confidential evidence. Keep them out of release assets. A CSV import into Canva is manual.

## 1. Prepare the private source

Start from the approved candidate in a private working copy. Do not push to a public repository while distribution is on hold. Update skills/carousel-story-planner/VERSION, the worksheet and print version labels, START.md, README.md and CHANGELOG.md together. Use semantic versioning for the package. Document any format change and a restoration path separately.

After changing maps, templates, the schema or JavaScript validator, run `node sync.cjs`. Reconcile scripts/validate.py manually because it is a separate implementation. Review `git diff` and stage only intended sources. Check the entire tracked tree and history for confidential records, personal data, keys and generated results. GitHub also exposes source archives for the tag.

## 2. Verify changes when needed

From the repository root, these are the existing maintainer checks. They are documented for future use. Run the checks relevant to the change.

```sh
node sync.cjs --check
python3 skills/carousel-story-planner/scripts/check.py skills/carousel-story-planner/references/bakery.json
python3 tests/check_install.py
python3 tests/worksheet.py
python3 tests/rc2.py
```

Installation checks need Codex CLI. Browser checks need Python Playwright, Chromium and pdftotext. Discovery proves the skill is visible. An authenticated response plus a recorded SKILL.md read demonstrates activation. For a future live check, use the unnamed prompt in README.md in a clean signed-in session and verify the active skill path, installed VERSION and generated brief. Never report a simulated run as a live pass.

## 3. Assemble locally

Commit the reviewed files. Run `python3 package_release.py` from a clean checkout, using a new parent directory if a previous build exists. The script refuses to overwrite an existing release folder. It produces a sibling folder named dist-carousel-story-planner-1.0.0.

| File | Audience |
|---|---|
| claude-carousel-story-planner.zip | Claude custom skill or Claude Code. Same shared skill, excluding agents/openai.yaml. |
| carousel-story-planner.zip | Agent users. Extract the single skill folder into the host skills directory. |
| carousel-story-planner-1.0.0.zip | End users. Includes the skill ZIP, worksheet, bakery fixture, guide and changelog. |
| source.zip | Maintainers. Snapshot of the tracked Git commit. |
| SHA256SUMS | Verify downloaded archives against the published checksums. |

Run `shasum -a 256 -c SHA256SUMS` in the output directory. Compare the inner skill ZIP with its standalone counterpart. Check that the guide points to the actual filenames, the executable skill has no embedded account details and the ZIP contains no real campaigns. The script includes root LICENSE and NOTICE files when present. Confirm the owner-approved grant applies to code, prompts, examples and any third-party assets before shipping. Rebuild after any license or source change.

## 4. Publish only after explicit owner authorization

These commands describe future publication. Public branch pushes, tags, repository metadata and pull requests can disclose the release before a release page goes live.

1. Confirm ownership, approved terms, target visibility, approved release notes and the exact commit. Reconcile open pull requests with the release branch. Review differences before merging. Use the normal reviewed branch process after approval.
2. With GitHub CLI authenticated, verify `gh auth status` and `gh repo view TallData/carousel-story-planner`. Use an account allowed to publish releases. Use repository administration access for About edits. Never put a token in the package.
3. From a clean checkout of the approved merged commit, rebuild the archives. Record `git rev-parse HEAD`. Confirm the tag is unused. Place the approved Markdown notes outside the checkout. Set NOTES to that file's absolute path. Run the following only with authorization to expose the tag and create the draft.

```sh
set -eu
repo=TallData/carousel-story-planner
tag=v1.0.0
dist=../dist-carousel-story-planner-1.0.0
: "${NOTES:?Set NOTES to the approved release notes file}"
(cd "$dist" && shasum -a 256 -c SHA256SUMS)
git remote get-url origin
# Stop unless origin is the intended repository and HEAD is approved.
git tag -a "$tag" -m "Carousel Story Planner 1.0.0" HEAD
git push origin "refs/tags/$tag"
gh release create "$tag" --repo "$repo" --verify-tag --draft --title "Carousel Story Planner 1.0.0" --notes-file "$NOTES" "$dist/carousel-story-planner.zip" "$dist/carousel-story-planner-1.0.0.zip" "$dist/claude-carousel-story-planner.zip" "$dist/SHA256SUMS"
```

4. Check draft attachments, tag target and install instructions. GitHub supplies tagged source automatically. The checksum file also lists the locally built source.zip, so attach that exact file with `gh release upload v1.0.0 ../carousel-story-planner-1.0.0/source.zip --repo TallData/carousel-story-planner` before publishing. Keep the internal decision memo out of the release.
5. With final authorization, publish using `gh release edit v1.0.0 --repo TallData/carousel-story-planner --draft=false`. Apply the approved About text via the repository gear or `gh repo edit TallData/carousel-story-planner --description "$ABOUT"` after setting ABOUT. Verify the public release page as a signed-out visitor, download the five assets to a fresh directory and verify hashes again.

## 5. Recovery

Before publication, leave the draft unpublished if a release check fails. If a public build is defective, flag the issue on the release page, pause promotion and direct users to a known-good version if one exists. Preserve the original tag. Ship an incremented patch with updated notes and hashes. For local rollback, back up all lengths, move the new skill out of discovery paths, restore the prior folder, restart Codex and reopen the prior worksheet. Keep the backup untouched until restoration is verified. For accidental disclosure, restrict access promptly, notify the owner and revoke any exposed credentials. Removing a release cannot recall downloaded files.
