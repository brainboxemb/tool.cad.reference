{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.50.0",
  "title": "SolidCraft 0.50.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

## Registry changes from 0.49.0

[Exact JSON diff](../../../solidcraft/0.50.0/changes-from-0.49.0.json)

# 0.49.0 → 0.50.0

Registry comparison; not a runtime compatibility guarantee.

## Added (44)

- `browser.isolate`
- `browser.unisolate`
- `drawing.auto_center_mark.exclude`
- `drawing.auto_center_mark.include`
- `drawing.auto_center_mark.inspect`
- `drawing.auto_center_mark.set`
- `drawing.balloon.delete`
- `drawing.center_line.add`
- `drawing.center_line.edit`
- `drawing.center_line.inspect`
- `drawing.center_line.remove`
- `drawing.center_mark.add`
- `drawing.center_mark.edit`
- `drawing.center_mark.inspect`
- `drawing.center_mark.remove`
- `drawing.note.delete`
- `file.export_mjcf`
- `inspect.section.delete`
- `inspect.section.list`
- `inspect.section.rename`
- `inspect.section.save`
- `inspect.section.show`
- `pulley.insert`
- `select.boundary`
- `select.edge_loop`
- `sketch.create3d`
- `sketch.freeze_link`
- `sketch.link_visibility`
- `sketch.merge_lines`
- `sketch.references`
- `sketch.remove_link`
- `sketch.repair_link`
- `sketch.resume_link`
- `sketch.spline.control_polygon`
- `sketch.update_references`
- `solid.dome`
- `surface.midsurface`
- `surface.midsurface_analyze`
- `view.isolate_others`
- `view.parts_library`
- `view.plane_size`
- `view.reset_home`
- `view.scale_bar`
- `view.set_home`

## Removed (0)

None.

## Changed (72)

- `assembly.bom`: params
- `browser.visibility`: params
- `canvas.to_sketch`: params
- `component.break_link`: params
- `component.insert_design`: params
- `component.links`: params
- `component.metadata`: params
- `component.metadata.set`: params
- `component.relink`: params
- `component.update_links`: params
- `construct.plane.tangent`: params
- `doc.open`: params
- `drawing.check`: params
- `drawing.dimension.add`: params
- `drawing.export`: params
- `drawing.properties`: params
- `drawing.scene`: params
- `drawing.sheet.delete`: params
- `drawing.status`: params
- `drawing.view.copy_to_sheet`: params
- `drawing.view.inspect`: params
- `file.export`: params
- `file.export_3mf`: params
- `file.export_obj`: params
- `file.export_sdf`: params
- `file.export_stl`: params
- `file.export_urdf`: params
- `file.export_urdf_options`: params
- `file.insert_step`: params
- `file.send_to_slicer`: params
- `frame.member`: params
- `inspect.clearance`: params
- `inspect.measure`: params
- `parts.insert`: params
- `parts.resize`: params
- `plugin.remove`: params
- `selection.delete`: params
- `sheet.flange`: params
- `sheet.manage_rules`: params
- `sketch.constraint.coincident`: params
- `sketch.constraint.collinear`: params
- `sketch.constraint.on_plane`: params
- `sketch.constraint.parallel`: params
- `sketch.constraint.perpendicular`: params
- `sketch.delete`: params
- `sketch.dimension`: params
- `sketch.equation_curve`: params
- `sketch.equation_curve.edit`: params
- `sketch.fillet`: params
- `sketch.include_3d`: params
- `sketch.intersect`: params
- `sketch.options`: params
- `sketch.project`: params
- `sketch.redefine`: params
- `sketch.spline.control_point`: params
- `sketch.spline.control_point_5`: params
- `solid.coil`: params
- `solid.combine`: params
- `solid.emboss`: params
- `solid.hole`: params
- `solid.loft`: params
- `solid.thread`: params
- `surface.extend`: params
- `surface.extrude`: params
- `surface.loft`: params
- `surface.offset`: params
- `surface.revolve`: params
- `surface.ruled`: params
- `surface.sweep`: params
- `surface.trim`: params
- `view.navigate`: params
- `view.pick`: params

Unchanged: 814. See JSON for exact before/after values.

## Typed schema changes from 0.49.0

[Exact JSON diff](../../../solidcraft/0.50.0/schema-changes-from-0.49.0.json)

# Typed schema changes: 0.49.0 → 0.50.0

Exact input/output schema metadata; not a compatibility classification.

## Added (44)

- `browser.isolate`
- `browser.unisolate`
- `drawing.auto_center_mark.exclude`
- `drawing.auto_center_mark.include`
- `drawing.auto_center_mark.inspect`
- `drawing.auto_center_mark.set`
- `drawing.balloon.delete`
- `drawing.center_line.add`
- `drawing.center_line.edit`
- `drawing.center_line.inspect`
- `drawing.center_line.remove`
- `drawing.center_mark.add`
- `drawing.center_mark.edit`
- `drawing.center_mark.inspect`
- `drawing.center_mark.remove`
- `drawing.note.delete`
- `file.export_mjcf`
- `inspect.section.delete`
- `inspect.section.list`
- `inspect.section.rename`
- `inspect.section.save`
- `inspect.section.show`
- `pulley.insert`
- `select.boundary`
- `select.edge_loop`
- `sketch.create3d`
- `sketch.freeze_link`
- `sketch.link_visibility`
- `sketch.merge_lines`
- `sketch.references`
- `sketch.remove_link`
- `sketch.repair_link`
- `sketch.resume_link`
- `sketch.spline.control_polygon`
- `sketch.update_references`
- `solid.dome`
- `surface.midsurface`
- `surface.midsurface_analyze`
- `view.isolate_others`
- `view.parts_library`
- `view.plane_size`
- `view.reset_home`
- `view.scale_bar`
- `view.set_home`

## Removed (0)


## Changed (81)

- `assembly.bom`
  - output: modified (2 changed paths)
- `browser.toggle_planes`
  - input: modified (1 changed paths)
- `browser.toggle_reference`
  - input: modified (1 changed paths)
- `browser.visibility`
  - input: modified (2 changed paths)
- `canvas.to_sketch`
  - input: modified (4 changed paths)
- `component.capture_position`
  - input: modified (3 changed paths)
  - output: modified (1 changed paths)
- `component.insert_design`
  - input: modified (2 changed paths)
- `component.links`
  - output: modified (2 changed paths)
- `component.metadata`
  - output: modified (2 changed paths)
- `component.metadata.set`
  - input: modified (1 changed paths)
- `component.relink`
  - input: modified (2 changed paths)
- `construct.plane.tangent`
  - input: modified (2 changed paths)
- `doc.open`
  - input: modified (7 changed paths)
- `drawing.check`
  - output: modified (2 changed paths)
- `drawing.dimension.add`
  - input: modified (2 changed paths)
- `drawing.export`
  - input: modified (2 changed paths)
  - output: modified (2 changed paths)
- `drawing.print`
  - output: modified (2 changed paths)
- `drawing.scene`
  - output: modified (3 changed paths)
- `drawing.view.inspect`
  - output: modified (2 changed paths)
- `file.export`
  - input: modified (5 changed paths)
  - output: modified (2 changed paths)
- `file.export_3mf`
  - input: modified (1 changed paths)
- `file.export_obj`
  - input: modified (1 changed paths)
- `file.export_sdf`
  - input: modified (1 changed paths)
- `file.export_stl`
  - input: modified (1 changed paths)
- `file.export_urdf`
  - input: modified (3 changed paths)
- `file.export_urdf_options`
  - input: modified (3 changed paths)
- `file.insert_step`
  - output: modified (2 changed paths)
- `frame.member`
  - input: modified (2 changed paths)
- `inspect.clearance`
  - output: modified (2 changed paths)
- `inspect.interference`
  - output: modified (2 changed paths)
- `inspect.measure`
  - input: modified (3 changed paths)
- `model.threads`
  - output: modified (2 changed paths)
- `parts.fastener`
  - input: modified (1 changed paths)
  - output: modified (1 changed paths)
- `parts.insert`
  - input: modified (1 changed paths)
  - output: modified (1 changed paths)
- `parts.library`
  - output: modified (2 changed paths)
- `parts.resize`
  - input: modified (1 changed paths)
  - output: modified (1 changed paths)
- `plugin.check`
  - output: modified (6 changed paths)
- `plugin.edit`
  - output: modified (3 changed paths)
- `plugin.inspect`
  - output: modified (32 changed paths)
- `plugin.install`
  - output: modified (11 changed paths)
- `plugin.list`
  - output: modified (30 changed paths)
- `plugin.remove`
  - input: modified (1 changed paths)
- `plugin.run`
  - output: modified (3 changed paths)
- `selection.delete`
  - input: modified (1 changed paths)
  - output: modified (2 changed paths)
- `sheet.flange`
  - input: modified (5 changed paths)
- `sheet.manage_rules`
  - input: modified (2 changed paths)
  - output: modified (4 changed paths)
- `sheet.rules`
  - output: modified (4 changed paths)
- `sketch.constraint.fix`
  - output: modified (1 changed paths)
- `sketch.constraint.on_plane`
  - input: modified (5 changed paths)
- `sketch.constraint.parallel`
  - input: modified (7 changed paths)
- `sketch.delete`
  - input: modified (1 changed paths)
  - output: modified (2 changed paths)
- `sketch.dimension`
  - input: modified (2 changed paths)
- `sketch.equation_curve`
  - input: modified (1 changed paths)
- `sketch.fillet`
  - input: modified (1 changed paths)
- `sketch.include_3d`
  - input: modified (1 changed paths)
- `sketch.intersect`
  - input: modified (1 changed paths)
- `sketch.options`
  - input: modified (1 changed paths)
  - output: modified (2 changed paths)
- `sketch.project`
  - input: modified (1 changed paths)
- `sketch.spline.control_point`
  - input: modified (1 changed paths)
- `sketch.spline.control_point_5`
  - input: modified (1 changed paths)
- `solid.boundary_fill`
  - input: modified (1 changed paths)
- `solid.coil`
  - input: modified (9 changed paths)
- `solid.combine`
  - input: modified (9 changed paths)
- `solid.cone`
  - input: modified (6 changed paths)
- `solid.emboss`
  - input: modified (4 changed paths)
- `solid.fillet`
  - input: modified (2 changed paths)
- `solid.revolve`
  - input: modified (1 changed paths)
- `solid.scale`
  - input: modified (9 changed paths)
- `solid.split_body`
  - input: modified (1 changed paths)
- `surface.extend`
  - input: modified (3 changed paths)
- `surface.extrude`
  - input: modified (9 changed paths)
- `surface.loft`
  - input: modified (1 changed paths)
- `surface.offset`
  - input: modified (1 changed paths)
- `surface.revolve`
  - input: modified (2 changed paths)
- `surface.ruled`
  - input: modified (1 changed paths)
- `surface.sweep`
  - input: modified (1 changed paths)
- `surface.trim`
  - input: modified (2 changed paths)
- `view.navigate`
  - input: modified (2 changed paths)
- `view.pick`
  - output: modified (1 changed paths)
- `view.status_details`
  - output: modified (2 changed paths)
- `view.status_items`
  - output: modified (2 changed paths)

Unchanged: 805. See JSON for exact before/after values and JSON Pointer paths.
