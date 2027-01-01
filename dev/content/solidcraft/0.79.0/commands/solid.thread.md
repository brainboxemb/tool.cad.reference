{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.thread",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.thread.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.thread.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.thread.json)

## Input JSON Schema

Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's (internal). Cosmetic: the model is unchanged and \`model.threads\` lists the thread. Modelled (\`modeled: true\`): the face is set to the thread's own size first (a shaft's to its major diameter, a hole's to its minor: the middle of the class's limits with a class, else the basic size; a taper thread's shaft thinner than its pipe is set to the pipe and its hole wider than its tap drill to the drill, so its crests follow its taper), so a 6.2 mm shaft threaded M6 is an M6 shaft, and the thread's profile is cut into the body there. A face that can't be set to the size is refused, saying why. Past a free end the groove runs out a pitch into the air (or through a chamfer). At a shoulder, a head or a blind hole's bottom it stops with its section clear of it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chamfer_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | A chamfered end's angle to the axis, on any thread, cosmetic or modelled: a shaft's tip, a hole's countersunk entry. Default: 45 deg. Only with \`tip: start\`, \`end\` or \`both\`. |  |
| ` chamfer_depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A chamfered end's depth, radial: on a shaft from the major diameter, in a hole from the minor. Default for a metric shaft: down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; for every other thread as far past its root in proportion to its depth (1.226869 / 1.082532 of it). Only with \`tip: start\`, \`end\` or \`both\`. |  |
| ` class ` | ` string \| null ` | No | The thread's tolerance class: one the thread service gives the thread on the face's side (a shaft's \`6g\` or \`2A\`, a hole's \`6H\` or \`2B\`). A side whose standard gives it one tolerance with no class letter takes it as \`internal\` or \`external\` (a G or Rp hole: \`internal\`); a taper thread takes none. A modelled thread is made at the middle of its tolerances; a cosmetic one carries it for drawings. A class the designation writes after the size (\`1/4-20 UNC-2A\`) is its class too; given both, they must agree. Blank text is the same as left out. Needs \`designation\`. | default: ` null ` |
| ` clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A modelled thread's clearance, radial, in mm: its whole profile moved that far away from the material, so a printed bolt and nut fit. 0 or more, less than the thread's depth; not on a taper pipe thread. Default: 0, the thread's own size. |  |
| ` cone_tip ` | ` boolean ` | No | False keeps the ring older designs cut their chamfered ends with, and so their faces; true cuts them as a Chamfer of the threaded rim does. Default: true. |  |
| ` continuous_flanks ` | ` boolean ` | No | False keeps the older construction: half-turn faces, and the groove cut before the chamfer. Default: true. |  |
| ` designation ` | ` string \| null ` | No | The size, as the thread service reads it, of any series, kept as given: metric "M8", "M8x1", a custom "M7x0.9", "M16xPh3P1.5" (lead 3, pitch 1.5), "M8x1-LH" (left-handed); Unified "1/4-20 UNC", "1/4-20 UNC-2A" (with its class), "#10-32 UNF"; Whitworth "1/4 BSW" (or "1/4-20 BSW"), "7/32 BSF", "2BA"; pipe "G 1/2", "R 1/2" (external taper), "Rc 1/2" (internal taper), "Rp 1/2" (internal parallel), "1/2-14 NPT", "Pg 9"; power "Tr20x4", "Tr40x14(P7)", "1/2-10 ACME", "1/2-10 Stub ACME", "S20x4", "2.5-8 BUTT"; the knuckle thread "Rd 40 x 1/6", cosmetic only (its round form is no polygon to cut); a custom thread off the standards' lists (series \`custom\`): \`Custom \<d\>x\<P\>x\<angle\>\` in mm and degrees for a V (ISO 68-1's V at 20 to 90°), or \`Custom \<symbol\>\<d\>x\<P\>\` in mm for \`Tr\` (30°), \`Acme\` (29°), \`S\` (3°/30° buttress), \`Butt\` (7°/45° buttress) or \`Square\`, in any case: "Custom 10x1.5x60", "Custom Tr20x2.5". Blank text is the same as left out. Also accepts a text parameter name or a text expression, as in sketch.text (\`size\_name\` or \`'M' + number(size, 0)\`). A designation the thread service reads takes precedence. The expression is saved and evaluated on every rebuild, including configuration changes; an unknown evaluated designation is refused with its evaluated text. Default: the size of the series that fits the face, from its catalogue sizes: a shaft the size whose major diameter is nearest, a hole the size whose major diameter it is (a 12 mm hole is M12), else the size whose drill is nearest; past the series' largest size, the sizes its family lists beyond it at their coarsest pitch, ISO 261's for ISO metric (a 100 mm shaft is M100x6); a face past every size is refused (a custom thread has none: it needs its designation). | default: ` null ` |
| ` ease_in ` | ` not specified ` | No | Gone: always refused, with a note. A thread's start runs off its free end, plain or chamfered (\`tip: start\`); fade the inner end with \`ease\_out\`. | default: ` null ` |
| ` ease_out ` | [` ThreadRunout `](#input-json-schema-type-threadrunout) \| ` null ` | No |  |  |
| ` extent ` | ` string \| null ` | No | How far the thread runs: full (the whole face, with no \`length\` or \`up\_to\`), length (needs \`length\`) or up\_to (needs \`up\_to\`). Default: length when \`length\` is given, up\_to when \`up\_to\` is, else full. | default: ` null `; enum: ` ["full", "length", "up_to", null] ` |
| ` face ` | [` ThreadFacePoint `](#input-json-schema-type-threadfacepoint) \| ` null ` | No |  |  |
| ` faces ` | [` ThreadFaces `](#input-json-schema-type-threadfaces) | No |  |  |
| ` form ` | ` not specified ` | No | Gone: always refused, with a note. Give \`series\` instead: a series key such as \`iso\_metric\_coarse\` or \`unc\`, or the catalogue's name for one. | default: ` null ` |
| ` from ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point near the end of the face the thread starts at, in mm. Default: the face's only free end (the one with no material past it); else the end the \`face\` point lies within a third of the face of. A pick in the middle of a face whose ends are alike is refused. |  |
| ` hand ` | ` string \| null ` | No | Which way the thread turns: right, left, or both (a right- and a left-handed groove crossing, as on a reversing screw). Default: right. | default: ` null `; enum: ` ["right", "left", "both", null] ` |
| ` length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far the thread runs, from where it starts (the end it starts at, or \`offset\` in from it). Not with \`up\_to\`. |  |
| ` modeled ` | ` boolean \| null ` | No | True: set the face to the thread's own size and cut the thread into the body there, the thread service's groove of its series, at the middle of the class with one (a knuckle thread is refused: its round form is no polygon). False: a cosmetic thread, which leaves the model as it is. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far in from the end it starts at (\`from\`) the thread starts, leaving that much of the face plain; \`length\` and \`up\_to\` are measured from there. 0 or more, shorter than the face; not with \`tip: start\` or a taper pipe thread. Default: 0, the thread starts at that end. |  |
| ` old_auto_size ` | ` boolean \| null ` | No | True: an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter (a 12 mm hole is M14). Set on those threads, so they stay as they were when edited. Ignored with a \`designation\`. Default: false. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, which every feature records; each an existing body or \`\*\`. A thread finds its faces by their points (and the bodies \`faces\` names), whatever this lists. |  |
| ` series ` | ` string \| null ` | No | The thread's series, by its key (iso\_metric\_coarse, iso\_metric\_fine, mj, unc, unf, unef, un\_constant\_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp\_g, bspt\_r, pg, acme, stub\_acme, trapezoidal, square, buttress\_metric, buttress\_inch, whitworth\_bsw, whitworth\_bsf, ba, knuckle, sti\_inch, sti\_metric, camera\_filter, custom) or the catalogue's name for it (\`UNC\`, \`Whitworth BSW\`, \`ISO metric coarse (M)\`, \`Custom\`); matching ignores case and surrounding spaces. Without a designation the face is sized from the series' catalogue sizes; with one, the designation must name a thread of the series. custom is a thread off the standards' lists, made from its designation alone (\`Custom 10x1.5x60\`, \`Custom Tr20x2.5\`): it lists no sizes, so it needs one. Blank text is the same as left out. Default: the series \`designation\` names, else iso\_metric\_coarse. | default: ` null ` |
| ` single_face_selection ` | ` boolean ` | No | True: the Thread came from a single face picked on its own, and keeps replacing that one face when it is edited. Needs exactly one entry in \`faces\`. Default: false. |  |
| ` start_on_face ` | ` boolean ` | No | False keeps the start older designs' modelled grooves have, on the world axes; true starts the groove on the side of a Cylinder or of an extruded sketch circle on the frame that cylinder was built on, round the axis on its y axis and along it at the end its axis starts from, so it turns with the part. Any other face, such as an imported one, keeps the start on the world axes. Default: true. |  |
| ` starts ` | ` integer \| null ` | No | How many grooves, each a turn's starts-th further round: the lead is starts times the pitch. A whole number from 1 to 8. A designation that gives the lead gives the starts. Default: 1. | default: ` null `; minimum: ` 1 `; maximum: ` 8 `; format: ` "uint32" ` |
| ` steep_flank ` | ` string \| null ` | No | For buttress threads only, the series buttress\_metric and buttress\_inch and a custom thread of the S or Butt profile (refused with any other thread): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points. | default: ` null `; enum: ` ["start", "end", null] ` |
| ` tip ` | ` string \| null ` | No | Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an \`offset\`, which starts the thread inside the face); end (only the far end, which must be free); or both (each free end the thread reaches). A modelled thread's chamfered end is the same cut as a Chamfer of that rim after the Thread: the cone trims the thread's first teeth. Default: none. | default: ` null `; enum: ` ["none", "start", "end", "both", null] ` |
| ` to_bottom ` | ` boolean \| null ` | No | A modelled internal thread only (\`modeled: true\`): at a blind hole's bottom the groove runs down to the bottom, its last turn trimmed at the bottom's plane, instead of stopping clear of it. A square end only: not with \`ease\_out\`. Default: false. | default: ` null ` |
| ` up_to ` | [` ThreadUpTo `](#input-json-schema-type-threadupto) \| ` null ` | No |  |  |


### Structure: ` chamfer_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` chamfer_depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` ease_out `

- ` anyOf 1 ` — [` ThreadRunout `](#input-json-schema-type-threadrunout)
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` ThreadFacePoint `](#input-json-schema-type-threadfacepoint)
- ` anyOf 2 ` — ` null `

### Structure: ` from `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` length `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` up_to `

- ` anyOf 1 ` — [` ThreadUpTo `](#input-json-schema-type-threadupto)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
        - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ThreadFacePoint

[` Point3 `](#input-json-schema-type-point3) \| ` object `

A point on the cylindrical face to thread, in mm: \[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}. Give it or \`faces\`.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type ThreadFaces

` array ` of (` object `)

The cylindrical faces to thread with the same options, 1 to 1024, each \{"body", "point"\}: the body's exact world name or an unambiguous definition name, and a point on the face in mm. Every body must belong to the same component. An automatic size fits each face on its own. Not with \`face\`. minItems: ` 1 `; maxItems: ` 1024 `

- ` Array item ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type ThreadRunout

` string ` \| [` LengthExpr `](#input-json-schema-type-lengthexpr)

Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (\`tip\`).

- ` anyOf 1 ` — ` string `: enum: ` ["standard", "short"] `
- ` anyOf 2 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

#### Input JSON Schema type ThreadUpTo

[` Point3 `](#input-json-schema-type-point3) \| [` Plane `](#input-json-schema-type-plane)

Where the thread ends: a point in mm, such as on a shoulder face (the thread runs to its place along the axis), or a plane (the thread runs to where the plane crosses the axis). Not with \`length\`.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — [` Plane `](#input-json-schema-type-plane)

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
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "anyOf": [
            {
              "properties": {
                "x_dir": {
                  "$ref": "#/$defs/Direction3"
                },
                "y_dir": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "x_dir",
                "y_dir"
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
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
    "ThreadFacePoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        }
      ],
      "description": "A point on the cylindrical face to thread, in mm: [x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}. Give it or `faces`."
    },
    "ThreadFaces": {
      "description": "The cylindrical faces to thread with the same options, 1 to 1024, each {\"body\", \"point\"}: the body's exact world name or an unambiguous definition name, and a point on the face in mm. Every body must belong to the same component. An automatic size fits each face on its own. Not with `face`.",
      "items": {
        "properties": {
          "body": {
            "type": "string"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "body",
          "point"
        ],
        "type": "object"
      },
      "maxItems": 1024,
      "minItems": 1,
      "type": "array"
    },
    "ThreadRunout": {
      "anyOf": [
        {
          "enum": [
            "standard",
            "short"
          ],
          "type": "string"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        }
      ],
      "description": "Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (`tip`)."
    },
    "ThreadUpTo": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "$ref": "#/$defs/Plane"
        }
      ],
      "description": "Where the thread ends: a point in mm, such as on a shoulder face (the thread runs to its place along the axis), or a plane (the thread runs to where the plane crosses the axis). Not with `length`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's\n(internal). Cosmetic: the model is unchanged and `model.threads` lists the thread. Modelled\n(`modeled: true`): the face is set to the thread's own size first (a shaft's to its major\ndiameter, a hole's to its minor: the middle of the class's limits with a class, else the basic\nsize; a taper thread's shaft thinner than its pipe is set to the pipe and its hole wider than\nits tap drill to the drill, so its crests follow its taper), so a 6.2 mm shaft threaded M6 is\nan M6 shaft, and the thread's profile is cut into the body there. A face that can't be set to\nthe size is refused, saying why. Past a free end the groove runs out a pitch into the air (or through a\nchamfer). At a shoulder, a head or a blind hole's bottom it stops with its section clear of it.\nOne undo step.",
  "properties": {
    "chamfer_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered end's angle to the axis, on any thread, cosmetic or modelled: a shaft's tip, a\nhole's countersunk entry. Default: 45 deg. Only with `tip: start`, `end` or `both`."
    },
    "chamfer_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered end's depth, radial: on a shaft from the major diameter, in a hole from the\nminor. Default for a metric shaft: down to the external minor diameter d3 = d - 1.226869 P\n(ISO 724), the largest ISO 4753 allows; for every other thread as far past its root in\nproportion to its depth (1.226869 / 1.082532 of it). Only with `tip: start`, `end` or `both`."
    },
    "class": {
      "default": null,
      "description": "The thread's tolerance class: one the thread service gives the thread on the face's side (a\nshaft's `6g` or `2A`, a hole's `6H` or `2B`). A side whose standard gives it one tolerance\nwith no class letter takes it as `internal` or `external` (a G or Rp hole: `internal`); a\ntaper thread takes none. A modelled thread is made at the middle of its tolerances; a\ncosmetic one carries it for drawings.\nA class the designation writes after the size (`1/4-20 UNC-2A`) is its class too; given\nboth, they must agree. Blank text is the same as left out. Needs `designation`.",
      "type": [
        "string",
        "null"
      ]
    },
    "clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A modelled thread's clearance, radial, in mm: its whole profile moved that far away from\nthe material, so a printed bolt and nut fit. 0 or more, less than the thread's depth; not on\na taper pipe thread. Default: 0, the thread's own size."
    },
    "cone_tip": {
      "description": "False keeps the ring older designs cut their chamfered ends with, and so their faces; true\ncuts them as a Chamfer of the threaded rim does. Default: true.",
      "type": "boolean"
    },
    "continuous_flanks": {
      "description": "False keeps the older construction: half-turn faces, and the groove cut before the chamfer.\nDefault: true.",
      "type": "boolean"
    },
    "designation": {
      "default": null,
      "description": "The size, as the thread service reads it, of any series, kept as given: metric \"M8\", \"M8x1\",\na custom \"M7x0.9\", \"M16xPh3P1.5\" (lead 3, pitch 1.5), \"M8x1-LH\" (left-handed); Unified\n\"1/4-20 UNC\", \"1/4-20 UNC-2A\" (with its class), \"#10-32 UNF\"; Whitworth\n\"1/4 BSW\" (or \"1/4-20 BSW\"), \"7/32 BSF\", \"2BA\"; pipe \"G 1/2\", \"R 1/2\" (external taper),\n\"Rc 1/2\" (internal taper), \"Rp 1/2\" (internal parallel), \"1/2-14 NPT\", \"Pg 9\"; power\n\"Tr20x4\", \"Tr40x14(P7)\", \"1/2-10 ACME\", \"1/2-10 Stub ACME\", \"S20x4\", \"2.5-8 BUTT\"; the\nknuckle thread \"Rd 40 x 1/6\", cosmetic only (its round form is no polygon to cut); a custom\nthread off the standards' lists (series `custom`): `Custom <d>x<P>x<angle>` in mm and\ndegrees for a V (ISO 68-1's V at 20 to 90°), or `Custom <symbol><d>x<P>` in mm for `Tr`\n(30°), `Acme` (29°), `S` (3°/30° buttress), `Butt` (7°/45° buttress) or `Square`, in any\ncase: \"Custom 10x1.5x60\", \"Custom Tr20x2.5\". Blank text is the same as left out.\nAlso accepts a text parameter name or a text expression, as in sketch.text\n(`size_name` or `'M' + number(size, 0)`). A designation the thread service reads takes\nprecedence. The expression is saved and evaluated on every rebuild, including configuration\nchanges; an unknown evaluated designation is refused with its evaluated text. Default: the size of the series\nthat fits the face, from its catalogue sizes: a shaft the size whose major diameter is\nnearest, a hole the size whose major diameter it is (a 12 mm hole is M12), else the size\nwhose drill is nearest; past the series' largest size, the sizes its family lists beyond it\nat their coarsest pitch, ISO 261's for ISO metric (a 100 mm shaft is M100x6); a face past\nevery size is refused (a custom thread has none: it needs its designation).",
      "type": [
        "string",
        "null"
      ]
    },
    "ease_in": {
      "default": null,
      "description": "Gone: always refused, with a note. A thread's start runs off its free end, plain or\nchamfered (`tip: start`); fade the inner end with `ease_out`."
    },
    "ease_out": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadRunout"
        },
        {
          "type": "null"
        }
      ]
    },
    "extent": {
      "default": null,
      "description": "How far the thread runs: full (the whole face, with no `length` or `up_to`), length (needs `length`) or up_to (needs `up_to`). Default: length when `length` is given, up_to when `up_to` is, else full.",
      "enum": [
        "full",
        "length",
        "up_to",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadFacePoint"
        },
        {
          "type": "null"
        }
      ]
    },
    "faces": {
      "$ref": "#/$defs/ThreadFaces"
    },
    "form": {
      "default": null,
      "description": "Gone: always refused, with a note. Give `series` instead: a series key such as\n`iso_metric_coarse` or `unc`, or the catalogue's name for one."
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point near the end of the face the thread starts at, in mm. Default: the face's only free\nend (the one with no material past it); else the end the `face` point lies within a third of\nthe face of. A pick in the middle of a face whose ends are alike is refused."
    },
    "hand": {
      "default": null,
      "description": "Which way the thread turns: right, left, or both (a right- and a left-handed groove crossing, as on a reversing screw). Default: right.",
      "enum": [
        "right",
        "left",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "length": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the thread runs, from where it starts (the end it starts at, or `offset` in from it).\nNot with `up_to`."
    },
    "modeled": {
      "default": null,
      "description": "True: set the face to the thread's own size and cut the thread into the body there, the\nthread service's groove of its series, at the middle of the class with one (a knuckle thread\nis refused: its round form is no polygon). False: a cosmetic thread, which leaves the model\nas it is. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far in from the end it starts at (`from`) the thread starts, leaving that much of the face\nplain; `length` and `up_to` are measured from there. 0 or more, shorter than the face; not\nwith `tip: start` or a taper pipe thread. Default: 0, the thread starts at that end."
    },
    "old_auto_size": {
      "default": null,
      "description": "True: an automatic size keeps the rule of designs saved before a hole was sized by its\nnominal diameter (a 12 mm hole is M14). Set on those threads, so they stay as they were when\nedited. Ignored with a `designation`. Default: false.",
      "type": [
        "boolean",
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
      "description": "The bodies taking part, which every feature records; each an existing body or `*`. A\nthread finds its faces by their points (and the bodies `faces` names), whatever this lists."
    },
    "series": {
      "default": null,
      "description": "The thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `ISO metric coarse (M)`, `Custom`); matching ignores case and surrounding spaces. Without a designation the face is sized from the series' catalogue sizes; with one, the designation must name a thread of the series. custom is a thread off the standards' lists, made from its designation alone (`Custom 10x1.5x60`, `Custom Tr20x2.5`): it lists no sizes, so it needs one. Blank text is the same as left out. Default: the series `designation` names, else iso_metric_coarse.",
      "type": [
        "string",
        "null"
      ]
    },
    "single_face_selection": {
      "description": "True: the Thread came from a single face picked on its own, and keeps replacing that one\nface when it is edited. Needs exactly one entry in `faces`. Default: false.",
      "type": "boolean"
    },
    "start_on_face": {
      "description": "False keeps the start older designs' modelled grooves have, on the world axes; true starts\nthe groove on the side of a Cylinder or of an extruded sketch circle on the frame that\ncylinder was built on, round the axis on its y axis and along it at the end its axis starts\nfrom, so it turns with the part. Any other face, such as an imported one, keeps the start\non the world axes. Default: true.",
      "type": "boolean"
    },
    "starts": {
      "default": null,
      "description": "How many grooves, each a turn's starts-th further round: the lead is starts times the\npitch. A whole number from 1 to 8. A designation that gives the lead gives the starts.\nDefault: 1.",
      "format": "uint32",
      "maximum": 8,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "steep_flank": {
      "default": null,
      "description": "For buttress threads only, the series buttress_metric and buttress_inch and a custom thread of the S or Butt profile (refused with any other thread): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points.",
      "enum": [
        "start",
        "end",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "tip": {
      "default": null,
      "description": "Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); end (only the far end, which must be free); or both (each free end the thread reaches). A modelled thread's chamfered end is the same cut as a Chamfer of that rim after the Thread: the cone trims the thread's first teeth. Default: none.",
      "enum": [
        "none",
        "start",
        "end",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "to_bottom": {
      "default": null,
      "description": "A modelled internal thread only (`modeled: true`): at a blind hole's bottom the groove\nruns down to the bottom, its last turn trimmed at the bottom's plane, instead of stopping\nclear of it. A square end only: not with `ease_out`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "up_to": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadUpTo"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "ThreadParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.thread\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` thread ` | [` ModelThread `](#output-json-schema-type-modelthread) \| ` null ` | Yes | The cosmetic thread on the first face, if any, or \`null\` for a modelled thread (which is the body's groove, not an annotation). \`model.threads\` lists both kinds. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` threads ` | ` array \| null ` | No | With \`faces\`: each face's cosmetic thread, in the order given (empty for a modelled thread). Left out with \`face\`. |  |
| ` warning ` | ` string \| null ` | No | A warning from the evaluation, such as a groove that could not be run down to a shoulder. Left out when there is none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` thread `

- ` anyOf 1 ` — [` ModelThread `](#output-json-schema-type-modelthread)
- ` anyOf 2 ` — ` null `

### Structure: ` threads `

- ` Array item ` — [` ModelThread `](#output-json-schema-type-modelthread)

### Referenced types

#### Output JSON Schema type ModelThread

` object `

A thread: on which cylinder, its size, and the threaded part of the axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis_point ` | ` array ` of (` number `) | Yes | A point on the axis, which \`start\` and \`end\` are measured from. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body it is on. |  |
| ` designation ` | ` string ` | Yes | Its size and any tolerance class, such as \`M6x1\`, \`M8-6g\` or \`1/4-20 UNC-2A\`. |  |
| ` end ` | ` number ` | Yes | Where it ends (mm). | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The id of the thread feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` hand ` | [` ThreadHand `](#output-json-schema-type-threadhand) | Yes | Which way it turns. |  |
| ` internal ` | ` boolean ` | Yes | Whether it is cut into a hole rather than on a shaft. |  |
| ` major_diameter ` | ` number ` | Yes | Its major diameter (mm). | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes | Its pitch (mm). | format: ` "double" ` |
| ` radius ` | ` number ` | Yes | The radius of the cylindrical face it is on (mm). | format: ` "double" ` |
| ` series ` | [` ThreadSeries `](#output-json-schema-type-threadseries) | Yes | Its series in the thread catalogue, by its key. |  |
| ` start ` | ` number ` | Yes | Where the threaded part starts along the axis from \`axis\_point\` (mm). | format: ` "double" ` |
| ` starts ` | ` integer ` | Yes | How many starts it has. | minimum: ` 0 `; format: ` "uint32" ` |
| ` class ` | ` string \| null ` | No | Its tolerance class as written (a Thread's \`class\`, a tapped hole's \`thread\_class\`), such as \`6g\` or \`2B\`. Left out when none was given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadHand

` string ` \| ` "both" `

Which way a thread turns.

- ` oneOf 1 ` — ` string `: enum: ` ["right", "left"] `
- ` oneOf 2 ` — ` "both" `: A right- and a left-handed groove crossing on one face (a reversing screw).

#### Output JSON Schema type ThreadSeries

` "iso_metric_coarse" ` \| ` "iso_metric_fine" ` \| ` "mj" ` \| ` "unc" ` \| ` "unf" ` \| ` "unef" ` \| ` "un_constant_pitch" ` \| ` "uns" ` \| ` "unj" ` \| ` "npt" ` \| ` "nptf" ` \| ` "npsm" ` \| ` "npsl" ` \| ` "npsh" ` \| ` "bspp_g" ` \| ` "bspt_r" ` \| ` "pg" ` \| ` "acme" ` \| ` "stub_acme" ` \| ` "trapezoidal" ` \| ` "square" ` \| ` "buttress_metric" ` \| ` "buttress_inch" ` \| ` "whitworth_bsw" ` \| ` "whitworth_bsf" ` \| ` "ba" ` \| ` "knuckle" ` \| ` "sti_inch" ` \| ` "sti_metric" ` \| ` "camera_filter" ` \| ` "custom" `

A series of the thread catalogue, by its key: the items of the thread service's catalogue, in its order, each under the catalogue's name for it; the last, custom, a thread off the standards' lists, made from its designation (\`Custom 10x1.5x60\` for a 60 degree V, \`Custom Tr20x2.5\`).

- ` oneOf 1 ` — ` "iso_metric_coarse" `: ISO metric coarse (M).
- ` oneOf 2 ` — ` "iso_metric_fine" `: ISO metric fine (M).
- ` oneOf 3 ` — ` "mj" `: MJ.
- ` oneOf 4 ` — ` "unc" `: UNC.
- ` oneOf 5 ` — ` "unf" `: UNF.
- ` oneOf 6 ` — ` "unef" `: UNEF.
- ` oneOf 7 ` — ` "un_constant_pitch" `: UN constant pitch.
- ` oneOf 8 ` — ` "uns" `: UNS special sizes.
- ` oneOf 9 ` — ` "unj" `: UNJ.
- ` oneOf 10 ` — ` "npt" `: NPT.
- ` oneOf 11 ` — ` "nptf" `: NPTF.
- ` oneOf 12 ` — ` "npsm" `: NPSM.
- ` oneOf 13 ` — ` "npsl" `: NPSL.
- ` oneOf 14 ` — ` "npsh" `: NPSH.
- ` oneOf 15 ` — ` "bspp_g" `: BSPP (G).
- ` oneOf 16 ` — ` "bspt_r" `: BSPT (R, Rp, Rc).
- ` oneOf 17 ` — ` "pg" `: Pg.
- ` oneOf 18 ` — ` "acme" `: Acme.
- ` oneOf 19 ` — ` "stub_acme" `: Stub Acme.
- ` oneOf 20 ` — ` "trapezoidal" `: Trapezoidal (Tr).
- ` oneOf 21 ` — ` "square" `: Square.
- ` oneOf 22 ` — ` "buttress_metric" `: Buttress, metric (DIN 513).
- ` oneOf 23 ` — ` "buttress_inch" `: Buttress, inch (ANSI B1.9).
- ` oneOf 24 ` — ` "whitworth_bsw" `: Whitworth BSW.
- ` oneOf 25 ` — ` "whitworth_bsf" `: Whitworth BSF.
- ` oneOf 26 ` — ` "ba" `: BA.
- ` oneOf 27 ` — ` "knuckle" `: Knuckle (Rd, DIN 405).
- ` oneOf 28 ` — ` "sti_inch" `: STI, inch.
- ` oneOf 29 ` — ` "sti_metric" `: STI, metric.
- ` oneOf 30 ` — ` "camera_filter" `: Camera filter (ISO 1948).
- ` oneOf 31 ` — ` "custom" `: Custom.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ModelThread": {
      "description": "A thread: on which cylinder, its size, and the threaded part of the axis.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis_point": {
          "description": "A point on the axis, which `start` and `end` are measured from.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body it is on.",
          "type": "string"
        },
        "class": {
          "description": "Its tolerance class as written (a Thread's `class`, a tapped hole's `thread_class`), such as\n`6g` or `2B`. Left out when none was given.",
          "type": [
            "string",
            "null"
          ]
        },
        "designation": {
          "description": "Its size and any tolerance class, such as `M6x1`, `M8-6g` or `1/4-20 UNC-2A`.",
          "type": "string"
        },
        "end": {
          "description": "Where it ends (mm).",
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The id of the thread feature.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hand": {
          "$ref": "#/$defs/ThreadHand",
          "description": "Which way it turns."
        },
        "internal": {
          "description": "Whether it is cut into a hole rather than on a shaft.",
          "type": "boolean"
        },
        "major_diameter": {
          "description": "Its major diameter (mm).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "description": "Its pitch (mm).",
          "format": "double",
          "type": "number"
        },
        "radius": {
          "description": "The radius of the cylindrical face it is on (mm).",
          "format": "double",
          "type": "number"
        },
        "series": {
          "$ref": "#/$defs/ThreadSeries",
          "description": "Its series in the thread catalogue, by its key."
        },
        "start": {
          "description": "Where the threaded part starts along the axis from `axis_point` (mm).",
          "format": "double",
          "type": "number"
        },
        "starts": {
          "description": "How many starts it has.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "feature",
        "body",
        "designation",
        "major_diameter",
        "radius",
        "pitch",
        "internal",
        "series",
        "hand",
        "starts",
        "axis_point",
        "axis",
        "start",
        "end"
      ],
      "type": "object"
    },
    "ThreadHand": {
      "description": "Which way a thread turns.",
      "oneOf": [
        {
          "enum": [
            "right",
            "left"
          ],
          "type": "string"
        },
        {
          "const": "both",
          "description": "A right- and a left-handed groove crossing on one face (a reversing screw).",
          "type": "string"
        }
      ]
    },
    "ThreadSeries": {
      "description": "A series of the thread catalogue, by its key: the items of the thread service's catalogue, in its order, each under the catalogue's name for it; the last, custom, a thread off the standards' lists, made from its designation (`Custom 10x1.5x60` for a 60 degree V, `Custom Tr20x2.5`).",
      "oneOf": [
        {
          "const": "iso_metric_coarse",
          "description": "ISO metric coarse (M).",
          "type": "string"
        },
        {
          "const": "iso_metric_fine",
          "description": "ISO metric fine (M).",
          "type": "string"
        },
        {
          "const": "mj",
          "description": "MJ.",
          "type": "string"
        },
        {
          "const": "unc",
          "description": "UNC.",
          "type": "string"
        },
        {
          "const": "unf",
          "description": "UNF.",
          "type": "string"
        },
        {
          "const": "unef",
          "description": "UNEF.",
          "type": "string"
        },
        {
          "const": "un_constant_pitch",
          "description": "UN constant pitch.",
          "type": "string"
        },
        {
          "const": "uns",
          "description": "UNS special sizes.",
          "type": "string"
        },
        {
          "const": "unj",
          "description": "UNJ.",
          "type": "string"
        },
        {
          "const": "npt",
          "description": "NPT.",
          "type": "string"
        },
        {
          "const": "nptf",
          "description": "NPTF.",
          "type": "string"
        },
        {
          "const": "npsm",
          "description": "NPSM.",
          "type": "string"
        },
        {
          "const": "npsl",
          "description": "NPSL.",
          "type": "string"
        },
        {
          "const": "npsh",
          "description": "NPSH.",
          "type": "string"
        },
        {
          "const": "bspp_g",
          "description": "BSPP (G).",
          "type": "string"
        },
        {
          "const": "bspt_r",
          "description": "BSPT (R, Rp, Rc).",
          "type": "string"
        },
        {
          "const": "pg",
          "description": "Pg.",
          "type": "string"
        },
        {
          "const": "acme",
          "description": "Acme.",
          "type": "string"
        },
        {
          "const": "stub_acme",
          "description": "Stub Acme.",
          "type": "string"
        },
        {
          "const": "trapezoidal",
          "description": "Trapezoidal (Tr).",
          "type": "string"
        },
        {
          "const": "square",
          "description": "Square.",
          "type": "string"
        },
        {
          "const": "buttress_metric",
          "description": "Buttress, metric (DIN 513).",
          "type": "string"
        },
        {
          "const": "buttress_inch",
          "description": "Buttress, inch (ANSI B1.9).",
          "type": "string"
        },
        {
          "const": "whitworth_bsw",
          "description": "Whitworth BSW.",
          "type": "string"
        },
        {
          "const": "whitworth_bsf",
          "description": "Whitworth BSF.",
          "type": "string"
        },
        {
          "const": "ba",
          "description": "BA.",
          "type": "string"
        },
        {
          "const": "knuckle",
          "description": "Knuckle (Rd, DIN 405).",
          "type": "string"
        },
        {
          "const": "sti_inch",
          "description": "STI, inch.",
          "type": "string"
        },
        {
          "const": "sti_metric",
          "description": "STI, metric.",
          "type": "string"
        },
        {
          "const": "camera_filter",
          "description": "Camera filter (ISO 1948).",
          "type": "string"
        },
        {
          "const": "custom",
          "description": "Custom.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `solid.thread` returns.",
  "properties": {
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
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thread": {
      "anyOf": [
        {
          "$ref": "#/$defs/ModelThread"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cosmetic thread on the first face, if any, or `null` for a modelled thread (which is the\nbody's groove, not an annotation). `model.threads` lists both kinds."
    },
    "threads": {
      "description": "With `faces`: each face's cosmetic thread, in the order given (empty for a modelled thread).\nLeft out with `face`.",
      "items": {
        "$ref": "#/$defs/ModelThread"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "warning": {
      "description": "A warning from the evaluation, such as a groove that could not be run down to a shoulder.\nLeft out when there is none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "thread"
  ],
  "title": "ThreadFeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] on a cylindrical face OR faces: [{body, point:[x,y,z]}, ...] (1 to 1024 selected faces of the same component in one Thread feature; every plural face requires its body identity; exact world body names or unambiguous definition names; do not combine with face); single_face_selection?: bool (default false; true requires exactly one entry in faces and keeps single-face replacement when editing); shared options apply to every face, automatic size fits each independently; cosmetic replies include threads for faces and retain thread as the first; series?: the thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it ("UNC", "Whitworth BSW", "Stub Acme", "Custom"); without a designation the face is sized from the series' catalogue sizes (custom lists none: it needs its designation); with one the designation must name a thread of that series (default: the series the designation names, else iso_metric_coarse); class?: the thread's tolerance class: one the thread service gives the thread on the face's side (a shaft's 6g or 2A, a hole's 6H or 2B); a modelled thread is made at the middle of its tolerances, a cosmetic one carries it for drawings; a class the designation writes after the size ("1/4-20 UNC-2A", "M8x1-6g") is its class too, and the two must agree; a side whose standard gives it one tolerance with no class letter takes it as internal or external (a G or Rp hole: internal), none for a taper thread; a thread the service gives no class takes none; needs designation; designation?: the size, as the thread service reads it, of any series, kept as given: metric "M8", "M8x1", a custom "M7x0.9", "M16xPh3P1.5" (lead 3, pitch 1.5), "M8x1-LH" (left-handed); Unified "1/4-20 UNC", "1/4-20 UNC-2A" (with its class), "#10-32 UNF", "0.390-27 UNS"; Whitworth "1/4 BSW" or "1/4-20 BSW", "7/32 BSF", "2BA"; pipe "G 1/2", "R 1/2" (external taper), "Rc 1/2" (internal taper), "Rp 1/2" (internal parallel), "1/2-14 NPT", "Pg 9"; power "Tr20x4", "Tr40x14(P7)", "1/2-10 ACME", "1/2-10 Stub ACME", "S20x4", "2.5-8 BUTT"; the knuckle thread "Rd 40 x 1/6" (cosmetic only: its round form is no polygon to cut); a custom thread off the standards' lists, series custom, "Custom <d>x<P>x<angle>" in mm and degrees for a V (a symmetric V, ISO 68-1's construction at 20 to 90 degrees), or "Custom <symbol><d>x<P>" in mm for Tr (30 degrees, ISO 2904), Acme (29 degrees, ASME B1.5), S (3/30 degree buttress, DIN 513), Butt (7/45 degree buttress) or Square, in any case ("Custom 10x1.5x60", "Custom Tr20x2.5", "Custom Acme25.4x5.08"), no class, its hand and starts this command's — a taper thread starts at a free end (the pipe end or the hole mouth) with its standard diameter there, and an external one runs its standard length unless `length` or `up_to` says otherwise (default: the size of the series that fits the face, from its catalogue sizes: a shaft the size whose major diameter is nearest, a hole the size whose major diameter it is (a 12 mm hole is M12) or else the size whose drill is nearest; a face past the series' largest size takes the sizes its family lists beyond it at their coarsest pitch, ISO 261's for ISO metric (a 100 mm shaft is M100x6, a 150 mm one M150x8, up to M300); a face past every size is refused); hand?: right|left|both (default right; both: a right- and a left-handed groove crossing); old_auto_size?: bool (an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter: a 12 mm hole is M14; set on those threads, keeps them as they were when edited); steep_flank?: start|end (buttress threads only: the series buttress_metric and buttress_inch, and a custom S or Butt profile; default end: the steep flank of the screw's teeth faces the thread's end, the way its axis points); starts?: 1..8 (lead = starts x pitch: that many grooves, each a turn's starts-th further round; a designation that gives the lead gives the starts); ease_out?: expr|standard|short (modelled threads: the inner end, away from where the thread starts, fades out over this length (shorter than a turn too), its section moving out of the material as it turns; standard 2.5 P, short 1.25 P per ISO 3508; it lies past the full-form length, up to a shoulder's clearance; at a free end, inside the face; without it the groove stops square there, ending in its own profile; the start never fades: it runs off its free end, plain or chamfered (`tip`)); tip?: none|start|end|both (any thread, cosmetic or modelled: start or end chamfers only the start or far end respectively, which must be free. Both chamfers each free end the thread reaches; on a shaft ISO 4753's chamfered end, the last teeth tapering into the cone, in a hole a countersunk entry; chamfer_angle?: angle expr to the axis, default 45 deg; chamfer_depth?: expr, radial, on a shaft from the major diameter, in a hole from the minor; default for a metric shaft down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows, for every other thread as far past its root in proportion to its depth (1.226869 / 1.082532 of it)); extent?: full|length|up_to (default: length when `length` is given, up_to when `up_to` is, else full: the whole face); length?: expr (from where the thread starts: the end it starts at, or `offset` in from it); offset?: length expr (default 0: how far in from the end it starts at (`from`) the thread starts, leaving that much of the face plain, a lead-in on a bolt or a plain stretch below a hole's mouth; `length` and `up_to` are measured from there, a length past the face's far end stops there, and the runout stays at the inner end; 0 or more and shorter than the face; not with `tip: start`, whose chamfer needs a free end, and not on a taper pipe thread, whose standard diameter is set at the pipe's end or the hole's mouth); up_to?: [x,y,z] (a point, such as on a shoulder face: the thread runs to its place along the axis) | plane name or {origin, normal} (to where the plane crosses the axis); from?: [x,y,z] near the end of the face the thread starts at (default: the face's only free end, the one with no material past it; else the end the `face` point lies within a third of the face of; a pick in the middle of a face whose ends are alike is refused); modeled?: bool (default false; the face is first set to the thread's own size, a shaft's to its major diameter and a hole's to its minor, the middle of the class's limits with a class, else the basic size (a taper thread's shaft thinner than its pipe, its major diameter, is set to the pipe and its hole wider than its tap drill to the drill, so its crests follow its taper; a thicker pipe or a narrower hole stays as it is), and the thread service's groove of the series, at the middle of the class with one, is cut there; a knuckle thread is refused: its round form is no polygon); to_bottom?: bool (modelled internal threads, default false: at a blind hole's bottom the groove runs down to the bottom, its last turn trimmed at the bottom's plane, rather than stopping clear of it, as a printed part wants; a square end only, not with `ease_out`; a bottom that rises back along the hole, or one the kernel can't check, keeps the stop clear of it and the reply's warning says so); clearance?: length expr (modelled threads, default 0: the whole thread profile moves this far away from the material, radially, so a printed bolt and nut fit: a hole's thread grows by it, a shaft's shrinks by it, pitch and flanks unchanged; 0.1 to 0.2 mm suits most FDM printers; less than the thread's depth; not on a taper pipe thread); continuous_flanks?: bool (default true; false keeps the historical half-turn faces and groove-before-chamfer construction); start_on_face?: bool (default true: a modelled groove on the side of a Cylinder or of an extruded sketch circle starts on the frame that cylinder was built on, round the axis on its y axis and along it at the end its axis starts from, so it turns with the part; any other face, such as an imported one, keeps the start on the world axes; false keeps the start older designs have, on the world axes); cone_tip?: bool (default true: chamfered ends are cut as a Chamfer of the threaded rim cuts them; false keeps the ring older designs cut them with, and their faces). Cosmetic: the model is unchanged, model.threads lists it. Modeled: cuts the thread profile into the body: past a free end the groove runs out a pitch into the air (or through a chamfer); at a shoulder, a head or a blind hole's bottom it stops with its section clear of it, never cutting into it; the face is set to the thread's size with the kernel's face move, so what opens in it (a cross hole, a slot) stays open: a 6.2 mm shaft threaded M6 is an M6 shaft, a 12 mm hole threaded M12 is narrowed to M12's minor diameter; a face that can't be set to it is refused, saying why
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "thread",
  "id": "solid.thread",
  "label": "Thread",
  "panel": "CREATE",
  "params": "face: [x,y,z] on a cylindrical face OR faces: [{body, point:[x,y,z]}, ...] (1 to 1024 selected faces of the same component in one Thread feature; every plural face requires its body identity; exact world body names or unambiguous definition names; do not combine with face); single_face_selection?: bool (default false; true requires exactly one entry in faces and keeps single-face replacement when editing); shared options apply to every face, automatic size fits each independently; cosmetic replies include threads for faces and retain thread as the first; series?: the thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (\"UNC\", \"Whitworth BSW\", \"Stub Acme\", \"Custom\"); without a designation the face is sized from the series' catalogue sizes (custom lists none: it needs its designation); with one the designation must name a thread of that series (default: the series the designation names, else iso_metric_coarse); class?: the thread's tolerance class: one the thread service gives the thread on the face's side (a shaft's 6g or 2A, a hole's 6H or 2B); a modelled thread is made at the middle of its tolerances, a cosmetic one carries it for drawings; a class the designation writes after the size (\"1/4-20 UNC-2A\", \"M8x1-6g\") is its class too, and the two must agree; a side whose standard gives it one tolerance with no class letter takes it as internal or external (a G or Rp hole: internal), none for a taper thread; a thread the service gives no class takes none; needs designation; designation?: the size, as the thread service reads it, of any series, kept as given: metric \"M8\", \"M8x1\", a custom \"M7x0.9\", \"M16xPh3P1.5\" (lead 3, pitch 1.5), \"M8x1-LH\" (left-handed); Unified \"1/4-20 UNC\", \"1/4-20 UNC-2A\" (with its class), \"#10-32 UNF\", \"0.390-27 UNS\"; Whitworth \"1/4 BSW\" or \"1/4-20 BSW\", \"7/32 BSF\", \"2BA\"; pipe \"G 1/2\", \"R 1/2\" (external taper), \"Rc 1/2\" (internal taper), \"Rp 1/2\" (internal parallel), \"1/2-14 NPT\", \"Pg 9\"; power \"Tr20x4\", \"Tr40x14(P7)\", \"1/2-10 ACME\", \"1/2-10 Stub ACME\", \"S20x4\", \"2.5-8 BUTT\"; the knuckle thread \"Rd 40 x 1/6\" (cosmetic only: its round form is no polygon to cut); a custom thread off the standards' lists, series custom, \"Custom <d>x<P>x<angle>\" in mm and degrees for a V (a symmetric V, ISO 68-1's construction at 20 to 90 degrees), or \"Custom <symbol><d>x<P>\" in mm for Tr (30 degrees, ISO 2904), Acme (29 degrees, ASME B1.5), S (3/30 degree buttress, DIN 513), Butt (7/45 degree buttress) or Square, in any case (\"Custom 10x1.5x60\", \"Custom Tr20x2.5\", \"Custom Acme25.4x5.08\"), no class, its hand and starts this command's — a taper thread starts at a free end (the pipe end or the hole mouth) with its standard diameter there, and an external one runs its standard length unless `length` or `up_to` says otherwise (default: the size of the series that fits the face, from its catalogue sizes: a shaft the size whose major diameter is nearest, a hole the size whose major diameter it is (a 12 mm hole is M12) or else the size whose drill is nearest; a face past the series' largest size takes the sizes its family lists beyond it at their coarsest pitch, ISO 261's for ISO metric (a 100 mm shaft is M100x6, a 150 mm one M150x8, up to M300); a face past every size is refused); hand?: right|left|both (default right; both: a right- and a left-handed groove crossing); old_auto_size?: bool (an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter: a 12 mm hole is M14; set on those threads, keeps them as they were when edited); steep_flank?: start|end (buttress threads only: the series buttress_metric and buttress_inch, and a custom S or Butt profile; default end: the steep flank of the screw's teeth faces the thread's end, the way its axis points); starts?: 1..8 (lead = starts x pitch: that many grooves, each a turn's starts-th further round; a designation that gives the lead gives the starts); ease_out?: expr|standard|short (modelled threads: the inner end, away from where the thread starts, fades out over this length (shorter than a turn too), its section moving out of the material as it turns; standard 2.5 P, short 1.25 P per ISO 3508; it lies past the full-form length, up to a shoulder's clearance; at a free end, inside the face; without it the groove stops square there, ending in its own profile; the start never fades: it runs off its free end, plain or chamfered (`tip`)); tip?: none|start|end|both (any thread, cosmetic or modelled: start or end chamfers only the start or far end respectively, which must be free. Both chamfers each free end the thread reaches; on a shaft ISO 4753's chamfered end, the last teeth tapering into the cone, in a hole a countersunk entry; chamfer_angle?: angle expr to the axis, default 45 deg; chamfer_depth?: expr, radial, on a shaft from the major diameter, in a hole from the minor; default for a metric shaft down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows, for every other thread as far past its root in proportion to its depth (1.226869 / 1.082532 of it)); extent?: full|length|up_to (default: length when `length` is given, up_to when `up_to` is, else full: the whole face); length?: expr (from where the thread starts: the end it starts at, or `offset` in from it); offset?: length expr (default 0: how far in from the end it starts at (`from`) the thread starts, leaving that much of the face plain, a lead-in on a bolt or a plain stretch below a hole's mouth; `length` and `up_to` are measured from there, a length past the face's far end stops there, and the runout stays at the inner end; 0 or more and shorter than the face; not with `tip: start`, whose chamfer needs a free end, and not on a taper pipe thread, whose standard diameter is set at the pipe's end or the hole's mouth); up_to?: [x,y,z] (a point, such as on a shoulder face: the thread runs to its place along the axis) | plane name or {origin, normal} (to where the plane crosses the axis); from?: [x,y,z] near the end of the face the thread starts at (default: the face's only free end, the one with no material past it; else the end the `face` point lies within a third of the face of; a pick in the middle of a face whose ends are alike is refused); modeled?: bool (default false; the face is first set to the thread's own size, a shaft's to its major diameter and a hole's to its minor, the middle of the class's limits with a class, else the basic size (a taper thread's shaft thinner than its pipe, its major diameter, is set to the pipe and its hole wider than its tap drill to the drill, so its crests follow its taper; a thicker pipe or a narrower hole stays as it is), and the thread service's groove of the series, at the middle of the class with one, is cut there; a knuckle thread is refused: its round form is no polygon); to_bottom?: bool (modelled internal threads, default false: at a blind hole's bottom the groove runs down to the bottom, its last turn trimmed at the bottom's plane, rather than stopping clear of it, as a printed part wants; a square end only, not with `ease_out`; a bottom that rises back along the hole, or one the kernel can't check, keeps the stop clear of it and the reply's warning says so); clearance?: length expr (modelled threads, default 0: the whole thread profile moves this far away from the material, radially, so a printed bolt and nut fit: a hole's thread grows by it, a shaft's shrinks by it, pitch and flanks unchanged; 0.1 to 0.2 mm suits most FDM printers; less than the thread's depth; not on a taper pipe thread); continuous_flanks?: bool (default true; false keeps the historical half-turn faces and groove-before-chamfer construction); start_on_face?: bool (default true: a modelled groove on the side of a Cylinder or of an extruded sketch circle starts on the frame that cylinder was built on, round the axis on its y axis and along it at the end its axis starts from, so it turns with the part; any other face, such as an imported one, keeps the start on the world axes; false keeps the start older designs have, on the world axes); cone_tip?: bool (default true: chamfered ends are cut as a Chamfer of the threaded rim cuts them; false keeps the ring older designs cut them with, and their faces). Cosmetic: the model is unchanged, model.threads lists it. Modeled: cuts the thread profile into the body: past a free end the groove runs out a pitch into the air (or through a chamfer); at a shoulder, a head or a blind hole's bottom it stops with its section clear of it, never cutting into it; the face is set to the thread's size with the kernel's face move, so what opens in it (a cross hole, a slot) stays open: a 6.2 mm shaft threaded M6 is an M6 shaft, a 12 mm hole threaded M12 is narrowed to M12's minor diameter; a face that can't be set to it is refused, saying why",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Thread",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: introduced, output: introduced |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
