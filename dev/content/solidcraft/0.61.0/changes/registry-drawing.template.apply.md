{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.template.apply — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.template.apply.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.template.apply.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"template: a built-in's name (drawing.template.list) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); dry_run?: true to answer without changing anything. Each sheet takes the paper, drawing border and title block of the template's sheet in its place (its last for sheets past its own); text typed over a cell stays while the new block has a text cell of that name. Nothing moves → changed: [{sheet, paper, border, title_block, lost: [cells whose typed text is dropped]}] for each sheet that changes, outside: the views on a restyled sheet that fall outside its drawing space or over its title block (as drawing.sheet.set lists them), dry_run. One undo step, none when nothing changes."
```

**0.61.0**

```json
"template: a built-in's name (drawing.template.list) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); dry_run?: true to answer without changing anything. Each sheet takes the paper, drawing border and title block of the template's sheet in its place (its last for sheets past its own); text typed over a cell stays while the new block has a text cell of that name. The sketches and notes of its sheet format (drawing.template.import) give way to the template's; others stay. Nothing moves → changed: [{sheet, paper, border, title_block, format?, lost: [cells whose typed text is dropped]}] for each sheet that changes, outside: the views on a restyled sheet that fall outside its drawing space or over its title block (as drawing.sheet.set lists them), dry_run. One undo step, none when nothing changes."
```

Native metadata comparison only; runtime compatibility is not verified.
