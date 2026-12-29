{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_tool_shape",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_tool_shape.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_tool_shape.json)

CAM: tool shapes, holders, machine tables and fixtures

## Upstream example (not replay-verified)

```json
{
  "query": "cam_tool_shape",
  "tool": {
    "diameter": "6 mm",
    "flutes": 3,
    "name": "6 mm flat end mill",
    "number": 3,
    "shape": {
      "kind": "flat"
    }
  }
}
```

## Native reference text

CAM: tool shapes, holders, machine tables and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules and refused in the same words; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)). For a grooving, parting or threading tool `tool` and `outline`: its insert and holder from the same point (a grooving or parting insert's corner towards the chuck, a threading insert's tip), to size in the insert's width and corners or the thread's angle and tip, the depth of cut and the holder's size, the rest in usual proportions; right hand, or left hand when the part number (without one, the name) starts with a left-hand holder's or insert's code such as MGEHL, SEL or 16EL. For a turning tool or boring bar without an insert only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |

## CAM: a turning tool's insert and holder

Refused, by `cam_tool_put` and `cam_tool_shape` alike: a holder that takes
another insert shape ("The holder PCLNR takes C inserts (rhombic 80), not
D (rhombic 55)."), a hand that is not the holder code's ("The holder PCLNR
2525 M12 is right hand, not left hand."), a boring bar's code on a turning
tool ("S25S-PCLNR 12 is a boring bar's code: a turning tool needs a
holder's code, like PCLNR 2525 M12."), a code that cannot be read (its
part named: "99 is not a corner radius code (00, 02, 04, 08, 12 and so
on)."), angles whose trailing edge turns into the work ("An insert of 80
degrees does not fit a holder of 107.5 degrees: …"), and an insert on
another kind of tool ("Only turning tools and boring bars take an insert
and a holder.").

The back angle (180 − approach − tip, degrees) is the steepest wall
falling towards the chuck the tool can follow down without its trailing
edge cutting the wall behind it ([CAM: turning into
undercuts](#cam-turning-into-undercuts)): CNMG 120408 in a PCLNR 2525 M12
has a back angle of 5° and a nose radius of 0.8 mm; a VBMT 160404 in an
SVJBR 52°. `cam_tool_shape` gives the back angle, the codes as read and
the outline ([CAM: tool shapes, holders, machine tables and
fixtures](#cam-tool-shapes-holders-machine-tables-and-fixtures)). The
Machines and Tools window's Add Tool… and Edit Tool… show the codes, the
typed angles and hand, the back angle and the picture for these two
kinds, asking `cam_tool_shape` as the fields change
(`app/cam/CamMachinesDialog.cpp`, `askTool`).

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take `offset`
  (an integer, 1 to 99) on a lathe tool (`turning`, `boring`, `grooving`,
  `parting`, `threading`); left out, the tool takes its station's number.
  It is kept and saved with the tool (`"offset": 13` in the tool as
  `cam_machines` lists it, none when left out) and shown by
  `cam_tool_shape` as `cam_tool_put` would keep it.
