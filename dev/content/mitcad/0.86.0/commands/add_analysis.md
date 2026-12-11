{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_analysis",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_analysis.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_analysis.json)

Commands \> Analyses

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_analysis.json)

## Native command JSON Schema

Adds a section, print, draft, point cloud deviation, minimum radius, minimum distance, zebra, curvature, isocurve, environment, accessibility or thickness analysis, a curvature comb or a symmetry check, shown (the others hidden), or an interference check, which is never shown (the others left as they are); no geometry changes. Result: name. Its reference: model\_reference \{"command": "add\_analysis"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_analysis" ` | Yes |  |  |
| ` def ` | ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` | Yes | What the analysis is, by its type: section, print, draft, point\_cloud\_deviation, min\_radius, minimum\_distance, zebra, curvature, isocurve, environment, accessibility, interference, thickness, curvature\_comb or symmetry |  |
| ` name ` | ` string ` | No | Its name; the next free Section\<n\>, Print\<n\>, Draft\<n\>, Deviation\<n\>, MinRadius\<n\>, MinDistance\<n\>, Zebra\<n\>, Curvature\<n\>, Isocurves\<n\>, Environment\<n\>, Accessibility\<n\>, Interference\<n\>, Thickness\<n\>, CurvatureComb\<n\> or Symmetry\<n\> when left out |  |


### Structure: ` def `

- ` oneOf 1 ` — ` object `: The bodies cut at a plane: the side the section's normal points to is cut away
    - ` angle ` — ` number `: How far the plane is turned about axis before the offset, radians, right-handed; default: ` 0 `
    - ` axis ` — ` string \| object `: The line the plane turns about (a straight edge, a sketch line, a construction or origin axis); needed for an angle unless the plane is a face or an edge with an axis of its own: an origin datum ("xy", "xz", "yz", "x", "y", "z"), a construction feature "F5", or an object such as \{"body", "face"\}, \{"body", "edge"\} or \{"sketch", "curve"\} (model\_reference \{"section": "Geometric references"\})
    - ` axis_occurrence ` — ` string `: The axis' occurrence, a path from the root
    - ` flip ` — ` boolean `: The other side is cut away; default: ` false `
    - ` occurrence ` — ` string `: The plane's occurrence, a path from the root (O1/O4)
    - ` offset ` — ` number `: How far the section is from the plane along its normal, mm; default: ` 0 `
    - ` plane ` — ` string \| object ` (required in this object): The plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum ("xy", "xz", "yz", "x", "y", "z"), a construction feature "F5", or an object such as \{"body", "face"\}, \{"body", "edge"\} or \{"sketch", "curve"\} (model\_reference \{"section": "Geometric references"\})
    - ` type ` — ` "section" ` (required in this object)
- ` oneOf 2 ` — ` object `: Where bodies will print badly and what they will take, printed with the bed face down (or along -Z without one)
    - ` bed_face ` — ` object `: A planar face of one of the bodies on the bed, \{"body", "face"\}; it only sets the direction
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` estimate ` — ` object `: The print estimate
        - ` enabled ` — ` boolean `: The estimate is made; default: ` true `
        - ` filament_diameter ` — ` number `: mm (default 1.75); exclusiveMinimum: ` 0 `
        - ` infill ` — ` number `: A fraction; default: ` 0.15 `; minimum: ` 0 `; maximum: ` 1 `
        - ` layer_height ` — ` number `: mm (default 0.2); exclusiveMinimum: ` 0 `
        - ` line_width ` — ` number `: mm (default 0.4); exclusiveMinimum: ` 0 `
        - ` material ` — ` string \| null `: A material by its id (pla) or name; null: each body's own, else PLA
        - ` price_per_kg ` — ` number \| null `: Null: no cost
        - ` top_bottom_layers ` — ` integer `: default: ` 4 `; minimum: ` 0 `
        - ` walls ` — ` integer `: default: ` 2 `; minimum: ` 0 `
    - ` min_gap ` — ` object `: Narrow gaps between the bodies
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
        - ` gap ` — ` number \| null `: Pairs of the bodies closer than this, mm, which fuse when printed in place; null: the parameter print\_in\_place\_gap, else 0.3
    - ` overhang ` — ` object `: Overhangs
        - ` angle ` — ` number `: Faces steeper than this from the vertical, degrees; default: ` 45 `; minimum: ` 0 `; maximum: ` 90 `
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
    - ` thin_wall ` — ` object `: Thin walls
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
        - ` minimum ` — ` number `: Walls thinner than this, mm (default 0.8); exclusiveMinimum: ` 0 `
    - ` type ` — ` "print" ` (required in this object)
- ` oneOf 3 ` — ` object `: The bodies' faces by their draft from a pull direction: enough draft towards the pull, too little either way, enough the other way (the other mold half)
    - ` angle ` — ` number `: The least draft a face needs, degrees; default: ` 1 `; minimum: ` 0 `; exclusiveMaximum: ` 90 `
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` flip ` — ` boolean `: The pull direction reversed; default: ` false `
    - ` occurrence ` — ` string `: The pull reference's occurrence, a path from the root (O1/O4)
    - ` pull ` — ` string \| object \| null `: The pull direction: a plane's normal (an origin or construction plane, a planar face) or a line's direction (an origin or construction axis, a straight edge, a sketch line); null: the design's +Z (model\_reference \{"section": "Geometric references"\})
    - ` type ` — ` "draft" ` (required in this object)
- ` oneOf 4 ` — ` object `: A point cloud's points by their distance from a body's faces, signed for a closed solid (negative inside the material); the statistics come from the point\_cloud\_deviation query
    - ` body ` — ` string ` (required in this object): The body (uid, F2.b0)
    - ` cloud ` — ` string ` (required in this object): The point cloud, by its name (point\_clouds query)
    - ` faces ` — ` array ` of (` string `): Measured from these faces only (F2:top); every face when left out
        - ` Array item ` — ` string `
    - ` limit ` — ` number `: The colour scale runs from minus this to this, mm; left out: the largest distance; exclusiveMinimum: ` 0 `
    - ` max_samples ` — ` integer `: At most this many points are measured: every n-th of a larger cloud; default: ` 100000 `; minimum: ` 1 `; maximum: ` 2000000 `
    - ` signed ` — ` boolean \| null `: true asks for the sign (refused for an open body), false measures without it; left out: signed for a closed solid
    - ` tolerance ` — ` number `: A point at most this far from the faces is within tolerance, mm (default 0.1); exclusiveMinimum: ` 0 `
    - ` type ` — ` "point_cloud_deviation" ` (required in this object)
- ` oneOf 5 ` — ` object `: The smallest radius of curvature of the faces (one over the largest principal curvature) and where it is, and with a limit the faces under it; the numbers come from the min\_radius\_analysis query
    - ` bodies ` — ` array ` of (` string `): Bodies whose every face is analysed (uids, F2.b0)
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` object `): Faces analysed besides the bodies' (\{"body": "F2.b0", "face": "F2:side0"\}); a body or a face is needed
        - ` Array item ` — ` object `
    - ` limit ` — ` number `: Faces whose smallest radius is under this are marked, mm; left out: none; exclusiveMinimum: ` 0 `
    - ` type ` — ` "min_radius" ` (required in this object)
- ` oneOf 6 ` — ` object `: The smallest distance between two selections, measured again whenever the model changes; with a clearance, whether they come closer than it (the minimum\_distance query gives the distance and the closest points)
    - ` clearance ` — ` number `: Closer than this, mm, the pair is marked; left out: no clearance checked; exclusiveMinimum: ` 0 `
    - ` first ` — ` array ` of (` object `) (required in this object): The first selection's picks; minItems: ` 1 `
        - ` Array item ` — ` object `: A body (\{"body"\}), a face, edge or vertex of it (\{"body", "face"\}), or a component as placed (\{"occurrence"\} alone: every body in it); a body's occurrence when its component is placed more than once
            - ` body ` — ` string `: The body (uid, F2.b0)
            - ` edge ` — ` string `: An edge of the body
            - ` face ` — ` string `: A face of the body (F2:top)
            - ` occurrence ` — ` string `: The occurrence, a path from the root (O1/O4): the body's, or alone a component's
            - ` vertex ` — ` string `: A vertex of the body
    - ` second ` — ` array ` of (` object `) (required in this object): The second selection's picks; minItems: ` 1 `
        - ` Array item ` — ` object `: A body (\{"body"\}), a face, edge or vertex of it (\{"body", "face"\}), or a component as placed (\{"occurrence"\} alone: every body in it); a body's occurrence when its component is placed more than once
            - ` body ` — ` string `: The body (uid, F2.b0)
            - ` edge ` — ` string `: An edge of the body
            - ` face ` — ` string `: A face of the body (F2:top)
            - ` occurrence ` — ` string `: The occurrence, a path from the root (O1/O4): the body's, or alone a component's
            - ` vertex ` — ` string `: A vertex of the body
    - ` type ` — ` "minimum_distance" ` (required in this object)
- ` oneOf 7 ` — ` object `: Zebra: stripes of equal light from a direction over the faces; they jump where faces meet at an angle, kink where faces are only tangent and run on smoothly where faces are curvature continuous
    - ` bodies ` — ` array ` of (` string `): Bodies analysed whole (uids, F2.b0)
        - ` Array item ` — ` string `
    - ` direction ` — ` string \| object \| null `: Where the stripes come from: a plane's normal or a line's direction, as a draft analysis' pull; null: the design's +Z
    - ` faces ` — ` array ` of (` object `): Faces of other bodies, each \{"body": "F2.b0", "face": "F2:top"\}; a body or a face is needed
        - ` Array item ` — ` object `
    - ` occurrence ` — ` string `: The direction reference's occurrence, a path from the root (O1/O4)
    - ` stripes ` — ` integer `: Stripes over the half turn from the direction to its reverse (their density); default: ` 12 `; minimum: ` 2 `; maximum: ` 200 `
    - ` type ` — ` "zebra" ` (required in this object)
    - ` width ` — ` number `: The dark share of each stripe; default: ` 0.5 `; exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1 `
- ` oneOf 8 ` — ` object `: Curvature Map: the faces colored by their curvature, positive where a face bulges outwards, negative where it is hollow
    - ` bodies ` — ` array ` of (` string `): Bodies analysed whole (uids, F2.b0)
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` object `): Faces of other bodies, each \{"body": "F2.b0", "face": "F2:top"\}; a body or a face is needed
        - ` Array item ` — ` object `
    - ` kind ` — ` enum `: Gaussian (1/mm^2), mean, largest or smallest principal curvature (1/mm); default: ` "gaussian" `; enum: ` ["gaussian", "mean", "maximum", "minimum"] `
    - ` limit ` — ` number `: The colors' full strength at this value either way, in the kind's unit; left out: the largest magnitude found; exclusiveMinimum: ` 0 `
    - ` type ` — ` "curvature" ` (required in this object)
