# Wiki rework plan

Goal: the wiki teaches modding through smashremix-plus-extra + `ssb64_model` + Blender,
not GoldEditor (GE). Old pages move to a Legacy Tools tab, nothing is deleted.

Conventions
- Stage example: Dream Land. Character examples: Mario and Kirby.
- Screenshots: real Blender (flatpak 5.3) / build output, stored next to each page.
- Every page: what you need, steps, what you get in the game, common errors. No "TODO".
- Source of truth for behaviour: the repo's *_guide.md files and scripts/ssb64_model/README.md
  (link to them for reference detail, don't copy them).

## Nav (new)

1. Home / Start here
2. Getting started: setup, building, quick tour
3. Characters
4. Stages
5. Items and assists
6. Effects and sound
7. Reference
8. Legacy Tools (GE era)

## Items

| # | Item | Content |
|---|------|---------|
| 0 | Infrastructure | mkdocs nav (Legacy Tools tab), move old pages to docs/Legacy/ with redirects, banner on each legacy page, screenshot recipe (Blender flatpak, headless or on-screen) |
| 1 | Home + Getting started | What +Extra is, folder layout, requirements, first build, running in an emulator, `build_single_*` |
| 2 | Blender + ssb64_model setup | Install addon/panels, export a model from the ROM (Mario), the N64 panels, import back, "Write Game Files" |
| 3 | Characters 1: new fighter from Mario | `new_character.py`, config.yaml tour, build, test |
| 4 | Characters 2: model | Edit/replace model in Blender, polygon limits (keep the table), textures, transparent textures, materials, costumes, expressions |
| 5 | Characters 3: rig and animations | Joint attributes, add/remove joints, animation export/import, flags, shield pose, ECB/hurtboxes |
| 6 | Characters 4: moves and code | Moveset editor, ASM hooks, specials, Kirby copy ability (Kirby example), CSS portrait, series logo, victory theme |
| 7 | Stages: Dream Land | Export stage, N64 Stage panel, rooms/layers, vertex colouring (existing images get redone), collision, camera, music, hazards, build |
| 8 | Items | Extra items guide walk-through with a simple example |
| 9 | Assists | Assist trophy folder, move runner |
| 10 | GFX and sound | GFX guide (keep the 0x.. webm table in Legacy or Reference), FGM, music MIDI to bin |
| 11 | Reference | Config keys, file formats (stage collision, ITAttributes), glossary, tools list (Noesis, hex editor, emulators) |
| 12 | Legacy | Move + label every current page; fix links; short "what is outdated" note per page, keep GE steps |

## Existing pages → fate

| Page | Fate |
|------|------|
| Getting Started/Tools | Rewrite (item 1), old text to Legacy |
| software/blender | Rewrite (item 2) |
| characters/modelimport | Polygon table kept, moved to item 4 |
| characters/characterRigModification (851 lines, GE) | Legacy; replaced by items 4 and 5 |
| characters/animationimporting/exporting/flags | Legacy; flags content reused in item 5 |
| characters/shieldpose | Legacy; replaced in item 5 |
| characters/addingexternalfiletocharacter | Legacy; replaced by `files:` in item 3/11 |
| characters/transparenttextures | Item 4 |
| characters/gfx | Keep table of effects in item 10; GE steps to Legacy |
| stages/stageimport | Item 7 (vertex colour images reused or redone) |
| testing/* | Legacy (scratch pages) |
| index pages | Rewritten |

## Order

0 → 1 → 2 → 3 → 4 → 5 → 7 → 6 → 8/9/10 → 11 → 12 (12 is partly done in 0 so nothing is
ever lost; the rest is link cleanup).

Each item = one session: draft, run the real commands, take screenshots, check `mkdocs build`
for warnings, then commit.

Rule: never say "appender" in the wiki. The public repo is smashremix-plus-extra (guides, scripts and
build_options.yaml at its root); "appender/" only exists in the private smashremix-extra.
- Page headings: "What you'll need" (not "You need").
