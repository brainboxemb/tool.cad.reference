{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.49.0",
  "title": "SolidCraft 0.49.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.49.0/changes-from-0.48.1.json)

## Registry changes from 0.48.1

20 added · 0 removed · 35 changed · 831 unchanged.

### Registry: added (20)

| Command | Change summary |
| --- | --- |
| [body.collision](changes/registry-body.collision.md) | New native record |
| [body.remove\_history](changes/registry-body.remove_history.md) | New native record |
| [component.physical\_override](changes/registry-component.physical_override.md) | New native record |
| [construct.point.average](changes/registry-construct.point.average.md) | New native record |
| [doc.info](changes/registry-doc.info.md) | New native record |
| [file.export\_urdf\_options](changes/registry-file.export_urdf_options.md) | New native record |
| [file.revert\_saved](changes/registry-file.revert_saved.md) | New native record |
| [frame.gusset](changes/registry-frame.gusset.md) | New native record |
| [frame.trim](changes/registry-frame.trim.md) | New native record |
| [inspect.hole\_stacks](changes/registry-inspect.hole_stacks.md) | New native record |
| [joint.dynamics](changes/registry-joint.dynamics.md) | New native record |
| [joint.origin\_frame](changes/registry-joint.origin_frame.md) | New native record |
| [layout.delete](changes/registry-layout.delete.md) | New native record |
| [sheet.bead](changes/registry-sheet.bead.md) | New native record |
| [sketch.export\_svg](changes/registry-sketch.export_svg.md) | New native record |
| [sketch.spline3d.control\_point](changes/registry-sketch.spline3d.control_point.md) | New native record |
| [timeline.roll\_to\_end](changes/registry-timeline.roll_to_end.md) | New native record |
| [timeline.roll\_to\_start](changes/registry-timeline.roll_to_start.md) | New native record |
| [timeline.step\_back](changes/registry-timeline.step_back.md) | New native record |
| [timeline.step\_forward](changes/registry-timeline.step_forward.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (35)

| Command | Change summary |
| --- | --- |
| [assembly.constraint.create](changes/registry-assembly.constraint.create.md) | params |
| [component.break\_link](changes/registry-component.break_link.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.paste\_from\_design](changes/registry-component.paste_from_design.md) | params |
| [component.update\_links](changes/registry-component.update_links.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [doc.recover](changes/registry-doc.recover.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | params |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | params |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_3mf](changes/registry-file.export_3mf.md) | params |
| [file.export\_obj](changes/registry-file.export_obj.md) | params |
| [file.export\_stl](changes/registry-file.export_stl.md) | params |
| [file.export\_urdf](changes/registry-file.export_urdf.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.save](changes/registry-file.save.md) | params |
| [file.save\_as](changes/registry-file.save_as.md) | params |
| [frame.member](changes/registry-frame.member.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [joint.origin](changes/registry-joint.origin.md) | params |
| [parts.fastener](changes/registry-parts.fastener.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | params |
| [sketch.move](changes/registry-sketch.move.md) | shortcut |
| [sketch.move3d](changes/registry-sketch.move3d.md) | params |
| [sketch.replace](changes/registry-sketch.replace.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.move](changes/registry-solid.move.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.revolve](changes/registry-surface.revolve.md) | params |
| [view.fit](changes/registry-view.fit.md) | shortcut |
| [view.home](changes/registry-view.home.md) | shortcut |

[Exact typed schema JSON diff](../../../solidcraft/0.49.0/schema-changes-from-0.48.1.json)

## Typed schema changes from 0.48.1

20 added · 0 removed · 46 changed · 820 unchanged.

### Typed schema: added (20)

| Command | Change summary |
| --- | --- |
| [body.collision](changes/schema-body.collision.md) | New native record |
| [body.remove\_history](changes/schema-body.remove_history.md) | New native record |
| [component.physical\_override](changes/schema-component.physical_override.md) | New native record |
| [construct.point.average](changes/schema-construct.point.average.md) | New native record |
| [doc.info](changes/schema-doc.info.md) | New native record |
| [file.export\_urdf\_options](changes/schema-file.export_urdf_options.md) | New native record |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | New native record |
| [frame.gusset](changes/schema-frame.gusset.md) | New native record |
| [frame.trim](changes/schema-frame.trim.md) | New native record |
| [inspect.hole\_stacks](changes/schema-inspect.hole_stacks.md) | New native record |
| [joint.dynamics](changes/schema-joint.dynamics.md) | New native record |
| [joint.origin\_frame](changes/schema-joint.origin_frame.md) | New native record |
| [layout.delete](changes/schema-layout.delete.md) | New native record |
| [sheet.bead](changes/schema-sheet.bead.md) | New native record |
| [sketch.export\_svg](changes/schema-sketch.export_svg.md) | New native record |
| [sketch.spline3d.control\_point](changes/schema-sketch.spline3d.control_point.md) | New native record |
| [timeline.roll\_to\_end](changes/schema-timeline.roll_to_end.md) | New native record |
| [timeline.roll\_to\_start](changes/schema-timeline.roll_to_start.md) | New native record |
| [timeline.step\_back](changes/schema-timeline.step_back.md) | New native record |
| [timeline.step\_forward](changes/schema-timeline.step_forward.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (46)

| Command | Change summary |
| --- | --- |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (1 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (3 paths), output: modified (1 paths) |
| [component.links](changes/schema-component.links.md) | output: modified (1 paths) |
| [component.properties](changes/schema-component.properties.md) | output: modified (2 paths) |
| [component.update\_links](changes/schema-component.update_links.md) | input: modified (3 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (1 paths) |
| [doc.recover](changes/schema-doc.recover.md) | input: modified (1 paths), output: modified (1 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (1 paths), output: modified (4 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (5 paths) |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | output: modified (4 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | input: modified (2 paths), output: modified (4 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | input: modified (2 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | input: modified (2 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (3 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | input: modified (6 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths) |
| [file.save](changes/schema-file.save.md) | input: modified (1 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | input: modified (1 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | output: modified (1 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (3 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (1 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (3 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (3 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (3 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (1 paths) |
| [joint.reach](changes/schema-joint.reach.md) | output: modified (3 paths) |
| [panel.list](changes/schema-panel.list.md) | output: modified (3 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (1 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (1 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (4 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (1 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (4 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (1 paths) |
| [selection.get](changes/schema-selection.get.md) | output: modified (2 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (3 paths) |
| [sketch.arc3d](changes/schema-sketch.arc3d.md) | output: modified (1 paths) |
| [sketch.construction](changes/schema-sketch.construction.md) | input: modified (6 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (2 paths) |
| [sketch.line3d](changes/schema-sketch.line3d.md) | output: modified (1 paths) |
| [sketch.move3d](changes/schema-sketch.move3d.md) | input: modified (1 paths) |
| [sketch.replace](changes/schema-sketch.replace.md) | input: modified (2 paths), output: modified (2 paths) |
| [sketch.spline3d](changes/schema-sketch.spline3d.md) | output: modified (1 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (3 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (1 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (1 paths) |