- ` oneOf 9 ` — ` object `: Isocurve Analysis: the faces' u and v iso curves, optionally colored by the surface's curvature along them
    - ` bodies ` — ` array ` of (` string `): Bodies analysed whole (uids, F2.b0)
        - ` Array item ` — ` string `
    - ` count ` — ` integer `: Curves of each parameter per face (their density); default: ` 10 `; minimum: ` 1 `; maximum: ` 100 `
    - ` curvature ` — ` boolean `: Each curve colored by the normal curvature along it; default: ` false `
    - ` faces ` — ` array ` of (` object `): Faces of other bodies, each \{"body": "F2.b0", "face": "F2:top"\}; a body or a face is needed
        - ` Array item ` — ` object `
    - ` limit ` — ` number `: With curvature: the colors' full strength at this curvature either way, 1/mm; left out: the largest magnitude found; exclusiveMinimum: ` 0 `
    - ` type ` — ` "isocurve" ` (required in this object)
- ` oneOf 10 ` — ` object `: Environment Map: a picture of surroundings reflected in the faces as the view turns, to judge their smoothness
    - ` bodies ` — ` array ` of (` string `): Bodies analysed whole (uids, F2.b0)
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` object `): Faces of other bodies, each \{"body": "F2.b0", "face": "F2:top"\}; a body or a face is needed
        - ` Array item ` — ` object `
    - ` image ` — ` string `: The picture's file; left out: the application's own studio picture
    - ` type ` — ` "environment" ` (required in this object)
