{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.54.1",
  "title": "SolidCraft 0.54.1 changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.54.1/changes-from-0.53.0.json)

## Registry changes from 0.53.0

16 added · 0 removed · 63 changed · 949 unchanged.

### Registry: added (16)

| Command | Change summary |
| --- | --- |
| [assembly.stability](changes/registry-assembly.stability.md) | New native record |
| [document.certify\_geometry](changes/registry-document.certify_geometry.md) | New native record |
| [file.package](changes/registry-file.package.md) | New native record |
| [inspect.free\_occurrences](changes/registry-inspect.free_occurrences.md) | New native record |
| [inspect.holes](changes/registry-inspect.holes.md) | New native record |
| [inspect.machinability](changes/registry-inspect.machinability.md) | New native record |
| [inspect.sweep\_clearance](changes/registry-inspect.sweep_clearance.md) | New native record |
| [inspect.tolerance\_stack](changes/registry-inspect.tolerance_stack.md) | New native record |
| [motion.load\_case](changes/registry-motion.load_case.md) | New native record |
| [plugin.screen](changes/registry-plugin.screen.md) | New native record |
| [plugin.screen\_run](changes/registry-plugin.screen_run.md) | New native record |
| [plugin.screens](changes/registry-plugin.screens.md) | New native record |
| [sketch.blend\_curve3d](changes/registry-sketch.blend_curve3d.md) | New native record |
| [solid.cam](changes/registry-solid.cam.md) | New native record |
| [solid.vertex\_chamfer](changes/registry-solid.vertex_chamfer.md) | New native record |
| [view.timeline](changes/registry-view.timeline.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (63)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/registry-appearance.assign.md) | params |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | params |
| [browser.find](changes/registry-browser.find.md) | params |
| [component.properties](changes/registry-component.properties.md) | params |
| [diagnostics.validation](changes/registry-diagnostics.validation.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | params |
| [file.copy](changes/registry-file.copy.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_3mf](changes/registry-file.export_3mf.md) | params |
| [file.export\_mjcf](changes/registry-file.export_mjcf.md) | params |
| [file.export\_obj](changes/registry-file.export_obj.md) | params |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.export\_stl](changes/registry-file.export_stl.md) | params |
| [file.export\_urdf](changes/registry-file.export_urdf.md) | params |
| [file.export\_urdf\_options](changes/registry-file.export_urdf_options.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.move](changes/registry-file.move.md) | params |
| [frame.trim](changes/registry-frame.trim.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.compare](changes/registry-inspect.compare.md) | params |
| [inspect.interference](changes/registry-inspect.interference.md) | params |
| [inspect.measure](changes/registry-inspect.measure.md) | params |
| [joint.drive](changes/registry-joint.drive.md) | params |
| [motion.simulate](changes/registry-motion.simulate.md) | params |
| [motion.study](changes/registry-motion.study.md) | params |
| [occurrence.properties](changes/registry-occurrence.properties.md) | params |
| [select.set](changes/registry-select.set.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.flat\_pattern](changes/registry-sheet.flat_pattern.md) | params |
| [sheet.perforate](changes/registry-sheet.perforate.md) | params |
| [sketch.arc.center\_point](changes/registry-sketch.arc.center_point.md) | params |
| [sketch.arc.three\_point](changes/registry-sketch.arc.three_point.md) | params |
| [sketch.circle.center](changes/registry-sketch.circle.center.md) | params |
| [sketch.circle.three\_point](changes/registry-sketch.circle.three_point.md) | params |
| [sketch.circle.two\_point](changes/registry-sketch.circle.two_point.md) | params |
| [sketch.line](changes/registry-sketch.line.md) | params |
| [sketch.pattern.rectangular](changes/registry-sketch.pattern.rectangular.md) | params |
| [sketch.point](changes/registry-sketch.point.md) | params |
| [sketch.polygon.circumscribed](changes/registry-sketch.polygon.circumscribed.md) | params |
| [sketch.polygon.edge](changes/registry-sketch.polygon.edge.md) | params |
| [sketch.polygon.inscribed](changes/registry-sketch.polygon.inscribed.md) | params |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | params |
| [sketch.rectangle.edge\_center](changes/registry-sketch.rectangle.edge_center.md) | params |
| [sketch.rectangle.rounded](changes/registry-sketch.rectangle.rounded.md) | params |
| [sketch.rectangle.three\_point](changes/registry-sketch.rectangle.three_point.md) | params |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | params |
| [sketch.slot.center\_to\_center](changes/registry-sketch.slot.center_to_center.md) | params |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | params |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | params |
| [solid.cylinder](changes/registry-solid.cylinder.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.mirror](changes/registry-solid.mirror.md) | params |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | params |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [surface.stitch](changes/registry-surface.stitch.md) | params |
| [timeline.edit](changes/registry-timeline.edit.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.54.1/schema-changes-from-0.53.0.json)

## Typed schema changes from 0.53.0

16 added · 0 removed · 109 changed · 903 unchanged.

### Typed schema: added (16)

| Command | Change summary |
| --- | --- |
| [assembly.stability](changes/schema-assembly.stability.md) | New native record |
| [document.certify\_geometry](changes/schema-document.certify_geometry.md) | New native record |
| [file.package](changes/schema-file.package.md) | New native record |
| [inspect.free\_occurrences](changes/schema-inspect.free_occurrences.md) | New native record |
| [inspect.holes](changes/schema-inspect.holes.md) | New native record |
| [inspect.machinability](changes/schema-inspect.machinability.md) | New native record |
| [inspect.sweep\_clearance](changes/schema-inspect.sweep_clearance.md) | New native record |
| [inspect.tolerance\_stack](changes/schema-inspect.tolerance_stack.md) | New native record |
| [motion.load\_case](changes/schema-motion.load_case.md) | New native record |
| [plugin.screen](changes/schema-plugin.screen.md) | New native record |
| [plugin.screen\_run](changes/schema-plugin.screen_run.md) | New native record |
| [plugin.screens](changes/schema-plugin.screens.md) | New native record |
| [sketch.blend\_curve3d](changes/schema-sketch.blend_curve3d.md) | New native record |
| [solid.cam](changes/schema-solid.cam.md) | New native record |
| [solid.vertex\_chamfer](changes/schema-solid.vertex_chamfer.md) | New native record |
| [view.timeline](changes/schema-view.timeline.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (109)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/schema-appearance.assign.md) | input: modified (1 paths) |
| [assembly.mass\_properties](changes/schema-assembly.mass_properties.md) | output: modified (4 paths) |
| [browser.find](changes/schema-browser.find.md) | input: modified (3 paths), output: modified (4 paths) |
| [component.properties](changes/schema-component.properties.md) | output: modified (5 paths) |
| [component.update\_links](changes/schema-component.update_links.md) | output: modified (1 paths) |
| [construct.axis](changes/schema-construct.axis.md) | input: modified (2 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | input: modified (2 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | input: modified (2 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | input: modified (2 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | input: modified (2 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | input: modified (2 paths) |
| [construct.plane](changes/schema-construct.plane.md) | input: modified (2 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (2 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (1 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | input: modified (2 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | input: modified (2 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | input: modified (2 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | input: modified (2 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | input: modified (2 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | input: modified (2 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | input: modified (2 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | input: modified (2 paths) |
| [construct.point](changes/schema-construct.point.md) | input: modified (2 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | input: modified (2 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | input: modified (2 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | input: modified (2 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | input: modified (2 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | input: modified (2 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | input: modified (2 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | input: modified (2 paths) |
| [diagnostics.validation](changes/schema-diagnostics.validation.md) | input: modified (1 paths), output: modified (2 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (1 paths), output: modified (2 paths) |
| [document.inspect](changes/schema-document.inspect.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (1 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (1 paths) |
| [drawing.hole\_callout](changes/schema-drawing.hole_callout.md) | output: modified (2 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [file.copy](changes/schema-file.copy.md) | output: modified (1 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (5 paths), output: modified (9 paths) |
| [file.export\_mjcf](changes/schema-file.export_mjcf.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | input: modified (4 paths), output: modified (4 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (1 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.export\_urdf\_options](changes/schema-file.export_urdf_options.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths), output: modified (2 paths) |
| [file.move](changes/schema-file.move.md) | output: modified (1 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (2 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (3 paths) |
| [frame.trim](changes/schema-frame.trim.md) | input: modified (1 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | input: modified (3 paths), output: modified (5 paths) |
| [inspect.compare](changes/schema-inspect.compare.md) | input: modified (1 paths), output: modified (2 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | input: modified (1 paths), output: modified (2 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | output: modified (3 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (1 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (6 paths) |
| [motion.export\_animation](changes/schema-motion.export_animation.md) | input: modified (8 paths), output: modified (3 paths) |
| [motion.list](changes/schema-motion.list.md) | output: modified (6 paths) |
| [motion.simulate](changes/schema-motion.simulate.md) | input: modified (8 paths), output: modified (4 paths) |
| [motion.study](changes/schema-motion.study.md) | input: modified (5 paths), output: modified (1 paths) |
| [occurrence.align](changes/schema-occurrence.align.md) | input: modified (2 paths) |
| [occurrence.properties](changes/schema-occurrence.properties.md) | output: modified (5 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (5 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (5 paths) |
| [render.start](changes/schema-render.start.md) | output: modified (1 paths) |
| [selection.delete](changes/schema-selection.delete.md) | output: modified (1 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (1 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | input: modified (1 paths), output: modified (12 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (4 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | input: modified (1 paths) |
| [sketch.arc3d](changes/schema-sketch.arc3d.md) | output: modified (1 paths) |
| [sketch.brush\_3d](changes/schema-sketch.brush_3d.md) | output: modified (1 paths) |
| [sketch.line3d](changes/schema-sketch.line3d.md) | output: modified (1 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | input: modified (11 paths) |
| [sketch.point](changes/schema-sketch.point.md) | input: modified (2 paths) |
| [sketch.rectangle.center](changes/schema-sketch.rectangle.center.md) | input: modified (2 paths) |
| [sketch.rectangle.rounded](changes/schema-sketch.rectangle.rounded.md) | input: modified (2 paths) |
| [sketch.rectangle.three\_point](changes/schema-sketch.rectangle.three_point.md) | input: modified (2 paths) |
| [sketch.rectangle.two\_point](changes/schema-sketch.rectangle.two_point.md) | input: modified (2 paths) |
| [sketch.spline3d](changes/schema-sketch.spline3d.md) | output: modified (1 paths) |
| [sketch.spline3d.control\_point](changes/schema-sketch.spline3d.control_point.md) | output: modified (1 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (2 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (5 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (1 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (1 paths) |
| [solid.draft](changes/schema-solid.draft.md) | input: modified (1 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (1 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (4 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | input: modified (5 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (1 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | input: modified (2 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (1 paths) |
| [solid.scale](changes/schema-solid.scale.md) | input: modified (2 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (2 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | input: modified (1 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (3 paths) |
| [solid.thread](changes/schema-solid.thread.md) | input: modified (13 paths), output: modified (7 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (2 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (1 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (3 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (1 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | input: modified (1 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (3 paths) |
| [surface.trim](changes/schema-surface.trim.md) | input: modified (2 paths) |
| [timeline.edit](changes/schema-timeline.edit.md) | input: modified (1 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | input: modified (2 paths) |
