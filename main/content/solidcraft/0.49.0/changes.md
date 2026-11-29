{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.49.0",
  "title": "SolidCraft 0.49.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

## Registry changes from 0.48.1

[Exact JSON diff](../../../solidcraft/0.49.0/changes-from-0.48.1.json)

# 0.48.1 → 0.49.0

Registry comparison; not a runtime compatibility guarantee.

## Added (20)

- `body.collision`
- `body.remove_history`
- `component.physical_override`
- `construct.point.average`
- `doc.info`
- `file.export_urdf_options`
- `file.revert_saved`
- `frame.gusset`
- `frame.trim`
- `inspect.hole_stacks`
- `joint.dynamics`
- `joint.origin_frame`
- `layout.delete`
- `sheet.bead`
- `sketch.export_svg`
- `sketch.spline3d.control_point`
- `timeline.roll_to_end`
- `timeline.roll_to_start`
- `timeline.step_back`
- `timeline.step_forward`

## Removed (0)

None.

## Changed (35)

- `assembly.constraint.create`: params
- `component.break_link`: params
- `component.insert_design`: params
- `component.paste_from_design`: params
- `component.update_links`: params
- `doc.open`: params
- `doc.recover`: params
- `drawing.dimension.add`: params
- `drawing.dimension.edit`: params
- `drawing.dimension.inspect`: params
- `drawing.dimension.repair`: params
- `drawing.sheet.set`: params
- `file.export`: params
- `file.export_3mf`: params
- `file.export_obj`: params
- `file.export_stl`: params
- `file.export_urdf`: params
- `file.insert_step`: params
- `file.save`: params
- `file.save_as`: params
- `frame.member`: params
- `inspect.clearance`: params
- `joint.origin`: params
- `parts.fastener`: params
- `parts.insert`: params
- `sheet.export_dxf`: params
- `sketch.move`: shortcut
- `sketch.move3d`: params
- `sketch.replace`: params
- `solid.extrude`: params
- `solid.move`: params
- `surface.loft`: params
- `surface.revolve`: params
- `view.fit`: shortcut
- `view.home`: shortcut

Unchanged: 831. See JSON for exact before/after values.

## Typed schema changes from 0.48.1

[Exact JSON diff](../../../solidcraft/0.49.0/schema-changes-from-0.48.1.json)

# Typed schema changes: 0.48.1 → 0.49.0

Exact input/output schema metadata; not a compatibility classification.

## Added (20)

- `body.collision`
- `body.remove_history`
- `component.physical_override`
- `construct.point.average`
- `doc.info`
- `file.export_urdf_options`
- `file.revert_saved`
- `frame.gusset`
- `frame.trim`
- `inspect.hole_stacks`
- `joint.dynamics`
- `joint.origin_frame`
- `layout.delete`
- `sheet.bead`
- `sketch.export_svg`
- `sketch.spline3d.control_point`
- `timeline.roll_to_end`
- `timeline.roll_to_start`
- `timeline.step_back`
- `timeline.step_forward`

## Removed (0)


## Changed (46)

- `assembly.constraint.create`
  - input: modified (1 changed paths)
- `component.insert_design`
  - input: modified (3 changed paths)
  - output: modified (1 changed paths)
- `component.links`
  - output: modified (1 changed paths)
- `component.properties`
  - output: modified (2 changed paths)
- `component.update_links`
  - input: modified (3 changed paths)
- `doc.open`
  - input: modified (1 changed paths)
- `doc.recover`
  - input: modified (1 changed paths)
  - output: modified (1 changed paths)
- `drawing.dimension.add`
  - input: modified (1 changed paths)
  - output: modified (4 changed paths)
- `drawing.dimension.edit`
  - input: modified (5 changed paths)
- `drawing.dimension.inspect`
  - output: modified (4 changed paths)
- `drawing.dimension.repair`
  - input: modified (2 changed paths)
  - output: modified (4 changed paths)
- `drawing.sheet.add`
  - input: modified (2 changed paths)
- `drawing.sheet.set`
  - input: modified (2 changed paths)
- `file.export`
  - input: modified (3 changed paths)
- `file.export_urdf`
  - input: modified (6 changed paths)
- `file.insert_step`
  - input: modified (1 changed paths)
- `file.save`
  - input: modified (1 changed paths)
- `file.save_as`
  - input: modified (1 changed paths)
- `file.save_mesh`
  - output: modified (1 changed paths)
- `frame.member`
  - input: modified (3 changed paths)
- `inspect.clearance`
  - output: modified (1 changed paths)
- `joint.drive`
  - output: modified (3 changed paths)
- `joint.inspect`
  - output: modified (3 changed paths)
- `joint.list`
  - output: modified (3 changed paths)
- `joint.origin`
  - input: modified (1 changed paths)
- `joint.reach`
  - output: modified (3 changed paths)
- `panel.list`
  - output: modified (3 changed paths)
- `parts.fastener`
  - input: modified (1 changed paths)
- `parts.insert`
  - input: modified (1 changed paths)
- `plugin.inspect`
  - output: modified (4 changed paths)
- `plugin.install`
  - output: modified (1 changed paths)
- `plugin.list`
  - output: modified (4 changed paths)
- `selection.delete`
  - input: modified (1 changed paths)
- `selection.get`
  - output: modified (2 changed paths)
- `sheet.flat_pattern`
  - output: modified (3 changed paths)
- `sketch.arc3d`
  - output: modified (1 changed paths)
- `sketch.construction`
  - input: modified (6 changed paths)
- `sketch.inspect`
  - output: modified (2 changed paths)
- `sketch.line3d`
  - output: modified (1 changed paths)
- `sketch.move3d`
  - input: modified (1 changed paths)
- `sketch.replace`
  - input: modified (2 changed paths)
  - output: modified (2 changed paths)
- `sketch.spline3d`
  - output: modified (1 changed paths)
- `solid.extrude`
  - input: modified (3 changed paths)
- `solid.move`
  - input: modified (1 changed paths)
- `surface.loft`
  - input: modified (1 changed paths)
- `surface.revolve`
  - input: modified (1 changed paths)

Unchanged: 820. See JSON for exact before/after values and JSON Pointer paths.