- ` oneOf 11 ` — ` object `: The bodies' faces by whether a tool reaches them from a direction or a plane with the rest of the design in the way: accessible, partly accessible or not accessible (the accessibility\_analysis query gives the areas and the faces)
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies whose faces are analysed (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` direction ` — ` string \| object \| null `: The direction method's direction towards the tool: a plane's normal or a line's direction, as a draft analysis' pull; null: the design's +Z
    - ` flip ` — ` boolean `: The direction reversed (the direction method only); default: ` false `
    - ` method ` — ` enum `: direction: from far away along a direction; plane: square to a plane, from either side, as far as the plane; default: ` "direction" `; enum: ` ["direction", "plane"] `
    - ` obstacles ` — ` array ` of (` object `): The bodies and components in the way besides the analysed bodies; left out: every shown body
        - ` Array item ` — ` object `: A body (\{"body"\}: its every placement; with "occurrence": the one it places) or a component (\{"occurrence"\} alone: every body it places)
            - ` body ` — ` string `: The body (uid, F2.b0)
            - ` occurrence ` — ` string `: The occurrence, a path from the root (O1/O4): the body's, or alone a component's
    - ` occurrence ` — ` string `: The direction's or the plane's occurrence, a path from the root (O1/O4)
    - ` plane ` — ` string \| object `: The plane method's plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum ("xy", "xz", "yz", "x", "y", "z"), a construction feature "F5", or an object such as \{"body", "face"\}, \{"body", "edge"\} or \{"sketch", "curve"\} (model\_reference \{"section": "Geometric references"\})
    - ` tool_radius ` — ` number `: The tool's radius, mm: a ball of it must reach the face; 0: a ray; default: ` 0 `; minimum: ` 0 `
    - ` type ` — ` "accessibility" ` (required in this object)
- ` oneOf 12 ` — ` object `: An interference check: the pairs of bodies that overlap and the volume of each overlap, run again on the same bodies whenever it is opened (the interference query with its name gives them); never shown in the view
    - ` bodies ` — ` array ` of (` string ` \| ` object `): The bodies checked against each other, each once in each place; left out or empty: every body at the timeline marker when it runs, also those added later, each where the design places it (once per shown occurrence)
        - ` Array item ` — ` string ` \| ` object `
            - ` oneOf 1 ` — ` string `: A body uid (F2.b0), in its component's coordinates
            - ` oneOf 2 ` — ` object `: An occurrence's body where that occurrence places it in the design
                - Further nesting: see exact JSON Schema.
    - ` type ` — ` "interference" ` (required in this object)
- ` oneOf 13 ` — ` object `: Thickness Analysis: every face of the bodies colored by the wall thickness behind it (a ray along the inward normal to where it leaves the material), walls under the minimum and over the maximum marked; the numbers come from the thickness\_analysis query
    - ` bodies ` — ` array ` of (` string `) (required in this object): Bodies whose every face is analysed (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` maximum ` — ` number `: Walls thicker than this are marked, mm; left out: the Plastic Rules' max\_thickness (with rules), else none; exclusiveMinimum: ` 0 `
    - ` minimum ` — ` number `: Walls thinner than this are marked, mm; left out: the Plastic Rules' min\_thickness (with rules), else 0.8; exclusiveMinimum: ` 0 `
    - ` rules ` — ` boolean `: Limits left out are the design's Plastic Rules'; default: ` true `
    - ` scale ` — ` enum `: The color scale from the thinnest wall found to the thickest, or from the minimum to the maximum; default: ` "found" `; enum: ` ["found", "limits"] `
    - ` type ` — ` "thickness" ` (required in this object)
- ` oneOf 14 ` — ` object `: Curvature Comb: the curvature combs of sketch curves (of 2D and 3D sketches) and edges, each curve's tightest bend marked and with a limit the portions whose radius is under it; the numbers come from the curvature\_comb query with the same curves, teeth, size and limit
    - ` curves ` — ` array ` of (` object `) (required in this object): The combed curves; minItems: ` 1 `
        - ` Array item ` — ` object `: A sketch curve \{"sketch": "F1", "curve": "c3"\} or an edge \{"body": "F2.b0", "edge": "E\{...\}"\}, with "occurrence" (O1/O4) when its component is placed more than once
    - ` limit ` — ` number `: The portions whose radius is under this are marked, mm; left out: none; exclusiveMinimum: ` 0 `
    - ` size ` — ` number `: The longest tooth (Scale): 1 is a quarter of the curves' size; default: ` 1 `; exclusiveMinimum: ` 0 `
    - ` teeth ` — ` integer `: Teeth per curve (Density); default: ` 50 `; minimum: ` 2 `; maximum: ` 1000 `
    - ` type ` — ` "curvature_comb" ` (required in this object)
- ` oneOf 15 ` — ` object `: Symmetry Check: each face of solid bodies symmetric, asymmetric or unique by how its mirror image in a plane lies within the tolerance of the same body's faces; the classes and areas come from the symmetry\_check query with the same fields
    - ` bodies ` — ` array ` of (` string `) (required in this object): The solid bodies checked, each against its own faces (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` mode ` — ` enum `: reference: one origin or construction plane or planar face; faces: the plane between two parallel planar faces; points: the plane square to the line between two points, through its middle; default: ` "reference" `; enum: ` ["reference", "faces", "points"] `
    - ` occurrences ` — ` array ` of (` string \| null `): Each reference's occurrence, a path from the root (O1/O4), or null
        - ` Array item ` — ` string \| null `
    - ` references ` — ` array ` of (` string \| object `) (required in this object): One plane reference (reference), two face references \{"body", "face"\} (faces) or two point references: vertices \{"body", "vertex"\}, construction points "F5" or sketch points \{"sketch", "point"\} (points); minItems: ` 1 `; maxItems: ` 2 `
        - ` Array item ` — ` string \| object `
    - ` tolerance ` — ` number `: The largest distance from a face point's mirror image to the body's faces that still matches, mm; default: ` 0.01 `; minimum: ` 0.0001 `
    - ` type ` — ` "symmetry" ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_analysis",
    "def": {
      "offset": 10,
      "plane": "xz",
      "type": "section"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "overhang": {
        "angle": 50
      },
      "type": "print"
    },
    "name": "Print1"
  },
  {
    "cmd": "add_analysis",
    "def": {
      "angle": 2,
      "bodies": [
        "F2.b0"
      ],
      "pull": "xy",
      "type": "draft"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "limit": 3,
      "type": "min_radius"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "clearance": 2,
      "first": [
        {
          "body": "F2.b0"
        }
      ],
      "second": [
        {
          "occurrence": "O1"
        }
      ],
      "type": "minimum_distance"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "kind": "mean",
      "type": "curvature"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "direction": "xy",
      "tool_radius": 3,
      "type": "accessibility"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0",
        "F4.b0"
      ],
      "type": "interference"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "maximum": 4,
      "minimum": 1.5,
      "scale": "limits",
      "type": "thickness"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "mode": "reference",
      "references": [
        "yz"
      ],
      "tolerance": 0.01,
      "type": "symmetry"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a section, print, draft, point cloud deviation, minimum radius, minimum distance, zebra, curvature, isocurve, environment, accessibility or thickness analysis, a curvature comb or a symmetry check, shown (the others hidden), or an interference check, which is never shown (the others left as they are); no geometry changes. Result: name. Its reference: model_reference {\"command\": \"add_analysis\"}.",
  "examples": [
    {
      "cmd": "add_analysis",
      "def": {
        "offset": 10,
        "plane": "xz",
        "type": "section"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "overhang": {
          "angle": 50
        },
        "type": "print"
      },
      "name": "Print1"
    },
    {
      "cmd": "add_analysis",
      "def": {
        "angle": 2,
        "bodies": [
          "F2.b0"
        ],
        "pull": "xy",
        "type": "draft"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "limit": 3,
        "type": "min_radius"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "clearance": 2,
        "first": [
          {
            "body": "F2.b0"
          }
        ],
        "second": [
          {
            "occurrence": "O1"
          }
        ],
        "type": "minimum_distance"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "kind": "mean",
        "type": "curvature"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "direction": "xy",
        "tool_radius": 3,
        "type": "accessibility"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0",
          "F4.b0"
        ],
        "type": "interference"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "maximum": 4,
        "minimum": 1.5,
        "scale": "limits",
        "type": "thickness"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "mode": "reference",
        "references": [
          "yz"
        ],
        "tolerance": 0.01,
        "type": "symmetry"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_analysis"
    },
    "def": {
      "description": "What the analysis is, by its type: section, print, draft, point_cloud_deviation, min_radius, minimum_distance, zebra, curvature, isocurve, environment, accessibility, interference, thickness, curvature_comb or symmetry",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "The bodies cut at a plane: the side the section's normal points to is cut away",
          "properties": {
            "angle": {
              "default": 0,
              "description": "How far the plane is turned about axis before the offset, radians, right-handed",
              "type": "number"
            },
            "axis": {
              "description": "The line the plane turns about (a straight edge, a sketch line, a construction or origin axis); needed for an angle unless the plane is a face or an edge with an axis of its own: an origin datum (\"xy\", \"xz\", \"yz\", \"x\", \"y\", \"z\"), a construction feature \"F5\", or an object such as {\"body\", \"face\"}, {\"body\", \"edge\"} or {\"sketch\", \"curve\"} (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object"
              ]
            },
            "axis_occurrence": {
              "description": "The axis' occurrence, a path from the root",
              "type": "string"
            },
            "flip": {
              "default": false,
              "description": "The other side is cut away",
              "type": "boolean"
            },
            "occurrence": {
              "description": "The plane's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "offset": {
              "default": 0,
              "description": "How far the section is from the plane along its normal, mm",
              "type": "number"
            },
            "plane": {
              "description": "The plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum (\"xy\", \"xz\", \"yz\", \"x\", \"y\", \"z\"), a construction feature \"F5\", or an object such as {\"body\", \"face\"}, {\"body\", \"edge\"} or {\"sketch\", \"curve\"} (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object"
              ]
            },
            "type": {
              "const": "section"
            }
          },
          "required": [
            "type",
            "plane"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Where bodies will print badly and what they will take, printed with the bed face down (or along -Z without one)",
          "properties": {
            "bed_face": {
              "description": "A planar face of one of the bodies on the bed, {\"body\", \"face\"}; it only sets the direction",
              "type": "object"
            },
            "bodies": {
              "description": "The bodies (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "estimate": {
              "additionalProperties": false,
              "description": "The print estimate",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The estimate is made",
                  "type": "boolean"
                },
                "filament_diameter": {
                  "description": "mm (default 1.75)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "infill": {
                  "default": 0.15,
                  "description": "A fraction",
                  "maximum": 1,
                  "minimum": 0,
                  "type": "number"
                },
                "layer_height": {
                  "description": "mm (default 0.2)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "line_width": {
                  "description": "mm (default 0.4)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "material": {
                  "description": "A material by its id (pla) or name; null: each body's own, else PLA",
                  "type": [
                    "string",
                    "null"
                  ]
                },
                "price_per_kg": {
                  "description": "Null: no cost",
                  "type": [
                    "number",
                    "null"
                  ]
                },
                "top_bottom_layers": {
                  "default": 4,
                  "minimum": 0,
                  "type": "integer"
                },
                "walls": {
                  "default": 2,
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "type": "object"
            },
            "min_gap": {
              "additionalProperties": false,
              "description": "Narrow gaps between the bodies",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                },
                "gap": {
                  "description": "Pairs of the bodies closer than this, mm, which fuse when printed in place; null: the parameter print_in_place_gap, else 0.3",
                  "type": [
                    "number",
                    "null"
                  ]
                }
              },
              "type": "object"
            },
            "overhang": {
              "additionalProperties": false,
              "description": "Overhangs",
              "properties": {
                "angle": {
                  "default": 45,
                  "description": "Faces steeper than this from the vertical, degrees",
                  "maximum": 90,
                  "minimum": 0,
                  "type": "number"
                },
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                }
              },
              "type": "object"
            },
            "thin_wall": {
              "additionalProperties": false,
              "description": "Thin walls",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                },
                "minimum": {
                  "description": "Walls thinner than this, mm (default 0.8)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                }
              },
              "type": "object"
            },
            "type": {
              "const": "print"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The bodies' faces by their draft from a pull direction: enough draft towards the pull, too little either way, enough the other way (the other mold half)",
          "properties": {
            "angle": {
              "default": 1,
              "description": "The least draft a face needs, degrees",
              "exclusiveMaximum": 90,
              "minimum": 0,
              "type": "number"
            },
            "bodies": {
              "description": "The bodies (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "flip": {
              "default": false,
              "description": "The pull direction reversed",
              "type": "boolean"
            },
            "occurrence": {
              "description": "The pull reference's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "pull": {
              "description": "The pull direction: a plane's normal (an origin or construction plane, a planar face) or a line's direction (an origin or construction axis, a straight edge, a sketch line); null: the design's +Z (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object",
                "null"
              ]
            },
            "type": {
              "const": "draft"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A point cloud's points by their distance from a body's faces, signed for a closed solid (negative inside the material); the statistics come from the point_cloud_deviation query",
          "properties": {
            "body": {
              "description": "The body (uid, F2.b0)",
              "type": "string"
            },
            "cloud": {
              "description": "The point cloud, by its name (point_clouds query)",
              "type": "string"
            },
            "faces": {
              "description": "Measured from these faces only (F2:top); every face when left out",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "limit": {
              "description": "The colour scale runs from minus this to this, mm; left out: the largest distance",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "max_samples": {
              "default": 100000,
              "description": "At most this many points are measured: every n-th of a larger cloud",
              "maximum": 2000000,
              "minimum": 1,
              "type": "integer"
            },
            "signed": {
              "description": "true asks for the sign (refused for an open body), false measures without it; left out: signed for a closed solid",
              "type": [
                "boolean",
                "null"
              ]
            },
            "tolerance": {
              "description": "A point at most this far from the faces is within tolerance, mm (default 0.1)",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "type": {
              "const": "point_cloud_deviation"
            }
          },
          "required": [
            "type",
            "cloud",
            "body"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The smallest radius of curvature of the faces (one over the largest principal curvature) and where it is, and with a limit the faces under it; the numbers come from the min_radius_analysis query",
          "properties": {
            "bodies": {
              "description": "Bodies whose every face is analysed (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "faces": {
              "description": "Faces analysed besides the bodies' ({\"body\": \"F2.b0\", \"face\": \"F2:side0\"}); a body or a face is needed",
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "limit": {
              "description": "Faces whose smallest radius is under this are marked, mm; left out: none",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "type": {
              "const": "min_radius"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The smallest distance between two selections, measured again whenever the model changes; with a clearance, whether they come closer than it (the minimum_distance query gives the distance and the closest points)",
          "properties": {
            "clearance": {
              "description": "Closer than this, mm, the pair is marked; left out: no clearance checked",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "first": {
              "description": "The first selection's picks",
              "items": {
                "additionalProperties": false,
                "description": "A body ({\"body\"}), a face, edge or vertex of it ({\"body\", \"face\"}), or a component as placed ({\"occurrence\"} alone: every body in it); a body's occurrence when its component is placed more than once",
                "properties": {
                  "body": {
                    "description": "The body (uid, F2.b0)",
                    "type": "string"
                  },
                  "edge": {
                    "description": "An edge of the body",
                    "type": "string"
                  },
                  "face": {
                    "description": "A face of the body (F2:top)",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence, a path from the root (O1/O4): the body's, or alone a component's",
                    "type": "string"
                  },
                  "vertex": {
                    "description": "A vertex of the body",
                    "type": "string"
                  }
                },
                "type": "object"
              },
              "minItems": 1,
              "type": "array"
            },
            "second": {
              "description": "The second selection's picks",
              "items": {
                "additionalProperties": false,
                "description": "A body ({\"body\"}), a face, edge or vertex of it ({\"body\", \"face\"}), or a component as placed ({\"occurrence\"} alone: every body in it); a body's occurrence when its component is placed more than once",
                "properties": {
                  "body": {
                    "description": "The body (uid, F2.b0)",
                    "type": "string"
                  },
                  "edge": {
                    "description": "An edge of the body",
                    "type": "string"
                  },
                  "face": {
                    "description": "A face of the body (F2:top)",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence, a path from the root (O1/O4): the body's, or alone a component's",
                    "type": "string"
                  },
                  "vertex": {
                    "description": "A vertex of the body",
                    "type": "string"
                  }
                },
                "type": "object"
              },
              "minItems": 1,
              "type": "array"
            },
            "type": {
              "const": "minimum_distance"
            }
          },
          "required": [
            "type",
            "first",
            "second"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Zebra: stripes of equal light from a direction over the faces; they jump where faces meet at an angle, kink where faces are only tangent and run on smoothly where faces are curvature continuous",
          "properties": {
            "bodies": {
              "description": "Bodies analysed whole (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "direction": {
              "description": "Where the stripes come from: a plane's normal or a line's direction, as a draft analysis' pull; null: the design's +Z",
              "type": [
                "string",
                "object",
                "null"
              ]
            },
            "faces": {
              "description": "Faces of other bodies, each {\"body\": \"F2.b0\", \"face\": \"F2:top\"}; a body or a face is needed",
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "occurrence": {
              "description": "The direction reference's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "stripes": {
              "default": 12,
              "description": "Stripes over the half turn from the direction to its reverse (their density)",
              "maximum": 200,
              "minimum": 2,
              "type": "integer"
            },
            "type": {
              "const": "zebra"
            },
            "width": {
              "default": 0.5,
              "description": "The dark share of each stripe",
              "exclusiveMaximum": 1,
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Curvature Map: the faces colored by their curvature, positive where a face bulges outwards, negative where it is hollow",
          "properties": {
            "bodies": {
              "description": "Bodies analysed whole (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "faces": {
              "description": "Faces of other bodies, each {\"body\": \"F2.b0\", \"face\": \"F2:top\"}; a body or a face is needed",
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "kind": {
              "default": "gaussian",
              "description": "Gaussian (1/mm^2), mean, largest or smallest principal curvature (1/mm)",
              "enum": [
                "gaussian",
                "mean",
                "maximum",
                "minimum"
              ]
            },
            "limit": {
              "description": "The colors' full strength at this value either way, in the kind's unit; left out: the largest magnitude found",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "type": {
              "const": "curvature"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Isocurve Analysis: the faces' u and v iso curves, optionally colored by the surface's curvature along them",
          "properties": {
            "bodies": {
              "description": "Bodies analysed whole (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "count": {
              "default": 10,
              "description": "Curves of each parameter per face (their density)",
              "maximum": 100,
              "minimum": 1,
              "type": "integer"
            },
            "curvature": {
              "default": false,
              "description": "Each curve colored by the normal curvature along it",
              "type": "boolean"
            },
            "faces": {
              "description": "Faces of other bodies, each {\"body\": \"F2.b0\", \"face\": \"F2:top\"}; a body or a face is needed",
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "limit": {
              "description": "With curvature: the colors' full strength at this curvature either way, 1/mm; left out: the largest magnitude found",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "type": {
              "const": "isocurve"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Environment Map: a picture of surroundings reflected in the faces as the view turns, to judge their smoothness",
          "properties": {
            "bodies": {
              "description": "Bodies analysed whole (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "faces": {
              "description": "Faces of other bodies, each {\"body\": \"F2.b0\", \"face\": \"F2:top\"}; a body or a face is needed",
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "image": {
              "description": "The picture's file; left out: the application's own studio picture",
              "type": "string"
            },
            "type": {
              "const": "environment"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The bodies' faces by whether a tool reaches them from a direction or a plane with the rest of the design in the way: accessible, partly accessible or not accessible (the accessibility_analysis query gives the areas and the faces)",
          "properties": {
            "bodies": {
              "description": "The bodies whose faces are analysed (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "direction": {
              "description": "The direction method's direction towards the tool: a plane's normal or a line's direction, as a draft analysis' pull; null: the design's +Z",
              "type": [
                "string",
                "object",
                "null"
              ]
            },
            "flip": {
              "default": false,
              "description": "The direction reversed (the direction method only)",
              "type": "boolean"
            },
            "method": {
              "default": "direction",
              "description": "direction: from far away along a direction; plane: square to a plane, from either side, as far as the plane",
              "enum": [
                "direction",
                "plane"
              ]
            },
            "obstacles": {
              "description": "The bodies and components in the way besides the analysed bodies; left out: every shown body",
              "items": {
                "additionalProperties": false,
                "description": "A body ({\"body\"}: its every placement; with \"occurrence\": the one it places) or a component ({\"occurrence\"} alone: every body it places)",
                "properties": {
                  "body": {
                    "description": "The body (uid, F2.b0)",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence, a path from the root (O1/O4): the body's, or alone a component's",
                    "type": "string"
                  }
                },
                "type": "object"
              },
              "type": "array"
            },
            "occurrence": {
              "description": "The direction's or the plane's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "plane": {
              "description": "The plane method's plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum (\"xy\", \"xz\", \"yz\", \"x\", \"y\", \"z\"), a construction feature \"F5\", or an object such as {\"body\", \"face\"}, {\"body\", \"edge\"} or {\"sketch\", \"curve\"} (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object"
              ]
            },
            "tool_radius": {
              "default": 0,
              "description": "The tool's radius, mm: a ball of it must reach the face; 0: a ray",
              "minimum": 0,
              "type": "number"
            },
            "type": {
              "const": "accessibility"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "An interference check: the pairs of bodies that overlap and the volume of each overlap, run again on the same bodies whenever it is opened (the interference query with its name gives them); never shown in the view",
          "properties": {
            "bodies": {
              "description": "The bodies checked against each other, each once in each place; left out or empty: every body at the timeline marker when it runs, also those added later, each where the design places it (once per shown occurrence)",
              "items": {
                "oneOf": [
                  {
                    "description": "A body uid (F2.b0), in its component's coordinates",
                    "type": "string"
                  },
                  {
                    "additionalProperties": false,
                    "description": "An occurrence's body where that occurrence places it in the design",
                    "properties": {
                      "body": {
                        "description": "The body's uid",
                        "type": "string"
                      },
                      "occurrence": {
                        "description": "The occurrence path from the root by ids (O1/O4)",
                        "type": "string"
                      }
                    },
                    "required": [
                      "body",
                      "occurrence"
                    ],
                    "type": "object"
                  }
                ]
              },
              "type": "array"
            },
            "type": {
              "const": "interference"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Thickness Analysis: every face of the bodies colored by the wall thickness behind it (a ray along the inward normal to where it leaves the material), walls under the minimum and over the maximum marked; the numbers come from the thickness_analysis query",
          "properties": {
            "bodies": {
              "description": "Bodies whose every face is analysed (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "maximum": {
              "description": "Walls thicker than this are marked, mm; left out: the Plastic Rules' max_thickness (with rules), else none",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "minimum": {
              "description": "Walls thinner than this are marked, mm; left out: the Plastic Rules' min_thickness (with rules), else 0.8",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "rules": {
              "default": true,
              "description": "Limits left out are the design's Plastic Rules'",
              "type": "boolean"
            },
            "scale": {
              "default": "found",
              "description": "The color scale from the thinnest wall found to the thickest, or from the minimum to the maximum",
              "enum": [
                "found",
                "limits"
              ]
            },
            "type": {
              "const": "thickness"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Curvature Comb: the curvature combs of sketch curves (of 2D and 3D sketches) and edges, each curve's tightest bend marked and with a limit the portions whose radius is under it; the numbers come from the curvature_comb query with the same curves, teeth, size and limit",
          "properties": {
            "curves": {
              "description": "The combed curves",
              "items": {
                "description": "A sketch curve {\"sketch\": \"F1\", \"curve\": \"c3\"} or an edge {\"body\": \"F2.b0\", \"edge\": \"E{...}\"}, with \"occurrence\" (O1/O4) when its component is placed more than once",
                "type": "object"
              },
              "minItems": 1,
              "type": "array"
            },
            "limit": {
              "description": "The portions whose radius is under this are marked, mm; left out: none",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "size": {
              "default": 1,
              "description": "The longest tooth (Scale): 1 is a quarter of the curves' size",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "teeth": {
              "default": 50,
              "description": "Teeth per curve (Density)",
              "maximum": 1000,
              "minimum": 2,
              "type": "integer"
            },
            "type": {
              "const": "curvature_comb"
            }
          },
          "required": [
            "type",
            "curves"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Symmetry Check: each face of solid bodies symmetric, asymmetric or unique by how its mirror image in a plane lies within the tolerance of the same body's faces; the classes and areas come from the symmetry_check query with the same fields",
          "properties": {
            "bodies": {
              "description": "The solid bodies checked, each against its own faces (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "mode": {
              "default": "reference",
              "description": "reference: one origin or construction plane or planar face; faces: the plane between two parallel planar faces; points: the plane square to the line between two points, through its middle",
              "enum": [
                "reference",
                "faces",
                "points"
              ]
            },
            "occurrences": {
              "description": "Each reference's occurrence, a path from the root (O1/O4), or null",
              "items": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "type": "array"
            },
            "references": {
              "description": "One plane reference (reference), two face references {\"body\", \"face\"} (faces) or two point references: vertices {\"body\", \"vertex\"}, construction points \"F5\" or sketch points {\"sketch\", \"point\"} (points)",
              "items": {
                "type": [
                  "string",
                  "object"
                ]
              },
              "maxItems": 2,
              "minItems": 1,
              "type": "array"
            },
            "tolerance": {
              "default": 0.01,
              "description": "The largest distance from a face point's mirror image to the body's faces that still matches, mm",
              "minimum": 0.0001,
              "type": "number"
            },
            "type": {
              "const": "symmetry"
            }
          },
          "required": [
            "type",
            "bodies",
            "references"
          ],
          "type": "object"
        }
      ],
      "type": "object"
    },
    "name": {
      "description": "Its name; the next free Section<n>, Print<n>, Draft<n>, Deviation<n>, MinRadius<n>, MinDistance<n>, Zebra<n>, Curvature<n>, Isocurves<n>, Environment<n>, Accessibility<n>, Interference<n>, Thickness<n>, CurvatureComb<n> or Symmetry<n> when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "add_analysis",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Analyses

| Command | Fields | Result |
|---|---|---|
| `add_analysis` | `def`, `name` (the next free `Section<n>`, `Print<n>` for a print analysis, `Draft<n>` for a draft analysis, `Deviation<n>` for a point cloud deviation, `MinRadius<n>` for a minimum radius analysis, `MinDistance<n>` for a minimum distance, `Accessibility<n>` for an accessibility analysis or `Interference<n>` for an interference check, when left out) | `name`; undo step `Add Section1`. It is shown and the others are hidden; an interference check is never shown and leaves the others as they are |

### Commands > Analyses

A `def` is `{"type": "section", "plane": <plane reference>, "offset": mm,
"flip": bool}` (`offset` default 0, `flip` default false): the bodies cut
at `plane` moved by `offset` along its normal, the side the normal points
to cut away; `flip` reverses the normal. The plane is a [plane
reference](#references-to-geometry) (origin plane, construction plane,
planar face, fixed plane); `add_analysis` and `edit_analysis` refuse one
that is no plane at the marker, and other fields than these.

A section can be turned by an angle about an axis (mitcad#823): `angle`
(radians, default 0, not written when 0), `axis` (a line reference: a
straight edge, a sketch line, a construction axis or an origin axis) and
`axis_occurrence` (the axis' UID path from the design root, as
`occurrence` is the plane's; inferred and checked the same way). The
picked plane is first turned rigidly by `angle` about the axis,
right-handed about the axis' direction, in design coordinates after both
occurrence paths; then it is moved by `offset` along the turned normal;
`flip` then reverses only the normal. An axis with angle 0 leaves the
plane as it is. `add_analysis` and `edit_analysis` refuse a non-zero
`angle` without an `axis`, and an axis along the plane's normal; an
analysis whose axis cannot be found at the marker gets the `analyses`
query's `error` and cuts nothing, as a plane that cannot be found. The
`section_plane` query takes the same three fields and then also returns
`axis` (`{"origin", "direction"}` in design coordinates) and the resolved
`axis_occurrence`. Analyses without an angle are written as before; a
MitCad older than mitcad#823 refuses a design with these fields. Drawing
section views cut by a Section Analysis follow its angle.

## Draft analysis

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an angle out of range, no
body, a body that is not there at the marker, and a pull reference that
is neither a plane nor a line there (an origin point, a curved face, a
circular edge). The `analyses` query gives each draft analysis its file
form with `pull_direction` (the unit pull, flipped when it says so, in
design coordinates at the marker) or `error` (why a body or the pull
reference is not there, in words: "the pull direction: …"; the analysis
stays and the application shows it red with the reason). A design turned
by Reorient keeps its pull with the bodies: the design's +Z, an origin
datum or a fixed plane or axis becomes the one the turn takes it to.

## Minimum radius analysis

A body or a face is needed. Other fields are refused, in commands and in
design files. `add_analysis` and `edit_analysis` refuse a limit of 0 or
less, a reference that is not a face (`the XY plane is not a face of a
body`), a body that is not there at the marker and a face its body does
not have there. The `analyses` query gives each its file form with
`error` when a body or a face is gone (the analysis stays and the
application shows it red with the reason). Reorient and moves to other
components change nothing in it: bodies and faces are kept by uid and
name.

## Minimum distance

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an empty selection, a datum, a
face, edge or vertex without its body, a pick with neither a body nor an
occurrence, a clearance of zero or less, a body that is not there at the
marker, and an occurrence that does not exist or does not place its body.
The `analyses` query gives each its file form, with `error` (in words:
"body F6.b0 does not exist at the timeline marker") while a picked body or
component is gone; the analysis stays, is measured again once the body
comes back (an undo, the marker rolled forward), and the application
shows it red with the reason. Assembly moves rewrite the picks'
occurrence paths; Reorient keeps the picks as they are (names, not
places).

## Surface quality analyses

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, neither
a body nor a face, a reference in `faces` that is no face, a body that is
not there at the marker and a Zebra direction that is neither a plane nor
a line. The `analyses` query gives each its file form, a Zebra's with
`stripe_direction` (the unit direction at the marker), or `error` (why a
body or the direction is not there, in words). A design turned by
Reorient turns a Zebra's direction as Draft Analysis' pull.

## Interference checks kept in the document

It is not drawn in the view (`AnalysisDef::is_drawn`): `add_analysis`
keeps it not shown and leaves the shown analysis shown, `edit_analysis`
with `"visible": true` and `set_analysis_visible` showing it are refused
in words ("an interference check is not shown in the view: open it to run
it"), hiding it changes nothing. Its file form always has
`"visible": false`; a file that leaves `visible` out loads it not shown,
and a shown section after it stays shown.

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Thickness analysis

The Plastic Rules are the `plastic_rule` features before the marker that
are not suppressed; of them, the first in the timeline that gives a
`min_thickness` (a `max_thickness`) gives the minimum (the maximum).
Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an analysis without a body, a
limit of 0 or less, a maximum not above the minimum, a scale other than
the two and a body that is not there at the marker. The `analyses` query
gives each its file form with `limits` (`minimum`, `minimum_from`,
`maximum`, `maximum_from`: the limits as used and where each comes from,
`given`, `rules` or `default`), and `error` when a body is gone (the
analysis stays and the application shows it red with the reason). A
change of the Plastic Rules changes `limits`, so the application computes
a shown analysis again. Reorient and moves to other components change
nothing in it: bodies are kept by uid.

## Curvature comb: 3D sketch curves, tightest bends, a radius limit and a reading

Analyses (`add_analysis`, `edit_analysis`; files): `{"type":
"curvature_comb", "curves": [...], "teeth": 50, "size": 1, "limit": 5}`,
named `CurvatureComb<n>`: `curves` sketch curves (`{"sketch",
"curve"}`, of 2D or 3D sketches) and edges (`{"body", "edge"}`), each
with its `occurrence` when its component is placed more than once;
`teeth` (2 to 1000) and `size` (above 0) left out of files at their
defaults, `limit` left out when none. It is drawn while shown (one shown
at a time, as every drawn analysis); the `analyses` query's `error` says,
in words, how many of its curves are not in the design at the timeline
marker (a sketch not computed there or without the curve, a body without
the edge, an occurrence that no longer places its component). A
reorientation keeps it; moving an occurrence into another component
rewrites its curves' occurrence paths.

## Symmetry Check

Reversing the two faces or the two points, or a face's side, gives the
same plane: the plane's normal is turned so that its largest coordinate is
positive. Nonplanar or nonparallel faces and points at the same place
(closer than 1e-6 mm) give no plane, in words. Other fields are refused,
in commands and in design files. `add_analysis` and `edit_analysis`
refuse no body, a body listed twice, a body that is not there or not a
solid at the marker, the wrong number of references, a reference of the
wrong kind, a plane that cannot be found and a tolerance out of range. The
`analyses` query gives each symmetry check its file form with `plane`
(`origin`, `normal`, design coordinates at the marker) or `error` (why a
body or a reference is not there or the faces give no plane, in words:
"the first face: …"; or why the kernel could not class a body's faces
once the check has been computed): the analysis stays and the application
shows it red with the reason, without its earlier colours, until an undo
or an edit repairs it. A design turned by Reorient turns the references as
Draft Analysis' pull.

## Print analysis

Fields left out take these defaults, also inside `overhang`, `thin_wall`
and `estimate`; other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, an
unknown material, a body that is not there at the marker and a bed face
that is not a planar face of one of the analysis' bodies. The `analyses`
query gives each print analysis its file form with `down` (the unit print
direction in design coordinates at the marker) or `error` (why a body or
the bed face is not there; the analysis stays and the application shows
it red with the reason). `enabled` is the application's: the queries
below are asked for the parts that are on.
