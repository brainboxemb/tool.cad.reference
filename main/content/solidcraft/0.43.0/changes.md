{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.43.0",
  "title": "SolidCraft 0.43.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.43.0/changes-from-0.42.0.json)

## Registry changes from 0.42.0

11 added · 0 removed · 26 changed · 621 unchanged.

### Registry: added (11)

| Command | Change summary |
| --- | --- |
| [diagnostics.report\_issue](changes/registry-diagnostics.report_issue.md) | New native record |
| [diagnostics.report\_issue\_status](changes/registry-diagnostics.report_issue_status.md) | New native record |
| [plugin.remove](changes/registry-plugin.remove.md) | New native record |
| [tab.view.activate](changes/registry-tab.view.activate.md) | New native record |
| [tab.view.close](changes/registry-tab.view.close.md) | New native record |
| [tab.view.duplicate](changes/registry-tab.view.duplicate.md) | New native record |
| [tab.view.list](changes/registry-tab.view.list.md) | New native record |
| [tab.view.move](changes/registry-tab.view.move.md) | New native record |
| [tab.view.open](changes/registry-tab.view.open.md) | New native record |
| [tab.view.rename](changes/registry-tab.view.rename.md) | New native record |
| [tab.view.reopen](changes/registry-tab.view.reopen.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (26)

| Command | Change summary |
| --- | --- |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.links](changes/registry-component.links.md) | params |
| [component.relink](changes/registry-component.relink.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [occurrence.move](changes/registry-occurrence.move.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [plugin.install](changes/registry-plugin.install.md) | params |
| [sketch.create](changes/registry-sketch.create.md) | params |
| [sketch.move3d](changes/registry-sketch.move3d.md) | params |
| [sketch.slot.arc\_center](changes/registry-sketch.slot.arc_center.md) | params |
| [sketch.slot.arc\_three\_point](changes/registry-sketch.slot.arc_three_point.md) | params |
| [sketch.slot.center\_point](changes/registry-sketch.slot.center_point.md) | params |
| [sketch.slot.center\_to\_center](changes/registry-sketch.slot.center_to_center.md) | params |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | params |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [view.back](changes/registry-view.back.md) | params |
| [view.bottom](changes/registry-view.bottom.md) | params |
| [view.front](changes/registry-view.front.md) | params |
| [view.isometric](changes/registry-view.isometric.md) | params |
| [view.left](changes/registry-view.left.md) | params |
| [view.navigator](changes/registry-view.navigator.md) | params |
| [view.right](changes/registry-view.right.md) | params |
| [view.top](changes/registry-view.top.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.43.0/schema-changes-from-0.42.0.json)

## Typed schema changes from 0.42.0

11 added · 0 removed · 29 changed · 618 unchanged.

### Typed schema: added (11)

| Command | Change summary |
| --- | --- |
| [diagnostics.report\_issue](changes/schema-diagnostics.report_issue.md) | New native record |
| [diagnostics.report\_issue\_status](changes/schema-diagnostics.report_issue_status.md) | New native record |
| [plugin.remove](changes/schema-plugin.remove.md) | New native record |
| [tab.view.activate](changes/schema-tab.view.activate.md) | New native record |
| [tab.view.close](changes/schema-tab.view.close.md) | New native record |
| [tab.view.duplicate](changes/schema-tab.view.duplicate.md) | New native record |
| [tab.view.list](changes/schema-tab.view.list.md) | New native record |
| [tab.view.move](changes/schema-tab.view.move.md) | New native record |
| [tab.view.open](changes/schema-tab.view.open.md) | New native record |
| [tab.view.rename](changes/schema-tab.view.rename.md) | New native record |
| [tab.view.reopen](changes/schema-tab.view.reopen.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (29)

| Command | Change summary |
| --- | --- |
| [appearance.copy](changes/schema-appearance.copy.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [component.cycle\_color](changes/schema-component.cycle_color.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (3 paths) |
| [component.links](changes/schema-component.links.md) | output: modified (1 paths) |
| [component.relink](changes/schema-component.relink.md) | input: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (5 paths) |
| [occurrence.move](changes/schema-occurrence.move.md) | input: modified (6 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (1 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (1 paths) |
| [plugin.install](changes/schema-plugin.install.md) | input: modified (4 paths), output: modified (11 paths) |
| [select.same\_look](changes/schema-select.same_look.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [sketch.create](changes/schema-sketch.create.md) | input: modified (3 paths) |
| [sketch.move3d](changes/schema-sketch.move3d.md) | input: modified (5 paths), output: modified (3 paths) |
| [sketch.move\_points](changes/schema-sketch.move_points.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [sketch.slot.arc\_center](changes/schema-sketch.slot.arc_center.md) | input: modified (4 paths) |
| [sketch.slot.arc\_three\_point](changes/schema-sketch.slot.arc_three_point.md) | input: modified (4 paths) |
| [sketch.slot.center\_point](changes/schema-sketch.slot.center_point.md) | input: modified (4 paths) |
| [sketch.slot.center\_to\_center](changes/schema-sketch.slot.center_to_center.md) | input: modified (4 paths) |
| [sketch.slot.overall](changes/schema-sketch.slot.overall.md) | input: modified (4 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (3 paths) |
| [view.back](changes/schema-view.back.md) | input: modified (1 paths) |
| [view.bottom](changes/schema-view.bottom.md) | input: modified (1 paths) |
| [view.front](changes/schema-view.front.md) | input: modified (1 paths) |
| [view.isometric](changes/schema-view.isometric.md) | input: modified (1 paths) |
| [view.left](changes/schema-view.left.md) | input: modified (1 paths) |
| [view.navigator](changes/schema-view.navigator.md) | input: modified (6 paths), output: modified (6 paths) |
| [view.perspective](changes/schema-view.perspective.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [view.right](changes/schema-view.right.md) | input: modified (1 paths) |
| [view.top](changes/schema-view.top.md) | input: modified (1 paths) |
