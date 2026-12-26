{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.sheet.reorder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.sheet.reorder.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.reorder.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | `` "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper leaves outside from `drawing.sheet.set`." `` | `` "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper or scale leaves outside from\n`drawing.sheet.set`." `` |
| ` /properties/outside/description ` | ` "After a change of paper or title block, the sheet's views whose boundary leaves its drawing\nspace or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice." ` | ` "After a change of paper, title block or scale, the sheet's views whose boundary leaves its\ndrawing space or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice." ` |

Native metadata comparison only; runtime compatibility is not verified.
