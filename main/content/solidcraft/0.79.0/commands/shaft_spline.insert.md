{
  "referenceBackend": "solidcraft",
  "referenceCategory": "shaft_spline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "shaft_spline.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/shaft_spline.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/shaft_spline.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/shaft_spline.insert.json)

## Input JSON Schema

Cut a spline into a picked shaft, a picked bore, or both, or make a new splined shaft, its hub, or both: the teeth that let a hub sit on a shaft and turn with it. The spline is one feature in the History, cut again on every rebuild, and its numbers stay parameters. With no face picked the shaft stands on the origin along +Z, from z = 0 to \`length\`, and the hub is the same length around it. Angle 0 (the tooth on +X for a shaft along Z) comes from the world axes. Each number is a number or an expression: lengths in the design's unit, angles in degrees.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | How far the teeth run along the shaft, from 0.001 to 100000 mm. |  |
| ` side_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The play between the flanks. Involute: both sides together, as an arc on the pitch circle. Straight and serration: on each side, square to the flanks. Required. |  |
| ` teeth ` | [` NumberExpr `](#input-json-schema-type-numberexpr) | Yes | How many teeth, a whole number: 3 to 2000 for involute teeth, 2 to 2000 for the others. |  |
| ` type ` | [` SplineKindParam `](#input-json-schema-type-splinekindparam) | Yes | The kind of teeth: involute, straight or serration. |  |
| ` addendum ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Involute: the height of the shaft's teeth above the pitch circle, in modules (default 0.5). |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` bore_face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the bore the hub's tooth spaces are cut into. |  |
| ` bore_start ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the face the hub's teeth start from, as \`shaft\_start\` is for the shaft. Only with \`bore\_face\`. Left out, they start at the end of the bore nearest \`bore\_face\`. |  |
| ` cutter_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The cutter's diameter: each tooth space cut into a picked shaft ends in the curve the cutter leaves. Without it the spaces end square. Only with \`shaft\_face\`, and more than twice the depth of the teeth. |  |
| ` dedendum ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Involute: the depth of the shaft's spaces below the pitch circle, in modules (default 0.85). |  |
| ` end_chamfer ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A chamfer on the ends of the shaft's teeth, running this far along the shaft. Alone it is at 45 degrees and runs as far in from the major diameter; \`end\_chamfer\_distance2\` or \`end\_chamfer\_angle\` sets how far in it runs. On a picked shaft: on the end the teeth start from, and on the far end where the teeth run the whole face. On a new shaft: on both ends. The spline cuts it itself, so it is made again at the shaft's size and tooth count whenever they change. Without it the teeth end square. Only when a shaft is cut or made. |  |
| ` end_chamfer_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The End chamfer as a distance and an angle: its slope to the shaft's surface, above 0 and below 90 degrees, so it runs \`end\_chamfer\` times the angle's tangent in from the major diameter. Only with \`end\_chamfer\`, and not with \`end\_chamfer\_distance2\`. |  |
| ` end_chamfer_distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The End chamfer as two distances: how far in from the major diameter it runs, more than 0 and at most 100000 mm (\`end\_chamfer\` is how far along the shaft). Only with \`end\_chamfer\`, and not with \`end\_chamfer\_angle\`. |  |
| ` entry_chamfer ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A chamfer where the teeth run out of the hub's bore, running this far into the bore. Alone it is at 45 degrees and runs as far out from the tops of the hub's teeth; \`entry\_chamfer\_distance2\` or \`entry\_chamfer\_angle\` sets how far out it runs. In a picked bore: at the entry the teeth start from, and at the far end where the teeth run the whole bore. In a new hub: at both ends. Without it the hub's teeth end square. Only when a hub is cut or made. |  |
| ` entry_chamfer_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The Entry chamfer as a distance and an angle: its slope to the bore's surface, above 0 and below 90 degrees, so it runs \`entry\_chamfer\` times the angle's tangent out from the tops of the hub's teeth. Only with \`entry\_chamfer\`, and not with \`entry\_chamfer\_distance2\`. |  |
| ` entry_chamfer_distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Entry chamfer as two distances: how far out from the tops of the hub's teeth it runs, more than 0 and at most 100000 mm (\`entry\_chamfer\` is how far into the bore). Only with \`entry\_chamfer\`, and not with \`entry\_chamfer\_angle\`. |  |
| ` flank_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Serration: the angle between the two flanks of a tooth, above 0 and at most 170 degrees (default 90). |  |
| ` form_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Involute: the least gap kept between the hub's tips and the start of the shaft's root fillet (default 0). |  |
| ` hub_addendum ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Involute: how far the hub's teeth reach inward from the pitch circle, in modules (default 0.5). |  |
| ` hub_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The outside diameter of a new hub: required when a new hub is made, and refused otherwise (also when a face is picked). It must leave a rim around the hub's spaces at least half as deep as the teeth. |  |
| ` hub_root_round ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The radius of the rounds in the corners of the hub's spaces (default 0). |  |
| ` hub_tip_round ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the radius of the rounds at the corners of the hub's teeth (default 0). |  |
| ` major_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the gap between the shaft's tips and the bottom of the hub's spaces. Required. |  |
| ` major_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the diameter over the shaft's tips. Required, but with \`shaft\_face\` it may be left out: it is then the shaft's own diameter. |  |
| ` make ` | [` SplineMakeParam `](#input-json-schema-type-splinemakeparam) \| ` null ` | No | With no face picked: which part to make (default: shaft). | default: ` null ` |
| ` master_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | With a master spline: where its middle sits, in degrees counter-clockwise from angle 0, from -360 to 360 (default 0). The whole spline, shaft and hub together, is turned by at most half a pitch to put it exactly there. Refused without a master spline. |  |
| ` master_spline ` | [` MasterSplineParam `](#input-json-schema-type-mastersplineparam) \| ` null ` | No | The master spline (default none). | default: ` null ` |
| ` minor_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the gap between the hub's tips and the shaft's minor circle. Required. |  |
| ` minor_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the diameter at the bottom of the shaft's spaces. Required. |  |
| ` module ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Involute: the module, the pitch diameter divided by the count of teeth. Required, but with \`shaft\_face\` it may be left out: the spline then takes the shaft's own diameter. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` pressure_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Involute: the pressure angle, above 1 and at most 50 degrees (default 30). |  |
| ` profile_shift ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Involute: the profile shift in modules; positive moves tips and roots outward (default 0). |  |
| ` root_fillet ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Involute: the radius of the cutter's tip corner, which makes the root fillet, in modules (default 0.4). |  |
| ` root_round ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the radius where the shaft's flanks meet its minor circle (default 0, sharp). |  |
| ` shaft_face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the outside of the shaft the tooth spaces are cut into. With a face picked, \`make\` is not needed: a shaft face cuts the shaft, a bore face cuts the hub, both cut both. |  |
| ` shaft_start ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the face the shaft's teeth start from: the shaft's end, a shoulder, a chamfer or a round. The teeth start at the end of the shaft's round face nearest it and run into the face for \`length\`. Only with \`shaft\_face\`. Left out, they start at the end nearest \`shaft\_face\`, and that end is stored as the start. |  |
| ` thinning ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Involute: the length taken off each tooth's thickness on the pitch circle (default 0). |  |
| ` tip_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Involute: the gap between the shaft's tips and the hub's roots, above 0. Required. |  |
| ` tip_corner ` | [` TipCornerParam `](#input-json-schema-type-tipcornerparam) \| ` null ` | No | Straight and serration: how the corners at the shaft's tips are finished (default plain). | default: ` null ` |
| ` tip_size ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight and serration: the chamfer's length down the flank, or the round's radius. Required for chamfered or rounded corners. |  |
| ` tooth_width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Straight: the width of a tooth between its two parallel flanks. Required. |  |


### Structure: ` addendum `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bore_face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` bore_start `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` cutter_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` dedendum `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_chamfer `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_chamfer_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_chamfer_distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` entry_chamfer `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` entry_chamfer_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` entry_chamfer_distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` flank_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` form_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` hub_addendum `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` hub_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` hub_root_round `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` hub_tip_round `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` major_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` major_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` make `

- ` anyOf 1 ` — [` SplineMakeParam `](#input-json-schema-type-splinemakeparam)
- ` anyOf 2 ` — ` null `

### Structure: ` master_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` master_spline `

- ` anyOf 1 ` — [` MasterSplineParam `](#input-json-schema-type-mastersplineparam)
- ` anyOf 2 ` — ` null `

### Structure: ` minor_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` minor_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` module `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` pressure_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` profile_shift `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` root_fillet `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` root_round `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` shaft_face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` shaft_start `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` thinning `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tip_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tip_corner `

- ` anyOf 1 ` — [` TipCornerParam `](#input-json-schema-type-tipcornerparam)
- ` anyOf 2 ` — ` null `

### Structure: ` tip_size `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tooth_width `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type MasterSplineParam

` "none" ` \| ` "tooth_out" ` \| ` "wide_tooth" `

The master spline, which lets the hub go on one way only.

- ` oneOf 1 ` — ` "none" `: No master spline: the hub goes on in as many positions as there are teeth.
- ` oneOf 2 ` — ` "tooth_out" `: One tooth is left out of the shaft and the hub keeps one wide tooth in its place.
- ` oneOf 3 ` — ` "wide_tooth" `: One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SplineKindParam

` "involute" ` \| ` "straight" ` \| ` "serration" `

The kind of teeth.

- ` oneOf 1 ` — ` "involute" `: Involute teeth, as a rack with a rounded tip cuts them: \`module\`, \`pressure\_angle\`, \`addendum\`, \`dedendum\`, \`root\_fillet\`, \`profile\_shift\`, \`thinning\`; the fit \`side\_clearance\`, \`tip\_clearance\`, \`hub\_addendum\`, \`form\_clearance\`, \`hub\_root\_round\`.
- ` oneOf 2 ` — ` "straight" `: Straight-sided teeth with flanks parallel to the tooth's middle: \`major\_diameter\`, \`minor\_diameter\`, \`tooth\_width\`, \`root\_round\`, \`tip\_corner\`, \`tip\_size\`; the fit \`side\_clearance\`, \`major\_clearance\`, \`minor\_clearance\`, \`hub\_root\_round\`, \`hub\_tip\_round\`.
- ` oneOf 3 ` — ` "serration" `: A serration: many small teeth whose flanks meet at \`flank\_angle\`; otherwise as \`straight\`.

#### Input JSON Schema type SplineMakeParam

` "shaft" ` \| ` "hub" ` \| ` "both" `

Which part the command makes.

- ` oneOf 1 ` — ` "shaft" `: The splined shaft only.
- ` oneOf 2 ` — ` "hub" `: The hub only: a ring of \`hub\_diameter\` with the opening that fits the shaft.
- ` oneOf 3 ` — ` "both" `: The shaft and its hub, as two bodies.

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type TipCornerParam

` "plain" ` \| ` "chamfered" ` \| ` "rounded" `

How the corners at the tips of a straight-sided or serrated shaft are finished.

- ` oneOf 1 ` — ` "plain" `: Left sharp.
- ` oneOf 2 ` — ` "chamfered" `: Cut at 45 degrees to the flank, starting \`tip\_size\` down the flank from the sharp corner.
- ` oneOf 3 ` — ` "rounded" `: Rounded with a round of radius \`tip\_size\` that touches the flank and the major circle.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "MasterSplineParam": {
      "description": "The master spline, which lets the hub go on one way only.",
      "oneOf": [
        {
          "const": "none",
          "description": "No master spline: the hub goes on in as many positions as there are teeth.",
          "type": "string"
        },
        {
          "const": "tooth_out",
          "description": "One tooth is left out of the shaft and the hub keeps one wide tooth in its place.",
          "type": "string"
        },
        {
          "const": "wide_tooth",
          "description": "One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.",
          "type": "string"
        }
      ]
    },
    "NumberExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A number with no unit, or an expression such as \"k / 2\"."
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "SplineKindParam": {
      "description": "The kind of teeth.",
      "oneOf": [
        {
          "const": "involute",
          "description": "Involute teeth, as a rack with a rounded tip cuts them: `module`, `pressure_angle`, `addendum`,\n`dedendum`, `root_fillet`, `profile_shift`, `thinning`; the fit `side_clearance`, `tip_clearance`,\n`hub_addendum`, `form_clearance`, `hub_root_round`.",
          "type": "string"
        },
        {
          "const": "straight",
          "description": "Straight-sided teeth with flanks parallel to the tooth's middle: `major_diameter`, `minor_diameter`,\n`tooth_width`, `root_round`, `tip_corner`, `tip_size`; the fit `side_clearance`, `major_clearance`,\n`minor_clearance`, `hub_root_round`, `hub_tip_round`.",
          "type": "string"
        },
        {
          "const": "serration",
          "description": "A serration: many small teeth whose flanks meet at `flank_angle`; otherwise as `straight`.",
          "type": "string"
        }
      ]
    },
    "SplineMakeParam": {
      "description": "Which part the command makes.",
      "oneOf": [
        {
          "const": "shaft",
          "description": "The splined shaft only.",
          "type": "string"
        },
        {
          "const": "hub",
          "description": "The hub only: a ring of `hub_diameter` with the opening that fits the shaft.",
          "type": "string"
        },
        {
          "const": "both",
          "description": "The shaft and its hub, as two bodies.",
          "type": "string"
        }
      ]
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    },
    "TipCornerParam": {
      "description": "How the corners at the tips of a straight-sided or serrated shaft are finished.",
      "oneOf": [
        {
          "const": "plain",
          "description": "Left sharp.",
          "type": "string"
        },
        {
          "const": "chamfered",
          "description": "Cut at 45 degrees to the flank, starting `tip_size` down the flank from the sharp corner.",
          "type": "string"
        },
        {
          "const": "rounded",
          "description": "Rounded with a round of radius `tip_size` that touches the flank and the major circle.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Cut a spline into a picked shaft, a picked bore, or both, or make a new splined shaft, its hub, or both: the\nteeth that let a hub sit on a shaft and turn with it. The spline is one feature in the History, cut again on\nevery rebuild, and its numbers stay parameters. With no face picked the shaft stands on the origin along +Z,\nfrom z = 0 to `length`, and the hub is the same length around it. Angle 0 (the tooth on +X for a shaft along\nZ) comes from the world axes. Each number is a number or an expression: lengths in the design's unit, angles\nin degrees.",
  "properties": {
    "addendum": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the height of the shaft's teeth above the pitch circle, in modules (default 0.5)."
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "bore_face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the bore the hub's tooth spaces are cut into."
    },
    "bore_start": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the face the hub's teeth start from, as `shaft_start` is for the shaft. Only with `bore_face`.\nLeft out, they start at the end of the bore nearest `bore_face`."
    },
    "cutter_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cutter's diameter: each tooth space cut into a picked shaft ends in the curve the cutter leaves.\nWithout it the spaces end square. Only with `shaft_face`, and more than twice the depth of the teeth."
    },
    "dedendum": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the depth of the shaft's spaces below the pitch circle, in modules (default 0.85)."
    },
    "end_chamfer": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfer on the ends of the shaft's teeth, running this far along the shaft. Alone it is at 45 degrees\nand runs as far in from the major diameter; `end_chamfer_distance2` or `end_chamfer_angle` sets how far\nin it runs. On a picked shaft: on the end the teeth start from, and on the far end where the teeth run\nthe whole face. On a new shaft: on both ends. The spline cuts it itself, so it is made again at the\nshaft's size and tooth count whenever they change. Without it the teeth end square. Only when a shaft\nis cut or made."
    },
    "end_chamfer_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The End chamfer as a distance and an angle: its slope to the shaft's surface, above 0 and below 90\ndegrees, so it runs `end_chamfer` times the angle's tangent in from the major diameter. Only with\n`end_chamfer`, and not with `end_chamfer_distance2`."
    },
    "end_chamfer_distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The End chamfer as two distances: how far in from the major diameter it runs, more than 0 and at most\n100000 mm (`end_chamfer` is how far along the shaft). Only with `end_chamfer`, and not with\n`end_chamfer_angle`."
    },
    "entry_chamfer": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfer where the teeth run out of the hub's bore, running this far into the bore. Alone it is at 45\ndegrees and runs as far out from the tops of the hub's teeth; `entry_chamfer_distance2` or\n`entry_chamfer_angle` sets how far out it runs. In a picked bore: at the entry the teeth start from, and\nat the far end where the teeth run the whole bore. In a new hub: at both ends. Without it the hub's\nteeth end square. Only when a hub is cut or made."
    },
    "entry_chamfer_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The Entry chamfer as a distance and an angle: its slope to the bore's surface, above 0 and below 90\ndegrees, so it runs `entry_chamfer` times the angle's tangent out from the tops of the hub's teeth.\nOnly with `entry_chamfer`, and not with `entry_chamfer_distance2`."
    },
    "entry_chamfer_distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The Entry chamfer as two distances: how far out from the tops of the hub's teeth it runs, more than 0\nand at most 100000 mm (`entry_chamfer` is how far into the bore). Only with `entry_chamfer`, and not\nwith `entry_chamfer_angle`."
    },
    "flank_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Serration: the angle between the two flanks of a tooth, above 0 and at most 170 degrees (default 90)."
    },
    "form_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the least gap kept between the hub's tips and the start of the shaft's root fillet (default 0)."
    },
    "hub_addendum": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: how far the hub's teeth reach inward from the pitch circle, in modules (default 0.5)."
    },
    "hub_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The outside diameter of a new hub: required when a new hub is made, and refused otherwise (also when a\nface is picked). It must leave a rim around the hub's spaces at least half as deep as the teeth."
    },
    "hub_root_round": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The radius of the rounds in the corners of the hub's spaces (default 0)."
    },
    "hub_tip_round": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the radius of the rounds at the corners of the hub's teeth (default 0)."
    },
    "length": {
      "$ref": "#/$defs/LengthExpr",
      "description": "How far the teeth run along the shaft, from 0.001 to 100000 mm."
    },
    "major_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the gap between the shaft's tips and the bottom of the hub's spaces. Required."
    },
    "major_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the diameter over the shaft's tips. Required, but with `shaft_face` it may be left\nout: it is then the shaft's own diameter."
    },
    "make": {
      "anyOf": [
        {
          "$ref": "#/$defs/SplineMakeParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "With no face picked: which part to make (default: shaft)."
    },
    "master_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With a master spline: where its middle sits, in degrees counter-clockwise from angle 0, from -360 to 360\n(default 0). The whole spline, shaft and hub together, is turned by at most half a pitch to put it exactly\nthere. Refused without a master spline."
    },
    "master_spline": {
      "anyOf": [
        {
          "$ref": "#/$defs/MasterSplineParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The master spline (default none)."
    },
    "minor_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the gap between the hub's tips and the shaft's minor circle. Required."
    },
    "minor_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the diameter at the bottom of the shaft's spaces. Required."
    },
    "module": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the module, the pitch diameter divided by the count of teeth. Required, but with `shaft_face` it\nmay be left out: the spline then takes the shaft's own diameter."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "pressure_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the pressure angle, above 1 and at most 50 degrees (default 30)."
    },
    "profile_shift": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the profile shift in modules; positive moves tips and roots outward (default 0)."
    },
    "root_fillet": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the radius of the cutter's tip corner, which makes the root fillet, in modules (default 0.4)."
    },
    "root_round": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the radius where the shaft's flanks meet its minor circle (default 0, sharp)."
    },
    "shaft_face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the outside of the shaft the tooth spaces are cut into. With a face picked, `make` is not\nneeded: a shaft face cuts the shaft, a bore face cuts the hub, both cut both."
    },
    "shaft_start": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the face the shaft's teeth start from: the shaft's end, a shoulder, a chamfer or a round. The\nteeth start at the end of the shaft's round face nearest it and run into the face for `length`. Only with\n`shaft_face`. Left out, they start at the end nearest `shaft_face`, and that end is stored as the start."
    },
    "side_clearance": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The play between the flanks. Involute: both sides together, as an arc on the pitch circle. Straight and\nserration: on each side, square to the flanks. Required."
    },
    "teeth": {
      "$ref": "#/$defs/NumberExpr",
      "description": "How many teeth, a whole number: 3 to 2000 for involute teeth, 2 to 2000 for the others."
    },
    "thinning": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the length taken off each tooth's thickness on the pitch circle (default 0)."
    },
    "tip_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Involute: the gap between the shaft's tips and the hub's roots, above 0. Required."
    },
    "tip_corner": {
      "anyOf": [
        {
          "$ref": "#/$defs/TipCornerParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Straight and serration: how the corners at the shaft's tips are finished (default plain)."
    },
    "tip_size": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight and serration: the chamfer's length down the flank, or the round's radius. Required for\nchamfered or rounded corners."
    },
    "tooth_width": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Straight: the width of a tooth between its two parallel flanks. Required."
    },
    "type": {
      "$ref": "#/$defs/SplineKindParam",
      "description": "The kind of teeth: involute, straight or serration."
    }
  },
  "required": [
    "type",
    "teeth",
    "length",
    "side_clearance"
  ],
  "title": "ShaftSplineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`shaft\_spline.insert\` returns: a feature command's reply (the one Shaft Spline feature and the bodies), with the kernel's numbers.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` hub_major_diameter ` | ` number ` | Yes | The diameter at the bottom of the hub's spaces. | format: ` "double" ` |
| ` hub_minor_diameter ` | ` number ` | Yes | The diameter over the tips of the hub's teeth. | format: ` "double" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` positions ` | ` integer ` | Yes | In how many positions the hub goes on the shaft: the count of teeth, or 1 with a master spline. | minimum: ` 0 `; format: ` "uint32" ` |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` root_gap ` | ` number ` | Yes | The gap between the hub's tips and the shaft's roots. | format: ` "double" ` |
| ` shaft_major_diameter ` | ` number ` | Yes | The diameter over the shaft's tips. | format: ` "double" ` |
| ` shaft_minor_diameter ` | ` number ` | Yes | The diameter at the bottom of the shaft's spaces. | format: ` "double" ` |
| ` side_clearance_each ` | ` number ` | Yes | The gap between the flanks on each side with the hub centred. | format: ` "double" ` |
| ` teeth ` | ` integer ` | Yes | The count of teeth. | minimum: ` 0 `; format: ` "uint32" ` |
| ` tip_gap ` | ` number ` | Yes | The gap between the shaft's tips and the hub's roots. | format: ` "double" ` |
| ` turning_play ` | ` number ` | Yes | How far the hub turns on the shaft either way from centred before a flank touches. | format: ` "double" ` |
| ` type ` | [` SplineKindParam `](#output-json-schema-type-splinekindparam) | Yes | The kind of teeth. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` base_diameter ` | ` number \| null ` | No | Involute: the base diameter, from which the flanks unwind. | format: ` "double" ` |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` flank_tolerance ` | ` number \| null ` | No | Involute: how far the outlines given to the kernel for the flanks and fillets may be from the true curves, in mm. | format: ` "double" ` |
| ` form_diameter ` | ` number \| null ` | No | Involute: the diameter at which the shaft's involute flank starts above its root fillet. | format: ` "double" ` |
| ` form_gap ` | ` number \| null ` | No | Involute: the gap between the hub's tips and the start of the shaft's root fillet. | format: ` "double" ` |
| ` master_spline ` | [` MasterSplineMade `](#output-json-schema-type-mastersplinemade) \| ` null ` | No | The master spline, when there is one. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` pitch_diameter ` | ` number \| null ` | No | Involute: the pitch diameter, module times teeth. | format: ` "double" ` |
| ` sharp_tip_diameter ` | ` number \| null ` | No | Serration: the diameter at which a tooth's flanks, carried on, would meet. | format: ` "double" ` |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |
| ` undercut ` | ` boolean \| null ` | No | Involute: whether the cutter undercuts the shaft's flanks. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` master_spline `

- ` anyOf 1 ` — [` MasterSplineMade `](#output-json-schema-type-mastersplinemade)
- ` anyOf 2 ` — ` null `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MasterSplineMade

` object `

Where the master spline is, as made.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | The angle asked for, in degrees. | format: ` "double" ` |
| ` form ` | [` MasterSplineParam `](#output-json-schema-type-mastersplineparam) | Yes | \`tooth\_out\` or \`wide\_tooth\`. |  |
| ` tooth ` | ` integer ` | Yes | The tooth left out, or for a wide tooth the tooth before the space that is filled, counted counter-clockwise from the tooth at angle 0 before the turn. | minimum: ` 0 `; format: ` "uint32" ` |
| ` turn ` | ` number ` | Yes | How far the whole spline was turned to put the master spline at its angle, in degrees. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MasterSplineParam

` "none" ` \| ` "tooth_out" ` \| ` "wide_tooth" `

The master spline, which lets the hub go on one way only.

- ` oneOf 1 ` — ` "none" `: No master spline: the hub goes on in as many positions as there are teeth.
- ` oneOf 2 ` — ` "tooth_out" `: One tooth is left out of the shaft and the hub keeps one wide tooth in its place.
- ` oneOf 3 ` — ` "wide_tooth" `: One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.

#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SplineKindParam

` "involute" ` \| ` "straight" ` \| ` "serration" `

The kind of teeth.

- ` oneOf 1 ` — ` "involute" `: Involute teeth, as a rack with a rounded tip cuts them: \`module\`, \`pressure\_angle\`, \`addendum\`, \`dedendum\`, \`root\_fillet\`, \`profile\_shift\`, \`thinning\`; the fit \`side\_clearance\`, \`tip\_clearance\`, \`hub\_addendum\`, \`form\_clearance\`, \`hub\_root\_round\`.
- ` oneOf 2 ` — ` "straight" `: Straight-sided teeth with flanks parallel to the tooth's middle: \`major\_diameter\`, \`minor\_diameter\`, \`tooth\_width\`, \`root\_round\`, \`tip\_corner\`, \`tip\_size\`; the fit \`side\_clearance\`, \`major\_clearance\`, \`minor\_clearance\`, \`hub\_root\_round\`, \`hub\_tip\_round\`.
- ` oneOf 3 ` — ` "serration" `: A serration: many small teeth whose flanks meet at \`flank\_angle\`; otherwise as \`straight\`.

#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "MasterSplineMade": {
      "description": "Where the master spline is, as made.",
      "properties": {
        "angle": {
          "description": "The angle asked for, in degrees.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/MasterSplineParam",
          "description": "`tooth_out` or `wide_tooth`."
        },
        "tooth": {
          "description": "The tooth left out, or for a wide tooth the tooth before the space that is filled, counted\ncounter-clockwise from the tooth at angle 0 before the turn.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "turn": {
          "description": "How far the whole spline was turned to put the master spline at its angle, in degrees.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "form",
        "angle",
        "tooth",
        "turn"
      ],
      "type": "object"
    },
    "MasterSplineParam": {
      "description": "The master spline, which lets the hub go on one way only.",
      "oneOf": [
        {
          "const": "none",
          "description": "No master spline: the hub goes on in as many positions as there are teeth.",
          "type": "string"
        },
        {
          "const": "tooth_out",
          "description": "One tooth is left out of the shaft and the hub keeps one wide tooth in its place.",
          "type": "string"
        },
        {
          "const": "wide_tooth",
          "description": "One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.",
          "type": "string"
        }
      ]
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "SplineKindParam": {
      "description": "The kind of teeth.",
      "oneOf": [
        {
          "const": "involute",
          "description": "Involute teeth, as a rack with a rounded tip cuts them: `module`, `pressure_angle`, `addendum`,\n`dedendum`, `root_fillet`, `profile_shift`, `thinning`; the fit `side_clearance`, `tip_clearance`,\n`hub_addendum`, `form_clearance`, `hub_root_round`.",
          "type": "string"
        },
        {
          "const": "straight",
          "description": "Straight-sided teeth with flanks parallel to the tooth's middle: `major_diameter`, `minor_diameter`,\n`tooth_width`, `root_round`, `tip_corner`, `tip_size`; the fit `side_clearance`, `major_clearance`,\n`minor_clearance`, `hub_root_round`, `hub_tip_round`.",
          "type": "string"
        },
        {
          "const": "serration",
          "description": "A serration: many small teeth whose flanks meet at `flank_angle`; otherwise as `straight`.",
          "type": "string"
        }
      ]
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `shaft_spline.insert` returns: a feature command's reply (the one Shaft Spline feature and the bodies),\nwith the kernel's numbers.",
  "properties": {
    "base_diameter": {
      "description": "Involute: the base diameter, from which the flanks unwind.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flank_tolerance": {
      "description": "Involute: how far the outlines given to the kernel for the flanks and fillets may be from the true curves,\nin mm.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "form_diameter": {
      "description": "Involute: the diameter at which the shaft's involute flank starts above its root fillet.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "form_gap": {
      "description": "Involute: the gap between the hub's tips and the start of the shaft's root fillet.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "hub_major_diameter": {
      "description": "The diameter at the bottom of the hub's spaces.",
      "format": "double",
      "type": "number"
    },
    "hub_minor_diameter": {
      "description": "The diameter over the tips of the hub's teeth.",
      "format": "double",
      "type": "number"
    },
    "master_spline": {
      "anyOf": [
        {
          "$ref": "#/$defs/MasterSplineMade"
        },
        {
          "type": "null"
        }
      ],
      "description": "The master spline, when there is one."
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "pitch_diameter": {
      "description": "Involute: the pitch diameter, module times teeth.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "positions": {
      "description": "In how many positions the hub goes on the shaft: the count of teeth, or 1 with a master spline.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "root_gap": {
      "description": "The gap between the hub's tips and the shaft's roots.",
      "format": "double",
      "type": "number"
    },
    "shaft_major_diameter": {
      "description": "The diameter over the shaft's tips.",
      "format": "double",
      "type": "number"
    },
    "shaft_minor_diameter": {
      "description": "The diameter at the bottom of the shaft's spaces.",
      "format": "double",
      "type": "number"
    },
    "sharp_tip_diameter": {
      "description": "Serration: the diameter at which a tooth's flanks, carried on, would meet.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "side_clearance_each": {
      "description": "The gap between the flanks on each side with the hub centred.",
      "format": "double",
      "type": "number"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "teeth": {
      "description": "The count of teeth.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "tip_gap": {
      "description": "The gap between the shaft's tips and the hub's roots.",
      "format": "double",
      "type": "number"
    },
    "turning_play": {
      "description": "How far the hub turns on the shaft either way from centred before a flank touches.",
      "format": "double",
      "type": "number"
    },
    "type": {
      "$ref": "#/$defs/SplineKindParam",
      "description": "The kind of teeth."
    },
    "undercut": {
      "description": "Involute: whether the cutter undercuts the shaft's flanks.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms",
    "type",
    "teeth",
    "shaft_major_diameter",
    "shaft_minor_diameter",
    "hub_major_diameter",
    "hub_minor_diameter",
    "side_clearance_each",
    "tip_gap",
    "root_gap",
    "turning_play",
    "positions"
  ],
  "title": "ShaftSplineAdded",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Adds one Shaft Spline feature. Each number is a number or an expression (lengths in the design's unit, angles in degrees). shaft_face?: [x,y,z] a point on the outside of a shaft to cut the spline into; bore_face?: [x,y,z] a point on a bore to cut the hub's spline into (with a face picked, make is not needed and hub_diameter is refused); shaft_start?, bore_start?: [x,y,z] a point on the face the teeth start from (the part's end, a shoulder, a chamfer): they start at the end of the round face nearest it and run into the face for length (left out: the end nearest shaft_face or bore_face; each only with its face); type: involute|straight|serration; teeth (3..2000 involute, 2..2000 otherwise); length: at least 0.001 mm; make?: shaft|hub|both (default shaft; with no face picked); hub_diameter?: the outside of a new hub (required with a new hub, refused otherwise); with shaft_face, the size may be left out (module for involute, major_diameter otherwise): the spline then takes the shaft's own diameter, and with the size given the shaft is turned down or built up to it; involute: module, pressure_angle? (deg, default 30), addendum?, dedendum?, root_fillet?, profile_shift?, hub_addendum? (modules; defaults 0.5, 0.85, 0.4, 0, 0.5), thinning? (default 0), side_clearance (both sides on the pitch circle), tip_clearance, form_clearance? (default 0), hub_root_round? (default 0); straight and serration: major_diameter, minor_diameter, tooth_width (straight) | flank_angle? (serration, deg, default 90), root_round? (default 0), tip_corner?: plain|chamfered|rounded (default plain) with tip_size, side_clearance (each side, square to the flanks), major_clearance, minor_clearance, hub_root_round?, hub_tip_round? (default 0); master_spline?: none|tooth_out|wide_tooth (default none) with master_angle? (deg from angle 0, -360..360, default 0, refused without a master spline; the whole spline turns to put the master spline exactly there); cutter_diameter?: each tooth space cut into a picked shaft ends in the cutter's curve (without it the spaces end square); end_chamfer?: a chamfer on the ends of the shaft's teeth, this far along the shaft (alone: at 45 degrees, as far in from the major diameter), with end_chamfer_distance2? (how far in from the major diameter) or end_chamfer_angle? (deg to the shaft's surface, above 0 and below 90), not both; entry_chamfer?, entry_chamfer_distance2?, entry_chamfer_angle?: the same where the teeth run out of the hub's bore, out from the tops of the hub's teeth (on a picked face: on the end the teeth start from, and on the far end where the teeth run the whole face; on a new part: on both ends; each cut by the spline, so it is made again when the size or the teeth change; default none; a second distance or an angle only with its chamfer); name? → the feature, the bodies, the diameters, clearances, turning play (deg) and positions
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shaft_spline",
  "id": "shaft_spline.insert",
  "label": "Shaft Spline",
  "panel": "CREATE",
  "params": "Adds one Shaft Spline feature. Each number is a number or an expression (lengths in the design's unit, angles in degrees). shaft_face?: [x,y,z] a point on the outside of a shaft to cut the spline into; bore_face?: [x,y,z] a point on a bore to cut the hub's spline into (with a face picked, make is not needed and hub_diameter is refused); shaft_start?, bore_start?: [x,y,z] a point on the face the teeth start from (the part's end, a shoulder, a chamfer): they start at the end of the round face nearest it and run into the face for length (left out: the end nearest shaft_face or bore_face; each only with its face); type: involute|straight|serration; teeth (3..2000 involute, 2..2000 otherwise); length: at least 0.001 mm; make?: shaft|hub|both (default shaft; with no face picked); hub_diameter?: the outside of a new hub (required with a new hub, refused otherwise); with shaft_face, the size may be left out (module for involute, major_diameter otherwise): the spline then takes the shaft's own diameter, and with the size given the shaft is turned down or built up to it; involute: module, pressure_angle? (deg, default 30), addendum?, dedendum?, root_fillet?, profile_shift?, hub_addendum? (modules; defaults 0.5, 0.85, 0.4, 0, 0.5), thinning? (default 0), side_clearance (both sides on the pitch circle), tip_clearance, form_clearance? (default 0), hub_root_round? (default 0); straight and serration: major_diameter, minor_diameter, tooth_width (straight) | flank_angle? (serration, deg, default 90), root_round? (default 0), tip_corner?: plain|chamfered|rounded (default plain) with tip_size, side_clearance (each side, square to the flanks), major_clearance, minor_clearance, hub_root_round?, hub_tip_round? (default 0); master_spline?: none|tooth_out|wide_tooth (default none) with master_angle? (deg from angle 0, -360..360, default 0, refused without a master spline; the whole spline turns to put the master spline exactly there); cutter_diameter?: each tooth space cut into a picked shaft ends in the cutter's curve (without it the spaces end square); end_chamfer?: a chamfer on the ends of the shaft's teeth, this far along the shaft (alone: at 45 degrees, as far in from the major diameter), with end_chamfer_distance2? (how far in from the major diameter) or end_chamfer_angle? (deg to the shaft's surface, above 0 and below 90), not both; entry_chamfer?, entry_chamfer_distance2?, entry_chamfer_angle?: the same where the teeth run out of the hub's bore, out from the tops of the hub's teeth (on a picked face: on the end the teeth start from, and on the far end where the teeth run the whole face; on a new part: on both ends; each cut by the spline, so it is made again when the size or the teeth change; default none; a second distance or an angle only with its chamfer); name? → the feature, the bodies, the diameters, clearances, turning play (deg) and positions",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Shaft Spline",
      "tab": "Model"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
