{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.43.0",
  "title": "SolidCraft 0.43.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

## Registry changes from 0.42.0

[Exact JSON diff](../../../solidcraft/0.43.0/changes-from-0.42.0.json)

# 0.42.0 → 0.43.0

Registry comparison; not a runtime compatibility guarantee.

## Added (11)

- `diagnostics.report_issue`
- `diagnostics.report_issue_status`
- `plugin.remove`
- `tab.view.activate`
- `tab.view.close`
- `tab.view.duplicate`
- `tab.view.list`
- `tab.view.move`
- `tab.view.open`
- `tab.view.rename`
- `tab.view.reopen`

## Removed (0)

None.

## Changed (26)

- `component.insert_design`: params
- `component.links`: params
- `component.relink`: params
- `file.insert_step`: params
- `occurrence.move`: params
- `parts.insert`: params
- `plugin.install`: params
- `sketch.create`: params
- `sketch.move3d`: params
- `sketch.slot.arc_center`: params
- `sketch.slot.arc_three_point`: params
- `sketch.slot.center_point`: params
- `sketch.slot.center_to_center`: params
- `sketch.slot.overall`: params
- `solid.cell_grid`: params
- `solid.hole`: params
- `solid.thread`: params
- `surface.loft`: params
- `view.back`: params
- `view.bottom`: params
- `view.front`: params
- `view.isometric`: params
- `view.left`: params
- `view.navigator`: params
- `view.right`: params
- `view.top`: params

Unchanged: 621. See JSON for exact before/after values.

## Typed schema changes from 0.42.0

[Exact JSON diff](../../../solidcraft/0.43.0/schema-changes-from-0.42.0.json)

# Typed schema changes: 0.42.0 → 0.43.0

Exact input/output schema metadata; not a compatibility classification.

## Added (11)

- `diagnostics.report_issue`
- `diagnostics.report_issue_status`
- `plugin.remove`
- `tab.view.activate`
- `tab.view.close`
- `tab.view.duplicate`
- `tab.view.list`
- `tab.view.move`
- `tab.view.open`
- `tab.view.rename`
- `tab.view.reopen`

## Removed (0)


## Changed (29)

- `appearance.copy`
  - input: introduced (1 changed paths)
  - output: introduced (1 changed paths)
- `component.cycle_color`
  - input: introduced (1 changed paths)
  - output: introduced (1 changed paths)
- `component.insert_design`
  - input: modified (3 changed paths)
- `component.links`
  - output: modified (1 changed paths)
- `component.relink`
  - input: modified (2 changed paths)
- `file.insert_step`
  - input: modified (5 changed paths)
- `occurrence.move`
  - input: modified (6 changed paths)
- `parts.fastener`
  - input: modified (1 changed paths)
- `parts.insert`
  - input: modified (1 changed paths)
- `plugin.install`
  - input: modified (4 changed paths)
  - output: modified (11 changed paths)
- `select.same_look`
  - input: introduced (1 changed paths)
  - output: introduced (1 changed paths)
- `sketch.create`
  - input: modified (3 changed paths)
- `sketch.move3d`
  - input: modified (5 changed paths)
  - output: modified (3 changed paths)
- `sketch.move_points`
  - input: introduced (1 changed paths)
  - output: introduced (1 changed paths)
- `sketch.slot.arc_center`
  - input: modified (4 changed paths)
- `sketch.slot.arc_three_point`
  - input: modified (4 changed paths)
- `sketch.slot.center_point`
  - input: modified (4 changed paths)
- `sketch.slot.center_to_center`
  - input: modified (4 changed paths)
- `sketch.slot.overall`
  - input: modified (4 changed paths)
- `solid.cell_grid`
  - input: modified (3 changed paths)
- `view.back`
  - input: modified (1 changed paths)
- `view.bottom`
  - input: modified (1 changed paths)
- `view.front`
  - input: modified (1 changed paths)
- `view.isometric`
  - input: modified (1 changed paths)
- `view.left`
  - input: modified (1 changed paths)
- `view.navigator`
  - input: modified (6 changed paths)
  - output: modified (6 changed paths)
- `view.perspective`
  - input: introduced (1 changed paths)
  - output: introduced (1 changed paths)
- `view.right`
  - input: modified (1 changed paths)
- `view.top`
  - input: modified (1 changed paths)

Unchanged: 618. See JSON for exact before/after values and JSON Pointer paths.
