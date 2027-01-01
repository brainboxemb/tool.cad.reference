{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_simulation_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_simulation_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_simulation_study.json)

Simulation studies

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_simulation_study.json)

## Native command JSON Schema

Adds a simulation study of bodies of the design: their supports, loads, load cases, material overrides and mesh and solver settings, kept with the design. One undo step that recomputes nothing. Result: name. Its reference: model\_reference \{"command": "add\_simulation\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_simulation_study" ` | Yes |  |  |
| ` aerodynamics ` | ` object ` | No | An aircraft study's aircraft, its flight and its mass; the whole object replaces the study's. A body named here that the study does not have joins it; the study's other bodies (a battery, a motor) count in the mass |  |
| ` airflow ` | ` object ` | No | The incoming flow of a study of kind airflow, External Flow in the app; the whole object replaces the study's, each value left out takes its default |  |
| ` auto_contacts ` | ` boolean ` | No | Whether touching faces are found again when the study's bodies or contact tolerance change | default: ` true ` |
| ` bodies ` | ` array ` of (` string `) | No | The study's bodies by uid (F1.b0) or name |  |
| ` bolts ` | ` array ` of (` object `) | No | Bolts preloaded before the loads: the solve's first case is the preload, every load case follows it with the bolts locked; each given list replaces the study's |  |
| ` contact_tolerance ` | ` number ` | No | The distance (mm) within which faces of different bodies count as touching | default: ` 0.1 ` |
| ` contacts ` | ` array ` of (` object `) | No | Contacts between the bodies; each given list replaces the study's |  |
| ` convergence ` | ` boolean ` \| ` object ` | No | A static study's mesh convergence: true for the defaults, false to turn it off, or its settings |  |
| ` cooling ` | ` object ` | No | A cooling study's heat, air, fans and vents; the whole object replaces the study's, each value left out takes its default. The bodies conduct by their materials |  |
| ` drop ` | ` object ` | No | A drop test's fall on a hard floor or a hard ball's knock, solved in time; the whole object replaces the study's. It needs a height or a speed, and each body's material its density. A falling study takes no supports, and no drop study uses its loads |  |
| ` eigen ` | ` object ` | No | A modal or buckling study's settings; left out: the defaults |  |
| ` fan ` | ` object ` | No | A fan study's operating point and what may be set right about the fan found; the whole object replaces the study's. The study needs the rotor and its housing, a blower's lid too |  |
| ` fatigue ` | ` object ` | No | A fatigue study's static study, how its loads repeat and what makes the part weaker than the material's smooth specimen; the whole object replaces the study's, each value left out takes its default. A fatigue study has no bodies, supports, loads or mesh of its own |  |
| ` flight ` | ` object ` | No | How an aircraft study's test flight starts; the whole object replaces the study's and changing it keeps the results current |  |
| ` idealisations ` | ` array ` of (` object `) | No | Bodies of a static study modeled as beams (along their long axis, their section the body cut across its middle) or shells (on their mid-surface, of the given thickness) instead of solids; the list given replaces the study's, an empty one makes every body solid again |  |
| ` infill ` | ` boolean ` \| ` object ` | No | A print strength study's infill optimization: the wall loops and the infill in zones that make the part stiffest for its loads at the mass its own print has, or the lightest print that carries them (target lightest). Takes a study of one body without gravity. true: the defaults (or the settings it has); false: off; the whole object replaces the study's |  |
| ` kind ` | ` string ` | No | The analysis (default static): linear static, modal, buckling, thermal, thermal stress, nonlinear, topology (Topology Optimization in the app), print strength, a propeller's performance, what a wind turbine's rotor takes from the wind, a fan's pressure over its flow (axial, ducted or a blower, with its housing), airflow: the flow of air, water or another fluid around the bodies (External Flow in the app), a pump impeller's performance, how a fixed-wing aircraft flies (aerodynamics; Aircraft in the app), the fatigue of a static study's bodies under repeated loads, the vibration of the bodies over a range of frequencies (a harmonic response or a random vibration), a drop (Drop Test in the app): the bodies fall on a floor or are struck by a ball, or the temperatures of bodies cooled by still or moving air | enum: ` ["static", "modal", "buckling", "thermal", "thermal_stress", "nonlinear", "topology", "print_strength", "propeller", "wind_turbine", "fan", "airflow", "pump", "aerodynamics", "fatigue", "vibration", "drop", "cooling"] ` |
| ` load_cases ` | ` array ` of (` object `) | No | Load cases: loads with factors; none: one case of every load |  |
| ` loads ` | ` array ` of (` object `) | No | The loads |  |
| ` materials ` | ` array ` of (` object `) | No | Material overrides: a body by uid or name and a material id of the design |  |
| ` mesh ` | ` object ` | No | The mesh's sizes (the analysis mesher, mitcad#2630) |  |
| ` name ` | ` string ` | No | The study's name; left out: its type's next free name, Static1, Modal1, Thermal2 when Thermal1 exists |  |
| ` nonlinear ` | ` object ` | No | A nonlinear study's load steps, displacements and plastic bodies; the whole object replaces the study's. A body whose material has a rubber law (properties.rubber) follows it, and contacts that open and slide are paired anew as the bodies move; both need large displacements |  |
| ` over_time ` | ` boolean ` \| ` object ` | No | A thermal study's warming up and cooling down over time, or false: steady (the default); the whole object replaces the study's. Each body's material then needs its density and specific heat |  |
| ` print ` | ` object ` | No | A print strength study's own print values; each one left out comes from the first body's print settings (the build direction from its print orientation, else +Z); the whole object replaces the study's, \{\} takes every value from the print settings again |  |
| ` probes ` | ` array ` of (` object `) | No | Points whose values the results view labels and the report lists; the list given replaces the study's, an empty one clears them; changing them keeps the results current |  |
| ` propeller ` | ` object ` | No | A propeller study's operating point and what may be set right about the blades found; the whole object replaces the study's |  |
| ` pump ` | ` object ` | No | A pump study's operating point; the whole object replaces the study's |  |
| ` solver ` | ` object ` | No | The linear solver |  |
| ` supports ` | ` array ` of (` object `) | No | The supports |  |
| ` temperatures ` | ` object ` | No | A thermal stress study's temperatures: a thermal study's (study) or one for every body (uniform) |  |
| ` thermal ` | ` array ` of (` object `) | No | A thermal study's conditions |  |
| ` topology ` | ` object ` | No | A topology optimization's settings: minimum compliance for a target share of the design space's volume (or a target mass), or the lightest shape that carries the loads (target), with kept regions, obstacles and manufacturing constraints; the whole object replaces the study's |  |
| ` vibration ` | ` object ` | No | A vibration study's shaking, frequencies and damping; the whole object replaces the study's, each value left out takes its default. The bodies, materials, supports, bonded contacts, point masses and mesh are the study's own |  |
| ` wind_turbine ` | ` object ` | No | A wind turbine study's operating point and what may be set right about the rotor found; the whole object replaces the study's |  |


### Structure: ` aerodynamics `

- ` added_masses ` — ` array ` of (` object `): Masses that are not modeled
    - ` Array item ` — ` object `
        - ` at ` — ` array ` of (` number `) (required in this object): Its place in the design (mm); minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` mass ` — ` number ` (required in this object): kg; exclusiveMinimum: ` 0 `
        - ` name ` — ` string ` (required in this object): What it is: a battery, a motor
- ` center_of_gravity ` — ` array ` of (` number `): The center of gravity in the design (mm); left out: from the masses; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` controls ` — ` array ` of (` object `): The control surfaces, each with bodies of its own, or a part of its surface given by from, to and hinge; on a linked surface, what is left out of one named as the wing's own is the wing's
    - ` Array item ` — ` object `
        - ` bodies ` — ` array ` of (` string \| object `): Its bodies: one, or the left and the right one
            - ` Array item ` — ` string \| object `: A body by uid or name, or with the occurrence that places it
        - ` from ` — ` number `: Where it begins, from the root (0) to the tip (1); minimum: ` 0 `; maximum: ` 1 `
        - ` hinge ` — ` number `: The hinge's place along the chord (0.3 to 0.98), or 0 when the whole section turns; minimum: ` 0 `; maximum: ` 1 `
        - ` kind ` — ` string ` (required in this object): What it does; a rudder is on a fin, the others are not. The flaps on both halves go down together, and stay up in a test flight; enum: ` ["elevator", "aileron", "rudder", "flap"] `
        - ` name ` — ` string ` (required in this object): Its name, unique in the study
        - ` surface ` — ` string ` (required in this object): The name of the surface it is on
        - ` to ` — ` number `: Where it ends; minimum: ` 0 `; maximum: ` 1 `
- ` extra_drag_area ` — ` number `: The drag of what is not modeled as an area (mm²): a landing gear, wires; default: ` 0 `; minimum: ` 0 `
- ` forward ` — ` array ` of (` number `): The direction of flight in the design; left out: found from the bodies; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` fuselage ` — ` array ` of (` string \| object `): The fuselage's bodies
    - ` Array item ` — ` string \| object `: A body by uid or name, or with the occurrence that places it
- ` height ` — ` number `: The height above the sea (m); default: ` 0 `; minimum: ` -500 `; maximum: ` 20000 `
- ` mass ` — ` number `: The whole flying aircraft's mass (kg); left out: the bodies' by their materials and the added masses; exclusiveMinimum: ` 0 `
- ` rough_surface ` — ` boolean `: The skin is rough from the nose on, as a 3D printed one; default: ` false `
- ` speed ` — ` number `: The speed of the results (m/s); left out: the flight with the highest lift-to-drag ratio; maximum: ` 100 `; exclusiveMinimum: ` 0 `
- ` surfaces ` — ` array ` of (` object `): The wings, tailplanes and fins; at least one wing
    - ` Array item ` — ` object `
        - ` bodies ` — ` array ` of (` string \| object `): Its bodies, without its control surfaces; left out with wing: the linked wing's bodies are found by themselves
            - ` Array item ` — ` string \| object `: A body by uid or name, or with the occurrence that places it
        - ` mirror ` — ` boolean `: Only one half is modeled; the other is its mirror image; default: ` false `
        - ` name ` — ` string ` (required in this object): Its name, unique in the study
        - ` role ` — ` string ` (required in this object): What it is; enum: ` ["wing", "tailplane", "fin"] `
        - ` section ` — ` array ` of (` object `): A table of its section's lift, drag and moment coefficients; left out: from the outlines by section\_source
            - ` Array item ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` section_source ` — ` string `: What gives its sections' data from the outlines: the trained section model (left out: a wing's) or an estimate by formulas (left out: a tailplane's and a fin's); enum: ` ["model", "estimate"] `
        - ` stations ` — ` array ` of (` object `): Values typed over the ones read off the bodies
            - ` Array item ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` wing ` — ` string \| object \| null `: The Wing or the Wing Structure it is linked to, by uid or name: its stations, twist, dihedral and sections are the evaluated wing's instead of read off the bodies, a structure's parts are its bodies and the structure's ailerons and flaps the aircraft's
            - ` controls ` — ` boolean `: The structure's control surfaces are the aircraft's; one of controls with the same name takes its place value by value; default: ` true `
            - ` feature ` — ` string ` (required in this object): The Wing or the Wing Structure, by uid or name
            - ` occurrence ` — ` string `: The placement of its component (O1/O4); left out: the first
- ` target_margin ` — ` number `: The stability margin wanted, by the mean chord: the results say which added mass to move how far for it; changing it keeps the results current; default: ` 0.1 `; minimum: ` 0 `; maximum: ` 0.5 `
- ` temperature ` — ` number `: The air's temperature there (°C); default: ` 15 `; minimum: ` -90 `; maximum: ` 60 `
- ` up ` — ` array ` of (` number `): The direction up in the design; left out: found from the bodies; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` airflow `

- ` cell_size ` — ` number `: The cells' size at the bodies (mm) in place of the detail's
- ` detail ` — ` string `: The cells across the bodies' middle dimension: 40, 64 or 100; default: ` "normal" `; enum: ` ["quick", "normal", "fine"] `
- ` direction ` — ` array ` of (` number `): Where the flow goes to, in the design's coordinates; its length does not matter; default: ` [1, 0, 0] `; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` fluid ` — ` string ` \| ` object `: What flows: air, water, or a fluid by its density and viscosity; default: ` "air" `
    - ` oneOf 1 ` — ` string `: enum: ` ["air", "water"] `
    - ` oneOf 2 ` — ` object `
        - ` density ` — ` number ` (required in this object): kg/m³
        - ` viscosity ` — ` number ` (required in this object): Pa·s
- ` ground ` — ` number `: The gap from the bodies down to a ground that moves with the flow (mm); left out: none
- ` height ` — ` number `: The height above the sea (m), which thins the air; default: ` 0 `
- ` speed ` — ` number `: The flow's speed (m/s); at most 0.3 times the speed of sound; default: ` 10 `; exclusiveMinimum: ` 0 `
- ` temperature ` — ` number `: The air's or the water's temperature (°C); default: ` 15 `

### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` bolts `

- ` Array item ` — ` object `
    - ` automatic ` — ` boolean `: Found by find\_simulation\_bolts (mitcad#3355): a fresh finding updates its section and size or drops it; default: ` false `
    - ` body ` — ` string `: body: the bolt body's uid
    - ` bolt ` — ` string ` (required in this object): body: a bolt body of the study with a pretension section across its shank; connector: a bolt between two holes' faces with no modeled bolt; enum: ` ["body", "connector"] `
    - ` diameter ` — ` number `: connector: the bolt's stressed diameter (mm)
    - ` ends ` — ` array ` of (` array ` of (` string `)): connector: the faces of each end by their topological names: the hole's wall at the head and at the nut (one hole through every part: its wall in both), over which a head and a nut 1.5 diameters across press; or faces no larger than the head, pressed evenly all over; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` array ` of (` string `)
            - ` Array item ` — ` string `
    - ` force ` — ` number `: preload force: N
    - ` material ` — ` string `: connector: a material id of the design; left out: steel (210000 MPa)
    - ` name ` — ` string ` (required in this object): The bolt's name, unique in the study
    - ` nominal ` — ` object `: A found bolt's nominal size
        - ` designation ` — ` string ` (required in this object): The size as people read it (M5x20, M8x1.25)
        - ` diameter ` — ` number ` (required in this object): The nominal diameter (mm)
        - ` length ` — ` number `: A library fastener's nominal length (mm)
        - ` pitch ` — ` number ` (required in this object): The thread's pitch (mm)
        - ` source ` — ` string ` (required in this object): library: an inserted library fastener; thread: a body with a modeled thread; enum: ` ["library", "thread"] `
    - ` preload ` — ` string ` (required in this object): force: the bolt's tension after the preload (force, N); shortening: across the section, or of a connector's free length (shortening, mm); enum: ` ["force", "shortening"] `
    - ` section ` — ` object `: body: the pretension section, a plane through origin across direction (along the shank); left out: the middle of the body's longest outer cylindrical face
        - ` direction ` — ` array ` of (` number `) (required in this object): Along the shank; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` origin ` — ` array ` of (` number `) (required in this object): A point on the section (mm); minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` shortening ` — ` number `: preload shortening: mm
    - ` suppressed ` — ` boolean `: Kept, left out of the solve; default: ` false `

### Structure: ` contacts `

- ` Array item ` — ` object `
    - ` automatic ` — ` boolean `: Found by the detection; default: ` false `
    - ` friction ` — ` number `: A friction contact's coefficient of friction (not negative)
    - ` itself ` — ` string `: In a nonlinear study, instead of sides: the uid of a study body that touches itself with every outer face it has when the study is solved; not bonded
    - ` name ` — ` string ` (required in this object): The contact's name, unique in the study
    - ` sides ` — ` array ` of (` array ` of (` string `)): The faces of each side by their topological names, each side on one body; the same faces on both sides of a nonlinear study's contact: the body touches itself there; left out with itself; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` array ` of (` string `)
            - ` Array item ` — ` string `
    - ` suppressed ` — ` boolean `: Kept as a row, not used in the solve; default: ` false `
    - ` tolerance ` — ` number `: mm; left out: the study's contact\_tolerance
    - ` type ` — ` string `: bonded: the sides move together; separating: they may open, and do not slide while touching; frictionless: they may open and slide freely; friction: they may open, and slide once the friction (friction times the pressure) gives way (mitcad#3278); default: ` "bonded" `; enum: ` ["bonded", "separating", "frictionless", "friction"] `

### Structure: ` convergence `

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` object `
    - ` max_solves ` — ` integer `: default: ` 5 `; minimum: ` 2 `; maximum: ` 10 `
    - ` probe ` — ` array ` of (` number `): The point (mm) a watched probe reads; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` refinement ` — ` string `: Refine every element, or where the estimated error is large; default: ` "global" `; enum: ` ["global", "local"] `
    - ` tolerance ` — ` number `: Converged when the watched value changes less than this share between two solves; default: ` 0.02 `
    - ` watch ` — ` string `: The result whose change decides convergence; default: ` "max_von_mises" `; enum: ` ["max_von_mises", "max_displacement", "probe"] `

### Structure: ` cooling `

- ` ambient ` — ` number `: The temperature of the surrounding air and of the walls and things around (°C); default: ` 20 `
- ` cell_size ` — ` number `: The cells' size at the bodies (mm) in place of the detail's; a gap between fins needs four
- ` detail ` — ` string `: The cells across the bodies' middle dimension: 40, 64 or 100; default: ` "normal" `; enum: ` ["quick", "normal", "fine"] `
- ` down ` — ` array ` of (` number `): Where things fall to, in the design's coordinates; warm air rises the other way; default: ` [0, 0, -1] `; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` emissivities ` — ` array ` of (` object `): The share of a black surface's heat bodies radiate; a body left out has 0.2 when its material is a metal, else 0.9
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body, by uid or name
        - ` emissivity ` — ` number ` (required in this object): Bare metal 0.05 to 0.3, anodized or painted 0.8 to 0.95; minimum: ` 0 `; maximum: ` 1 `
- ` fans ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` curve ` — ` array ` of (` array ` of (` number `)): Its curve: rows of a flow (m³/h) and the pressure there (Pa), the flow rising, the pressure not; or study in its place; minItems: ` 2 `
            - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
                - Further nesting: see exact JSON Schema.
        - ` face ` — ` string ` (required in this object): The flat face it blows through, by name; what lies behind it in its body is opened
        - ` inward ` — ` boolean `: It blows into the face, not out of it; default: ` false `
        - ` name ` — ` string ` (required in this object): Its name, no other fan's or vent's of the study
        - ` occurrence ` — ` string `: The placement of the face's body when the study has it in several (O1/O4); left out: the first
        - ` study ` — ` string `: The fan study that gives the curve, in place of curve
- ` heat ` — ` array ` of (` object `): The bodies that are heated or held at a temperature; at least one is needed to solve
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body, by uid or name
        - ` occurrence ` — ` string `: Its placement when the study has it in several (O1/O4); left out: each of them
        - ` power ` — ` number `: The heat made evenly in it (W)
        - ` temperature ` — ` number `: Held at this temperature (°C) in place of a heat
- ` height ` — ` number `: The height above the sea (m), which thins the air; default: ` 0 `
- ` vents ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` face ` — ` string ` (required in this object): The flat face with the holes, by name; what lies behind it in its body is opened
        - ` name ` — ` string ` (required in this object): Its name, no other fan's or vent's of the study
        - ` occurrence ` — ` string `: The placement of the face's body when the study has it in several (O1/O4); left out: the first
        - ` open ` — ` number ` (required in this object): The open share of the face; maximum: ` 1 `; exclusiveMinimum: ` 0 `
- ` wind ` — ` object `: A steady wind; left out: still air, which rises by its own warmth
    - ` direction ` — ` array ` of (` number `) (required in this object): Where it blows to, in the design's coordinates; its length does not matter; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` speed ` — ` number ` (required in this object): m/s; exclusiveMinimum: ` 0 `

### Structure: ` drop `

- ` ball ` — ` object `: A hard ball that strikes the bodies, which rest; left out: the bodies fall
    - ` at ` — ` object `: The one face, edge or corner it hits, in its middle
        - ` edges ` — ` array ` of (` string `): maxItems: ` 1 `
            - ` Array item ` — ` string `
        - ` faces ` — ` array ` of (` string `): maxItems: ` 1 `
            - ` Array item ` — ` string `
        - ` vertices ` — ` array ` of (` string `): maxItems: ` 1 `
            - ` Array item ` — ` string `
    - ` diameter ` — ` number `: mm; left out: a steel ball's of that mass; exclusiveMinimum: ` 0 `
    - ` direction ` — ` array ` of (` number `): The way it flies; left out: square into the surface; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` mass ` — ` number ` (required in this object): kg; exclusiveMinimum: ` 0 `
    - ` point ` — ` array ` of (` number `): The point (mm) it flies towards; with a face the face's nearest point to it; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` bodies ` — ` array ` of (` object `): What bodies do past their elastic limit where it is not their material's own: by default a body yields along its material's stress-strain curve and breaks at its elongation at break, and one without a curve stays elastic
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body's uid
        - ` breaking_strain ` — ` number `: The plastic strain it breaks at; exclusiveMinimum: ` 0 `
        - ` curve ` — ` array ` of (` array ` of (` number `)): Its own stress-strain curve: \[strain, stress in MPa\] from the yield point on
            - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
                - Further nesting: see exact JSON Schema.
        - ` elastic ` — ` boolean `: It stays elastic; default: ` false `
        - ` never_breaks ` — ` boolean `: It does not break, whatever its material gives; default: ` false `
        - ` rate ` — ` object `: How fast straining strengthens it (Johnson and Cook); left out: not at all
            - ` coefficient ` — ` number ` (required in this object): The share the yield stress grows by for each e-fold of the strain rate; minimum: ` 0 `
            - ` reference ` — ` number `: The strain rate its curve was measured at (1/s); default: ` 0.001 `; exclusiveMinimum: ` 0 `
        - ` tangent_modulus ` — ` number `: The slope past yield (MPa; 0: perfectly plastic); minimum: ` 0 `
        - ` yield_strength ` — ` number `: MPa, with a tangent modulus; left out: the material's; exclusiveMinimum: ` 0 `
- ` direction ` — ` array ` of (` number `): The way down to the floor; left out: -Z, or as first tells; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` first ` — ` object `: The one face, edge or corner that hits the floor first, instead of a direction: square onto a face, the center of mass above an edge or a corner. With a ball: what lies on the floor (without it and a direction there is no floor)
    - ` edges ` — ` array ` of (` string `): maxItems: ` 1 `
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` string `): maxItems: ` 1 `
        - ` Array item ` — ` string `
    - ` vertices ` — ` array ` of (` string `): maxItems: ` 1 `
        - ` Array item ` — ` string `
- ` frames ` — ` integer `: The moments kept; default: ` 40 `; minimum: ` 1 `; maximum: ` 400 `
- ` friction ` — ` number `: The coefficient of friction on the floor and between bodies without a contact of their own; default: ` 0.3 `; minimum: ` 0 `
- ` height ` — ` number `: The height the bodies, or the ball, fall from (mm); exclusiveMinimum: ` 0 `
- ` mass_scaling ` — ` number `: Elements that need a shorter time step than this (s) are made heavier, which solves faster and less exactly; left out: no mass is added; exclusiveMinimum: ` 0 `
- ` speed ` — ` number `: The speed at the impact (m/s, at most 1000), instead of a height; exclusiveMinimum: ` 0 `
- ` time ` — ` number `: The time solved (s); left out: found from the size, the speed and the materials, and ended when the impact is over; exclusiveMinimum: ` 0 `

### Structure: ` eigen `

- ` load_case ` — ` string `: Modal: the load case that prestresses it; buckling: the one that buckles it (default its first)
- ` max_frequency ` — ` number `: Modal: every mode up to this frequency (Hz) instead of a number of modes
- ` min_frequency ` — ` number `: Modal: the frequency range's lowest frequency (Hz, default 0; needs max\_frequency)
- ` modes ` — ` integer `: How many modes (modal, default 8) or load multipliers (buckling, default 4); minimum: ` 1 `; maximum: ` 200 `

### Structure: ` fan `

- ` axis ` — ` object `: An axis: a point on it and its direction (mm)
    - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` gap ` — ` number `: The gap (mm) round an axial rotor's tips, or at the inlet of a blower's wheel; left out: read off the housing; exclusiveMinimum: ` 0 `
- ` height ` — ` number `: The height above the sea (m); default: ` 0 `; minimum: ` -500 `; maximum: ` 20000 `
- ` reverse ` — ` boolean `: It turns the other way than found; default: ` false `
- ` rotation_speed ` — ` number `: The rotation speed (rpm); needed to solve; minimum: ` 0 `; maximum: ` 200000 `
- ` temperature ` — ` number `: The air's temperature there (°C); default: ` 15 `; minimum: ` -90 `; maximum: ` 60 `

### Structure: ` fatigue `

- ` criterion ` — ` string `: The stress that is counted: the von Mises stress, tension where the mean of the normal stresses pulls and compression where it presses, or the principal stress largest in size; default: ` "signed_von_mises" `; enum: ` ["signed_von_mises", "largest_principal"] `
- ` diameter ` — ` number `: The diameter of the loaded section (mm), for the size's effect; left out: not counted; maximum: ` 254 `; exclusiveMinimum: ` 0 `
- ` events ` — ` array ` of (` object `): The load cycles; the damage of all of them adds up, counted as if they took turns. At least one is needed to solve; maxItems: ` 50 `
    - ` Array item ` — ` object `
        - ` cycles ` — ` number ` (required in this object): How many times: cycles, or passes of a history; exclusiveMinimum: ` 0 `
        - ` factors ` — ` array ` of (` number `): history: what the load case is multiplied by, in time order
            - ` Array item ` — ` number `
        - ` file ` — ` string `: history: the name of the file the factors came from
        - ` load_case ` — ` string `: The static study's load case, every load of which comes and goes together (for one that stays on: between a case with all loads and one with only that); left out: its only one
        - ` name ` — ` string `: What happens: a start, a braking
        - ` other ` — ` string `: between: the other load case
        - ` ratio ` — ` number `: ratio: the lowest load over the highest; exclusiveMaximum: ` 1 `
        - ` type ` — ` string ` (required in this object): reversed: the load case one way and the other; zero\_to\_full: from no load to the load case; ratio: from the load case to ratio times it; between: from one load case to another; history: factors of the load case one after another, counted by the rainflow method; enum: ` ["reversed", "zero_to_full", "ratio", "between", "history"] `
- ` finish ` — ` string `: The surface finish; default: ` "machined" `; enum: ` ["polished", "ground", "machined", "hot_rolled", "as_forged"] `
- ` frequency ` — ` number `: Of a vibration study: the frequency its stress is taken at (Hz); left out: that of its largest stress; exclusiveMinimum: ` 0 `
- ` loading ` — ` string `: The kind of loading of the critical section; axial is the careful choice up to 34 mm thick, over that bending with its diameter; default: ` "axial" `; enum: ` ["bending", "axial", "torsion"] `
- ` mean_stress ` — ` string `: How a mean tension lowers what the part stands; default: ` "goodman" `; enum: ` ["goodman", "gerber", "soderberg", "none"] `
- ` notch ` — ` number `: The fatigue notch factor of a notch that is not modeled; divides the curve; default: ` 1 `; minimum: ` 1 `; maximum: ` 10 `
- ` reliability ` — ` number `: The share of parts that stand the endurance limit (%); fewer live as long as told at short lives; default: ` 99 `; enum: ` [50, 90, 95, 99, 99.9, 99.99] `
- ` study ` — ` string `: The static study whose stresses repeat, or the vibration study whose stress swings (its load cycles are reversed); it is solved first when its results are not current

### Structure: ` flight `

- ` height ` — ` number `: The start height over the ground (m); default: ` 30 `; maximum: ` 1000 `; exclusiveMinimum: ` 0 `
- ` propeller ` — ` string `: The solved propeller study whose propeller pulls the aircraft, at its place in the design; left out: a glider
- ` speed ` — ` number `: The start speed through the air (m/s); left out: the speed at which the aircraft balances hands off; maximum: ` 100 `; exclusiveMinimum: ` 0 `
- ` throttle ` — ` number `: The throttle at the start: the share of the propeller study's rotation speed; default: ` 0 `; minimum: ` 0 `; maximum: ` 1 `
- ` wind_direction ` — ` number `: Where the wind blows from, in degrees clockwise from the start heading: 0 a head wind, 90 from the right; default: ` 0 `; minimum: ` -360 `; maximum: ` 360 `
- ` wind_speed ` — ` number `: The wind 2 m over the ground (m/s); it grows with the height; default: ` 0 `; minimum: ` 0 `; maximum: ` 100 `

### Structure: ` idealisations `

- ` Array item ` — ` object `
    - ` as ` — ` string ` (required in this object): beam: a member along the body's long axis; shell: a shell on its mid-surface; enum: ` ["beam", "shell"] `
    - ` body ` — ` string ` (required in this object): The body's uid, one of the study's bodies
    - ` elements ` — ` integer `: beam: the elements it is divided into; default: ` 10 `; minimum: ` 1 `; maximum: ` 100 `
    - ` pinned ` — ` boolean `: beam: its ends pinned (no bending moment into its joints); an end at a joint of BUILD is joined as that joint says instead; default: ` false `
    - ` thickness ` — ` number `: shell: the thickness (mm); left out or 0 for a sheet metal body, which takes its Sheet Rules' thickness

### Structure: ` infill `

- ` oneOf 1 ` — ` boolean `
- ` oneOf 2 ` — ` object `
    - ` cap ` — ` number `: The highest infill density (%); default: ` 70 `
    - ` floor ` — ` number `: The lowest infill density (%); default: ` 10 `
    - ` levels ` — ` integer `: The densities the infill is printed in; default: ` 3 `; minimum: ` 2 `; maximum: ` 5 `
    - ` max_displacement ` — ` number `: Only with target lightest: the largest displacement (mm) the loaded faces may have in any load case; left out: not limited
    - ` max_iterations ` — ` integer `: The most design iterations per wall loop count; default: ` 100 `; minimum: ` 1 `; maximum: ` 1000 `
    - ` member_size ` — ` number `: The smallest member (mm); left out: twice the line width
    - ` min_safety_factor ` — ` number `: Only with target lightest: the lowest safety factor the print may have; left out: 2
    - ` target ` — ` number ` \| ` string `: What it aims at
        - ` oneOf 1 ` — ` number `: The stiffest print: the mean infill density aimed at with the study's own wall loops (%), with the shell the mass kept; left out: the study's infill density
        - ` oneOf 2 ` — ` string `: The lightest print whose material and layer adhesion safety factors reach min\_safety\_factor in every load case and, when given, whose loaded faces keep within max\_displacement; enum: ` ["lightest"] `
    - ` voxel_size ` — ` number `: The voxels' side (mm); left out: the box in about 60 000 voxels
    - ` wall_loops ` — ` array ` of (` integer `): The fewest and the most wall loops tried; the same twice keeps them; left out: the study's own count to twice it; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` integer `: minimum: ` 0 `

### Structure: ` load_cases `

- ` Array item ` — ` object `
    - ` loads ` — ` array ` of (` array<not specified> `) (required in this object): \[load name, factor\] pairs
        - ` Array item ` — ` array<not specified> `: minItems: ` 2 `; maxItems: ` 2 `
            - ` Item 1 ` — ` string `
            - ` Item 2 ` — ` number `
    - ` name ` — ` string ` (required in this object): The case's name

### Structure: ` loads `

- ` Array item ` — ` object `
    - ` acceleration ` — ` array ` of (` number `): gravity: mm/s²; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` angle ` — ` number `: aircraft: the angle of attack (degrees), left out: the solved flight's
    - ` area ` — ` object `: force, pressure: the part of the faces the load acts on: profiles of a sketch that lies on them. faces may then be left out: they are those the profiles lie on. A total force is spread over the area; the mesh is finer there unless the study gives the faces a size. In place of sketch and regions an outline: what a load keeps when its sketch went with its component's features
        - ` occurrence ` — ` string `: The occurrence path of the sketch; needed when its component is placed more than once
        - ` outline ` — ` object `: In place of a sketch: closed curves on a plane, in the coordinates of the component occurrence places (the design's without one)
            - ` loops ` — ` array ` of (` array ` of (` object `)) (required in this object): The closed boundaries, holes among them, each its curves in order as a sketch profile's segments: line (start, end), arc (center, radius, start\_angle, end\_angle), circle (center, radius), ellipse, ellipse\_arc, b\_spline; angles in radians; minItems: ` 1 `
                - Further nesting: see exact JSON Schema.
            - ` origin ` — ` array ` of (` number `) (required in this object): The plane's origin (mm); minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` x_axis ` — ` array ` of (` number `) (required in this object): The curves' x axis; minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` y_axis ` — ` array ` of (` number `) (required in this object): The curves' y axis; minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
        - ` regions ` — ` array ` of (` string `): The profiles' region keys, as the sketch's regions list them
            - ` Array item ` — ` string `
        - ` sketch ` — ` string `: The sketch's uid (F3)
    - ` axis ` — ` object `: An axis: a point on it and its direction (mm)
        - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` axis_reference ` — ` object `: A pin's, moment's, bearing load's or rotation's axis taken from the design's geometry, so that it follows when the design changes; axis then only keeps the numbers of the pick. Give it whenever there is such geometry
        - ` occurrence ` — ` string `: The occurrence path the reference is in (O1/O4), when its component is placed more than once
        - ` reference ` — ` not specified ` (required in this object): A round face (its axis), an axis, a straight or a circular edge, in a feature's form: \{"body": "F1.b0", "face": "F1:side0"\}, \{"body": "F1.b0", "edge": "E\{F1:top\|F1:side0\}"\}, "z", "F5"
    - ` direction ` — ` object `: force, remote, bearing: where the force points, by the design's geometry instead of by its three numbers, so that it turns with the design; the length of force is then its size. Not together with frame, except on a remote load
        - ` flip ` — ` boolean `: The other way; default: ` false `
        - ` occurrence ` — ` string `: along: the occurrence path the reference is in (O1/O4), when its component is placed more than once
        - ` reference ` — ` not specified `: along: a straight edge, an axis, a sketch line, a round face (its axis), a flat face or a plane (its normal), in a feature's form: \{"body": "F1.b0", "face": "F1:top"\}, \{"body": "F1.b0", "edge": "E\{F1:top\|F1:side0\}"\}, "z", "F5"
        - ` type ` — ` string ` (required in this object): normal (a force on flat faces only): straight into its own faces, out of them with flip; along: along reference; enum: ` ["normal", "along"] `
    - ` edges ` — ` array ` of (` string `): Edges by their topological names (E\{F1:top\|F1:side0\})
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` string `): Faces by their topological names (F1:top)
        - ` Array item ` — ` string `
    - ` force ` — ` array ` of (` number `): force, remote, bearing: the force (N); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` frame ` — ` object `: The coordinate system the item's typed directions (and a remote load's point) are given in: a Coordinate System feature, or a component's axes where an occurrence places it; one of the two. Not for a pressure, a moment, a fixed, frictionless, pin or elastic support
        - ` coordinate_system ` — ` string `: A Coordinate System feature's uid (F12)
        - ` occurrence ` — ` string `: An occurrence path from the root (O1/O4)
    - ` inertia ` — ` array ` of (` number `): point\_mass: its own moments of inertia about its center, about X, Y and Z (kg·mm²); left out: 0; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` liquid ` — ` object `: pressure: a liquid standing against the faces: the pressure grows with the depth below its surface along gravity (the study's first gravity load, else standard gravity along -Z), none above it; the load's pressure is that of the gas on it and acts on the whole faces. Its surface is given by surface or by height
        - ` density ` — ` number `: g/cm³; water by default; default: ` 1.0 `
        - ` height ` — ` number `: Or its height above the design's origin, against gravity (mm)
        - ` occurrence ` — ` string `: The occurrence path surface is in; needed when its component is placed more than once
        - ` surface ` — ` not specified `: A flat face or a plane its surface lies in, square to gravity: \{"body": "F1.b0", "face": "F1:top"\}, a construction plane "F5" or "xy"
    - ` mass ` — ` number `: point\_mass: the mass (kg), positive
    - ` moment ` — ` number \| array `: moment: its size (N·mm) about axis; remote: the moment vector (N·mm)
    - ` name ` — ` string ` (required in this object): The load's name, unique in the study
    - ` point ` — ` array ` of (` number `): remote: the point of application; point\_mass: where its center is (mm); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` pressure ` — ` number `: pressure: MPa; with liquid the pressure of the gas on it, on all the faces, 0 when left out
    - ` speed ` — ` number `: rotation: the rotation speed (rpm); aircraft: the flight speed (m/s), left out: the solved flight's
    - ` study ` — ` string `: propeller: the propeller study; aircraft: the aircraft study
    - ` type ` — ` string ` (required in this object): force: a total force (N) over faces by area, edges by length or vertices equally; pressure (MPa, positive pushing in) on faces; moment (N·mm) about axis over faces; gravity: acceleration (mm/s², default \[0, 0, -9806.65\]) on the bodies' mass, no entities; remote: force and moment at point, carried onto the faces by a distributing coupling; bearing: force (perpendicular to axis) as a cosine pressure over a cylindrical face's loaded half; rotation: every body turning steadily about axis at speed (rpm), its centrifugal force, no entities; propeller: what the air does to the blades at the operating point of the propeller study named in study, on the bodies the two studies share, no entities; that study is solved first when it is not; aircraft: what the air does to the wings, tailplanes and fins of the aircraft study (kind aerodynamics) named in study, strip by strip, on the bodies the two studies share, no entities; that study is solved first when it is not, and speed and angle give the load a flight of its own; point\_mass: a mass (kg) at point carried by the faces as a remote load is: it weighs under gravity, pulls under rotation and counts in a modal study, in every load case without being listed; enum: ` ["force", "pressure", "moment", "gravity", "remote", "bearing", "rotation", "propeller", "aircraft", "point_mass"] `
    - ` vertices ` — ` array ` of (` string `): Vertices by their topological names (V\{F1:side0\|F1:side1\|F1:top\})
        - ` Array item ` — ` string `

### Structure: ` materials `

- ` Array item ` — ` object `
    - ` body ` — ` string ` (required in this object): The body
    - ` material ` — ` string ` (required in this object): The material's id

### Structure: ` mesh `

- ` curvature ` — ` number `: Elements per 90° of a curved face's arc; default: ` 4 `
- ` growth ` — ` number `: The largest size ratio of neighboring elements (above 1); default: ` 1.3 `
- ` local ` — ` array ` of (` object `): Local sizes: faces, edges or vertices (as a support names them) or whole bodies (bodies: their uids, each one of the study's bodies) and size (mm); a whole body's size is its element size in place of max\_size
    - ` Array item ` — ` object `
- ` max_size ` — ` number `: The largest element (mm); left out: a twentieth of each body's box diagonal
- ` min_size ` — ` number `: The smallest element (mm)

### Structure: ` nonlinear `

- ` large_displacements ` — ` boolean `: Large displacements and rotations (pressures follow the deformed faces); false: small ones; default: ` true `
- ` load_case ` — ` string `: The load case applied; left out: the first, or every load when there are no load cases
- ` max_bisections ` — ` integer `: How many times a step may be halved before the study stops; default: ` 8 `; minimum: ` 0 `; maximum: ` 20 `
- ` max_iterations ` — ` integer `: Newton iterations a step may take before it is halved; default: ` 25 `; minimum: ` 1 `; maximum: ` 200 `
- ` plastic ` — ` array ` of (` object `): The plastic bodies (von Mises, isotropic hardening); the others stay elastic. An entry with neither a tangent modulus nor a curve takes its material's stress–strain curve
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body's uid
        - ` curve ` — ` array ` of (` array ` of (` number `)): A stress–strain curve instead: \[strain, stress in MPa\] points from the yield point on
            - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
                - Further nesting: see exact JSON Schema.
        - ` tangent_modulus ` — ` number `: MPa: the slope of the stress–strain line past yield (bilinear; 0: perfectly plastic)
        - ` yield_strength ` — ` number `: MPa; left out: the material's yield strength (bilinear hardening only: goes with a tangent modulus)
- ` steps ` — ` integer `: Equal load steps from nothing to the full load; default: ` 10 `; minimum: ` 1 `; maximum: ` 100 `
- ` tolerance ` — ` number `: The relative out-of-balance force a step converges to; default: ` 1e-06 `

### Structure: ` over_time `

- ` anyOf 1 ` — ` boolean `: enum: ` [false] `
- ` anyOf 2 ` — ` object `
    - ` end ` — ` number ` (required in this object): The end time (s); exclusiveMinimum: ` 0 `
    - ` start ` — ` number `: The temperature every body starts from (°C); default: ` 20 `
    - ` start_study ` — ` string `: A steady thermal study whose temperatures the bodies start from, instead of start
    - ` step ` — ` number `: A fixed time step (s); left out: chosen by an error estimate; exclusiveMinimum: ` 0 `

### Structure: ` print `

- ` bottom_layers ` — ` integer `: The bottom shell's layers; minimum: ` 0 `
- ` build_direction ` — ` array ` of (` number `): The direction the layers stack along, in the design's coordinates; its length does not matter; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` infill_density ` — ` number `: The infill density (%); minimum: ` 0 `; maximum: ` 100 `
- ` infill_pattern ` — ` string `: The infill pattern by its print settings name: its stiffness and strength follow the density by laws from the literature, a pattern with a weak direction (grid, rectilinear, line, honeycomb) by that direction's; concentric and lightning carry nothing
- ` layer_height ` — ` number `: The layer height (mm)
- ` line_width ` — ` number `: The line width (mm)
- ` shear_strength_z ` — ` number `: The shear strength along the layers (MPa); left out: an estimate, 0.6 times the material's tensile strength across the layers
- ` top_layers ` — ` integer `: The top shell's layers; minimum: ` 0 `
- ` wall_loops ` — ` integer `: The walls' lines; minimum: ` 0 `

### Structure: ` probes `

- ` Array item ` — ` object `
    - ` at ` — ` array ` of (` number `) (required in this object): The point in the design's coordinates (mm); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` name ` — ` string ` (required in this object): The probe's name, unique in the study

### Structure: ` propeller `

- ` axis ` — ` object `: An axis: a point on it and its direction (mm)
    - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` blade_start ` — ` number `: Where the blades begin (mm from the axis); left out: found; exclusiveMinimum: ` 0 `
- ` flight_speed ` — ` number `: The flight speed along the axis (m/s); 0: standing still; default: ` 0 `; minimum: ` 0 `; maximum: ` 240 `
- ` height ` — ` number `: The height above the sea (m); default: ` 0 `; minimum: ` -500 `; maximum: ` 20000 `
- ` reverse ` — ` boolean `: It turns the other way than its blades' edges tell; default: ` false `
- ` rotation_speed ` — ` number `: The rotation speed (rpm); needed to solve; minimum: ` 0 `; maximum: ` 200000 `
- ` temperature ` — ` number `: The air's temperature there (°C); default: ` 15 `; minimum: ` -90 `; maximum: ` 60 `

### Structure: ` pump `

- ` axis ` — ` object `: An axis: a point on it and its direction (mm)
    - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` liquid ` — ` object `: The liquid; left out: water at 20 °C
    - ` density ` — ` number `: other: its density (g/cm³); exclusiveMinimum: ` 0 `
    - ` temperature ` — ` number `: water: its temperature (°C); default: ` 20 `; minimum: ` 0 `; maximum: ` 100 `
    - ` type ` — ` string ` (required in this object): water: at a temperature; other: by its density and viscosity; enum: ` ["water", "other"] `
    - ` viscosity ` — ` number `: other: its kinematic viscosity (mm²/s); maximum: ` 255 `; exclusiveMinimum: ` 0 `
- ` ring_gap ` — ` number `: The gap of the wear ring at the suction opening (mm); default: ` 0.25 `; exclusiveMinimum: ` 0 `
- ` rotation_speed ` — ` number `: The rotation speed (rpm); needed to solve; minimum: ` 0 `; maximum: ` 100000 `
- ` roughness ` — ` number `: The equivalent sand roughness of the walls (mm); default: ` 0.05 `; minimum: ` 0 `
- ` throat_area ` — ` number `: The smallest section of the casing's volute (mm²); left out: a casing that suits the impeller; exclusiveMinimum: ` 0 `

### Structure: ` solver `

- ` load_steps ` — ` integer `: The load steps of a study with contacts that open and slide or with bolts (mitcad#3278); left out: 1 without friction, 4 with; minimum: ` 1 `; maximum: ` 1000 `
- ` method ` — ` string `: auto: direct when its factor fits in memory, iterative otherwise; default: ` "auto" `; enum: ` ["auto", "direct", "iterative"] `
- ` tolerance ` — ` number `: The iterative solver's relative tolerance (default 1e-10)

### Structure: ` supports `

- ` Array item ` — ` object `
    - ` along ` — ` string `: elastic: normal: along the faces' normal, they slide freely; all: alike in every direction; default: ` "normal" `; enum: ` ["normal", "all"] `
    - ` axes ` — ` array<not specified> `: displacement: the coordinate system's three axes
    - ` axial ` — ` boolean `: pin: the axial displacement held; default: ` false `
    - ` axis ` — ` object `: An axis: a point on it and its direction (mm)
        - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` axis_reference ` — ` object `: A pin's, moment's, bearing load's or rotation's axis taken from the design's geometry, so that it follows when the design changes; axis then only keeps the numbers of the pick. Give it whenever there is such geometry
        - ` occurrence ` — ` string `: The occurrence path the reference is in (O1/O4), when its component is placed more than once
        - ` reference ` — ` not specified ` (required in this object): A round face (its axis), an axis, a straight or a circular edge, in a feature's form: \{"body": "F1.b0", "face": "F1:side0"\}, \{"body": "F1.b0", "edge": "E\{F1:top\|F1:side0\}"\}, "z", "F5"
    - ` edges ` — ` array ` of (` string `): Edges by their topological names (E\{F1:top\|F1:side0\})
        - ` Array item ` — ` string `
    - ` faces ` — ` array ` of (` string `): Faces by their topological names (F1:top)
        - ` Array item ` — ` string `
    - ` frame ` — ` object `: The coordinate system the item's typed directions (and a remote load's point) are given in: a Coordinate System feature, or a component's axes where an occurrence places it; one of the two. Not for a pressure, a moment, a fixed, frictionless, pin or elastic support
        - ` coordinate_system ` — ` string `: A Coordinate System feature's uid (F12)
        - ` occurrence ` — ` string `: An occurrence path from the root (O1/O4)
    - ` name ` — ` string ` (required in this object): The support's name, unique in the study
    - ` per_area ` — ` boolean `: elastic: the stiffness is per area; default: ` false `
    - ` radial ` — ` boolean `: pin: the radial displacement held; default: ` true `
    - ` stiffness ` — ` number `: elastic: the stiffness over all the faces together (N/mm), or per area (N/mm³) with per\_area; positive
    - ` tangential ` — ` boolean `: pin: the turn about the axis held; default: ` true `
    - ` type ` — ` string ` (required in this object): fixed: every component held; displacement: the components x, y, z given (mm) along axes (three unit vectors, the global ones by default), the others free; frictionless: the faces' normal held (symmetry planes); pin: a cylindrical face about axis, radial and tangential held by default, axial free; elastic: faces resting on something that gives, with a stiffness; enum: ` ["fixed", "displacement", "frictionless", "pin", "elastic"] `
    - ` vertices ` — ` array ` of (` string `): Vertices by their topological names (V\{F1:side0\|F1:side1\|F1:top\})
        - ` Array item ` — ` string `
    - ` x ` — ` number `: displacement: along the first axis (mm); left out: free
    - ` y ` — ` number `: displacement: along the second axis (mm)
    - ` z ` — ` number `: displacement: along the third axis (mm)

### Structure: ` temperatures `

- ` reference ` — ` number `: The temperature without thermal strain (°C); default: ` 20 `
- ` study ` — ` string `: The thermal study whose temperatures it takes
- ` time ` — ` number `: The time (s) whose temperatures it takes when that study goes over time; left out: its end time
- ` uniform ` — ` number `: One temperature for every body (°C)

### Structure: ` thermal `

- ` Array item ` — ` object `
    - ` ambient ` — ` number `: convection, radiation: the fluid's or surroundings' temperature (°C)
    - ` bodies ` — ` array ` of (` string `): heat\_generation: the bodies by uid, none: every body of the study; convection and radiation: whole bodies by uid, each all its outer faces, with or instead of faces
        - ` Array item ` — ` string `
    - ` coefficient ` — ` number `: convection: W/(m²·K)
    - ` edges ` — ` array ` of (` string `): Edges by their topological names (E\{F1:top\|F1:side0\})
        - ` Array item ` — ` string `
    - ` emissivity ` — ` number `: radiation: above 0 and at most 1
    - ` faces ` — ` array ` of (` string `): Faces by their topological names (F1:top)
        - ` Array item ` — ` string `
    - ` flux ` — ` number `: heat\_flux: W/m²
    - ` name ` — ` string ` (required in this object): The condition's name, unique in the study
    - ` power ` — ` number `: heat\_generation: W/m³
    - ` temperature ` — ` number `: temperature: °C
    - ` time_table ` — ` array ` of (` array ` of (` number `)): In a study over time (over\_time) the condition's factor over time: rows of a time (s, never falling) and a factor (0 or more), linear between the rows, the first and last held before and after; two rows of one time are a jump, so 1 and 0 switch it on and off. The factor multiplies a flux, a power, a coefficient or an emissivity; a temperature goes from the starting temperature (0) to its own (1) and lets its place go while the factor stays 0. Left out: constant; maxItems: ` 1000 `
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: minimum: ` 0 `
    - ` type ` — ` string ` (required in this object): temperature: faces, edges or vertices held at temperature (°C); heat\_flux: flux (W/m², negative out) into faces; heat\_generation: power (W/m³) in bodies (none: every body of the study), no entities; convection: coefficient (W/(m²·K)) to a fluid at ambient (°C) from faces or whole bodies; radiation: emissivity (above 0, at most 1) to surroundings at ambient (°C) from faces or whole bodies; enum: ` ["temperature", "heat_flux", "heat_generation", "convection", "radiation"] `
    - ` vertices ` — ` array ` of (` string `): Vertices by their topological names (V\{F1:side0\|F1:side1\|F1:top\})
        - ` Array item ` — ` string `

### Structure: ` topology `

- ` extrusion ` — ` string ` \| ` array ` of (` number `): The result is the same along this direction
    - ` oneOf 1 ` — ` string `: enum: ` ["x", "-x", "y", "-y", "z", "-z"] `
    - ` oneOf 2 ` — ` array ` of (` number `): A vector in the design's coordinates; its length does not matter; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` filter_radius ` — ` number `: The density filter's radius (mm): the thinnest members come out about as thick, some down to half of it; left out: 1.5 voxels
- ` keep_bodies ` — ` array ` of (` string ` \| ` object `): The study's bodies kept whole: without an occurrence in every placement the study has them in
    - ` Array item ` — ` string ` \| ` object `
        - ` oneOf 1 ` — ` string `: The body's uid
        - ` oneOf 2 ` — ` object `
            - ` body ` — ` string ` (required in this object): The body's uid
            - ` occurrence ` — ` string `: The occurrence path that places it, "O1/O4"
- ` keep_faces ` — ` array ` of (` string `): More faces kept, by their topological names
    - ` Array item ` — ` string `
- ` keep_offset ` — ` number `: How far around the faces of the supports and loads the material is kept beyond the voxels the faces pass through (mm; a frictionless support's faces are not kept); left out: 0
- ` mass ` — ` number `: A target mass (kg) instead of the volume fraction
- ` max_displacement ` — ` number `: Only with target lightest: the largest displacement (mm) the loaded faces may have in any load case; left out: not limited
- ` max_iterations ` — ` integer `: The most design iterations; default: ` 200 `; minimum: ` 1 `; maximum: ` 2000 `
- ` milling ` — ` string ` \| ` array ` of (` number `): The direction a milling tool moves into the part: every void opens towards the tool
    - ` oneOf 1 ` — ` string `: enum: ` ["x", "-x", "y", "-y", "z", "-z"] `
    - ` oneOf 2 ` — ` array ` of (` number `): A vector in the design's coordinates; its length does not matter; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` min_safety_factor ` — ` number `: The lowest safety factor (yield strength over von Mises stress) the result may have: a stress constraint during the optimization (the method of moving asymptotes); needs the material's yield strength. With target lightest the factor the checked body must have; left out: 2
- ` obstacles ` — ` array ` of (` string ` \| ` object `): Bodies of the design whose volume stays empty, each where its occurrence places it (left out: its component's first placement); not a placement the study analyses
    - ` Array item ` — ` string ` \| ` object `
        - ` oneOf 1 ` — ` string `: The body's uid
        - ` oneOf 2 ` — ` object `
            - ` body ` — ` string ` (required in this object): The body's uid
            - ` occurrence ` — ` string `: The occurrence path that places it, "O1/O4"
- ` overhang ` — ` object `: 3D printing: no overhang flatter than the angle
    - ` angle ` — ` number `: The smallest angle from the build plate an overhang may have (degrees); default: ` 45 `
    - ` build ` — ` string ` \| ` array ` of (` number `) (required in this object): The build direction
        - ` oneOf 1 ` — ` string `: enum: ` ["x", "-x", "y", "-y", "z", "-z"] `
        - ` oneOf 2 ` — ` array ` of (` number `): A vector in the design's coordinates; its length does not matter; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` smoothing ` — ` integer `: Smoothing steps of the shape; default: ` 10 `; minimum: ` 0 `; maximum: ` 200 `
- ` symmetry ` — ` array ` of (` object `): Symmetry planes, at most one across each axis
    - ` Array item ` — ` object `
        - ` at ` — ` number ` (required in this object): The plane's coordinate along the axis (mm)
        - ` axis ` — ` string ` (required in this object): The axis the plane lies across; enum: ` ["x", "y", "z"] `
- ` target ` — ` string `: lightest: the least volume whose checked body has min\_safety\_factor in every load case and, when given, max\_displacement; not with volume\_fraction, mass or verify false. Left out: the stiffest shape of the target volume or mass; enum: ` ["lightest"] `
- ` threshold ` — ` number `: The density at which the shape's surface lies; default: ` 0.5 `
- ` tolerance ` — ` number `: The largest change of a density at which the design is done; default: ` 0.01 `
- ` two_sided_milling ` — ` boolean `: The tool also comes from the opposite side: every void opens towards one of the two; default: ` false `
- ` verify ` — ` boolean `: Whether the shape is checked with a static analysis after the optimization; default: ` true `
- ` volume_fraction ` — ` number `: The share of the design space's volume the result keeps (the kept regions count); default: ` 0.3 `; exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1 `
- ` voxel_size ` — ` number `: The voxels' side (mm); left out: the box in about 60 000 voxels, a whole number of them across its thinnest side. A given size that does not divide a thin side makes it thicker or thinner on the voxels: the results' design\_space tells by how much

### Structure: ` vibration `

- ` damping ` — ` number `: The share of critical damping of every mode; at a natural frequency half of it doubles the result. Usual: one piece of metal 0.002 to 0.01, bolted or riveted metal 0.02 to 0.05, printed or molded plastic 0.01 to 0.04; default: ` 0.02 `; minimum: ` 0.0001 `; maximum: ` 0.5 `
- ` from ` — ` number `: The lowest frequency (Hz); default: ` 10 `; exclusiveMinimum: ` 0 `
- ` mode_damping ` — ` array ` of (` object `): Modes with a damping of their own
    - ` Array item ` — ` object `
        - ` damping ` — ` number ` (required in this object): Its share of critical damping; minimum: ` 0.0001 `; maximum: ` 0.5 `
        - ` mode ` — ` integer ` (required in this object): 1 is the lowest; minimum: ` 1 `
- ` shaking ` — ` object ` \| ` object ` \| ` object `: What shakes the bodies (default: the loads)
    - ` anyOf 1 ` — ` object `: The study's forces, pressures and moments, all at the same frequency, each between its size and its opposite
        - ` phases ` — ` array ` of (` object `): The loads that are ahead of the others
            - ` Array item ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` type ` — ` string ` (required in this object): enum: ` ["loads"] `
    - ` anyOf 2 ` — ` object `: The supports, all together, with the same amplitude at every frequency
        - ` direction ` — ` array ` of (` number `) (required in this object): The direction the supports move in; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` motion ` — ` string `: What size is: acceleration in g, displacement in mm, speed in mm/s; default: ` "acceleration" `; enum: ` ["acceleration", "displacement", "speed"] `
        - ` size ` — ` number ` (required in this object): The amplitude: from the middle to the end of the swing; exclusiveMinimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["supports"] `
    - ` anyOf 3 ` — ` object `: The supports at random, by the power spectral density of their acceleration
        - ` direction ` — ` array ` of (` number `) (required in this object): The direction the supports move in; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` spectrum ` — ` array ` of (` array ` of (` number `)) (required in this object): \[frequency (Hz), density (g²/Hz)\] with rising frequencies, straight lines between them on logarithmic scales; its ends are the study's range; minItems: ` 2 `; maxItems: ` 200 `
            - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
                - Further nesting: see exact JSON Schema.
        - ` type ` — ` string ` (required in this object): enum: ` ["random"] `
- ` to ` — ` number `: The highest frequency (Hz); default: ` 1000 `; exclusiveMinimum: ` 0 `

### Structure: ` wind_turbine `

- ` axis ` — ` object `: An axis: a point on it and its direction (mm)
    - ` direction ` — ` array ` of (` number `) (required in this object): Its direction; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `) (required in this object): A point on the axis; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` blade_start ` — ` number `: Where the blades begin (mm from the axis); left out: found; exclusiveMinimum: ` 0 `
- ` height ` — ` number `: The height above the sea (m); default: ` 0 `; minimum: ` -500 `; maximum: ` 20000 `
- ` reverse ` — ` boolean `: It turns the other way than its blades' edges tell; default: ` false `
- ` rotation_speed ` — ` number `: The rotation speed (rpm); needed to solve; the results name the best one; minimum: ` 0 `; maximum: ` 200000 `
- ` temperature ` — ` number `: The air's temperature there (°C); default: ` 15 `; minimum: ` -90 `; maximum: ` 60 `
- ` wind_from_other_side ` — ` boolean `: The wind comes from the other side than the one from which it gives the rotor more power; default: ` false `
- ` wind_speed ` — ` number `: The wind along the axis (m/s); needed to solve; minimum: ` 0 `; maximum: ` 100 `

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "Body1"
    ],
    "cmd": "add_simulation_study",
    "loads": [
      {
        "faces": [
          "F1:side1"
        ],
        "force": [
          0,
          0,
          -100
        ],
        "name": "Tip",
        "type": "force"
      }
    ],
    "mesh": {
      "max_size": 2.5
    },
    "name": "Bracket",
    "supports": [
      {
        "faces": [
          "F1:side3"
        ],
        "name": "Wall",
        "type": "fixed"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a simulation study of bodies of the design: their supports, loads, load cases, material overrides and mesh and solver settings, kept with the design. One undo step that recomputes nothing. Result: name. Its reference: model_reference {\"command\": \"add_simulation_study\"}.",
  "examples": [
    {
      "bodies": [
        "Body1"
      ],
      "cmd": "add_simulation_study",
      "loads": [
        {
          "faces": [
            "F1:side1"
          ],
          "force": [
            0,
            0,
            -100
          ],
          "name": "Tip",
          "type": "force"
        }
      ],
      "mesh": {
        "max_size": 2.5
      },
      "name": "Bracket",
      "supports": [
        {
          "faces": [
            "F1:side3"
          ],
          "name": "Wall",
          "type": "fixed"
        }
      ]
    }
  ],
  "properties": {
    "aerodynamics": {
      "additionalProperties": false,
      "description": "An aircraft study's aircraft, its flight and its mass; the whole object replaces the study's. A body named here that the study does not have joins it; the study's other bodies (a battery, a motor) count in the mass",
      "properties": {
        "added_masses": {
          "description": "Masses that are not modeled",
          "items": {
            "additionalProperties": false,
            "properties": {
              "at": {
                "description": "Its place in the design (mm)",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "mass": {
                "description": "kg",
                "exclusiveMinimum": 0,
                "type": "number"
              },
              "name": {
                "description": "What it is: a battery, a motor",
                "type": "string"
              }
            },
            "required": [
              "name",
              "mass",
              "at"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "center_of_gravity": {
          "description": "The center of gravity in the design (mm); left out: from the masses",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "controls": {
          "description": "The control surfaces, each with bodies of its own, or a part of its surface given by from, to and hinge; on a linked surface, what is left out of one named as the wing's own is the wing's",
          "items": {
            "additionalProperties": false,
            "properties": {
              "bodies": {
                "description": "Its bodies: one, or the left and the right one",
                "items": {
                  "description": "A body by uid or name, or with the occurrence that places it",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "type": "array"
              },
              "from": {
                "description": "Where it begins, from the root (0) to the tip (1)",
                "maximum": 1,
                "minimum": 0,
                "type": "number"
              },
              "hinge": {
                "description": "The hinge's place along the chord (0.3 to 0.98), or 0 when the whole section turns",
                "maximum": 1,
                "minimum": 0,
                "type": "number"
              },
              "kind": {
                "description": "What it does; a rudder is on a fin, the others are not. The flaps on both halves go down together, and stay up in a test flight",
                "enum": [
                  "elevator",
                  "aileron",
                  "rudder",
                  "flap"
                ],
                "type": "string"
              },
              "name": {
                "description": "Its name, unique in the study",
                "type": "string"
              },
              "surface": {
                "description": "The name of the surface it is on",
                "type": "string"
              },
              "to": {
                "description": "Where it ends",
                "maximum": 1,
                "minimum": 0,
                "type": "number"
              }
            },
            "required": [
              "name",
              "kind",
              "surface"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "extra_drag_area": {
          "default": 0,
          "description": "The drag of what is not modeled as an area (mm²): a landing gear, wires",
          "minimum": 0,
          "type": "number"
        },
        "forward": {
          "description": "The direction of flight in the design; left out: found from the bodies",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "fuselage": {
          "description": "The fuselage's bodies",
          "items": {
            "description": "A body by uid or name, or with the occurrence that places it",
            "type": [
              "string",
              "object"
            ]
          },
          "type": "array"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m)",
          "maximum": 20000,
          "minimum": -500,
          "type": "number"
        },
        "mass": {
          "description": "The whole flying aircraft's mass (kg); left out: the bodies' by their materials and the added masses",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "rough_surface": {
          "default": false,
          "description": "The skin is rough from the nose on, as a 3D printed one",
          "type": "boolean"
        },
        "speed": {
          "description": "The speed of the results (m/s); left out: the flight with the highest lift-to-drag ratio",
          "exclusiveMinimum": 0,
          "maximum": 100,
          "type": "number"
        },
        "surfaces": {
          "description": "The wings, tailplanes and fins; at least one wing",
          "items": {
            "additionalProperties": false,
            "properties": {
              "bodies": {
                "description": "Its bodies, without its control surfaces; left out with wing: the linked wing's bodies are found by themselves",
                "items": {
                  "description": "A body by uid or name, or with the occurrence that places it",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "type": "array"
              },
              "mirror": {
                "default": false,
                "description": "Only one half is modeled; the other is its mirror image",
                "type": "boolean"
              },
              "name": {
                "description": "Its name, unique in the study",
                "type": "string"
              },
              "role": {
                "description": "What it is",
                "enum": [
                  "wing",
                  "tailplane",
                  "fin"
                ],
                "type": "string"
              },
              "section": {
                "description": "A table of its section's lift, drag and moment coefficients; left out: from the outlines by section_source",
                "items": {
                  "additionalProperties": false,
                  "properties": {
                    "angle": {
                      "description": "The angle of attack (degrees)",
                      "type": "number"
                    },
                    "drag": {
                      "description": "The drag coefficient",
                      "type": "number"
                    },
                    "lift": {
                      "description": "The lift coefficient",
                      "type": "number"
                    },
                    "moment": {
                      "description": "The moment coefficient about the quarter chord, nose up positive (default 0)",
                      "type": "number"
                    },
                    "reynolds": {
                      "description": "The Reynolds number",
                      "type": "number"
                    }
                  },
                  "required": [
                    "reynolds",
                    "angle",
                    "lift",
                    "drag"
                  ],
                  "type": "object"
                },
                "type": "array"
              },
              "section_source": {
                "description": "What gives its sections' data from the outlines: the trained section model (left out: a wing's) or an estimate by formulas (left out: a tailplane's and a fin's)",
                "enum": [
                  "model",
                  "estimate"
                ],
                "type": "string"
              },
              "stations": {
                "description": "Values typed over the ones read off the bodies",
                "items": {
                  "additionalProperties": false,
                  "properties": {
                    "at": {
                      "description": "The place from the root (0) to the tip (1)",
                      "maximum": 1,
                      "minimum": 0,
                      "type": "number"
                    },
                    "chord": {
                      "description": "The chord there (mm)",
                      "type": "number"
                    },
                    "twist": {
                      "description": "The twist there (degrees, nose up positive)",
                      "type": "number"
                    }
                  },
                  "required": [
                    "at"
                  ],
                  "type": "object"
                },
                "type": "array"
              },
              "wing": {
                "additionalProperties": false,
                "description": "The Wing or the Wing Structure it is linked to, by uid or name: its stations, twist, dihedral and sections are the evaluated wing's instead of read off the bodies, a structure's parts are its bodies and the structure's ailerons and flaps the aircraft's",
                "properties": {
                  "controls": {
                    "default": true,
                    "description": "The structure's control surfaces are the aircraft's; one of controls with the same name takes its place value by value",
                    "type": "boolean"
                  },
                  "feature": {
                    "description": "The Wing or the Wing Structure, by uid or name",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The placement of its component (O1/O4); left out: the first",
                    "type": "string"
                  }
                },
                "required": [
                  "feature"
                ],
                "type": [
                  "string",
                  "object",
                  "null"
                ]
              }
            },
            "required": [
              "name",
              "role"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "target_margin": {
          "default": 0.1,
          "description": "The stability margin wanted, by the mean chord: the results say which added mass to move how far for it; changing it keeps the results current",
          "maximum": 0.5,
          "minimum": 0,
          "type": "number"
        },
        "temperature": {
          "default": 15,
          "description": "The air's temperature there (°C)",
          "maximum": 60,
          "minimum": -90,
          "type": "number"
        },
        "up": {
          "description": "The direction up in the design; left out: found from the bodies",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "type": "object"
    },
    "airflow": {
      "additionalProperties": false,
      "description": "The incoming flow of a study of kind airflow, External Flow in the app; the whole object replaces the study's, each value left out takes its default",
      "properties": {
        "cell_size": {
          "description": "The cells' size at the bodies (mm) in place of the detail's",
          "type": "number"
        },
        "detail": {
          "default": "normal",
          "description": "The cells across the bodies' middle dimension: 40, 64 or 100",
          "enum": [
            "quick",
            "normal",
            "fine"
          ],
          "type": "string"
        },
        "direction": {
          "default": [
            1,
            0,
            0
          ],
          "description": "Where the flow goes to, in the design's coordinates; its length does not matter",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "fluid": {
          "default": "air",
          "description": "What flows: air, water, or a fluid by its density and viscosity",
          "oneOf": [
            {
              "enum": [
                "air",
                "water"
              ],
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "density": {
                  "description": "kg/m³",
                  "type": "number"
                },
                "viscosity": {
                  "description": "Pa·s",
                  "type": "number"
                }
              },
              "required": [
                "density",
                "viscosity"
              ],
              "type": "object"
            }
          ]
        },
        "ground": {
          "description": "The gap from the bodies down to a ground that moves with the flow (mm); left out: none",
          "type": "number"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m), which thins the air",
          "type": "number"
        },
        "speed": {
          "default": 10,
          "description": "The flow's speed (m/s); at most 0.3 times the speed of sound",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "temperature": {
          "default": 15,
          "description": "The air's or the water's temperature (°C)",
          "type": "number"
        }
      },
      "type": "object"
    },
    "auto_contacts": {
      "default": true,
      "description": "Whether touching faces are found again when the study's bodies or contact tolerance change",
      "type": "boolean"
    },
    "bodies": {
      "description": "The study's bodies by uid (F1.b0) or name",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "bolts": {
      "description": "Bolts preloaded before the loads: the solve's first case is the preload, every load case follows it with the bolts locked; each given list replaces the study's",
      "items": {
        "additionalProperties": false,
        "properties": {
          "automatic": {
            "default": false,
            "description": "Found by find_simulation_bolts (mitcad#3355): a fresh finding updates its section and size or drops it",
            "type": "boolean"
          },
          "body": {
            "description": "body: the bolt body's uid",
            "type": "string"
          },
          "bolt": {
            "description": "body: a bolt body of the study with a pretension section across its shank; connector: a bolt between two holes' faces with no modeled bolt",
            "enum": [
              "body",
              "connector"
            ],
            "type": "string"
          },
          "diameter": {
            "description": "connector: the bolt's stressed diameter (mm)",
            "type": "number"
          },
          "ends": {
            "description": "connector: the faces of each end by their topological names: the hole's wall at the head and at the nut (one hole through every part: its wall in both), over which a head and a nut 1.5 diameters across press; or faces no larger than the head, pressed evenly all over",
            "items": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "force": {
            "description": "preload force: N",
            "type": "number"
          },
          "material": {
            "description": "connector: a material id of the design; left out: steel (210000 MPa)",
            "type": "string"
          },
          "name": {
            "description": "The bolt's name, unique in the study",
            "type": "string"
          },
          "nominal": {
            "additionalProperties": false,
            "description": "A found bolt's nominal size",
            "properties": {
              "designation": {
                "description": "The size as people read it (M5x20, M8x1.25)",
                "type": "string"
              },
              "diameter": {
                "description": "The nominal diameter (mm)",
                "type": "number"
              },
              "length": {
                "description": "A library fastener's nominal length (mm)",
                "type": "number"
              },
              "pitch": {
                "description": "The thread's pitch (mm)",
                "type": "number"
              },
              "source": {
                "description": "library: an inserted library fastener; thread: a body with a modeled thread",
                "enum": [
                  "library",
                  "thread"
                ],
                "type": "string"
              }
            },
            "required": [
              "source",
              "designation",
              "diameter",
              "pitch"
            ],
            "type": "object"
          },
          "preload": {
            "description": "force: the bolt's tension after the preload (force, N); shortening: across the section, or of a connector's free length (shortening, mm)",
            "enum": [
              "force",
              "shortening"
            ],
            "type": "string"
          },
          "section": {
            "additionalProperties": false,
            "description": "body: the pretension section, a plane through origin across direction (along the shank); left out: the middle of the body's longest outer cylindrical face",
            "properties": {
              "direction": {
                "description": "Along the shank",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "origin": {
                "description": "A point on the section (mm)",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "origin",
              "direction"
            ],
            "type": "object"
          },
          "shortening": {
            "description": "preload shortening: mm",
            "type": "number"
          },
          "suppressed": {
            "default": false,
            "description": "Kept, left out of the solve",
            "type": "boolean"
          }
        },
        "required": [
          "name",
          "bolt",
          "preload"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "cmd": {
      "const": "add_simulation_study"
    },
    "contact_tolerance": {
      "default": 0.1,
      "description": "The distance (mm) within which faces of different bodies count as touching",
      "type": "number"
    },
    "contacts": {
      "description": "Contacts between the bodies; each given list replaces the study's",
      "items": {
        "additionalProperties": false,
        "properties": {
          "automatic": {
            "default": false,
            "description": "Found by the detection",
            "type": "boolean"
          },
          "friction": {
            "description": "A friction contact's coefficient of friction (not negative)",
            "type": "number"
          },
          "itself": {
            "description": "In a nonlinear study, instead of sides: the uid of a study body that touches itself with every outer face it has when the study is solved; not bonded",
            "type": "string"
          },
          "name": {
            "description": "The contact's name, unique in the study",
            "type": "string"
          },
          "sides": {
            "description": "The faces of each side by their topological names, each side on one body; the same faces on both sides of a nonlinear study's contact: the body touches itself there; left out with itself",
            "items": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "suppressed": {
            "default": false,
            "description": "Kept as a row, not used in the solve",
            "type": "boolean"
          },
          "tolerance": {
            "description": "mm; left out: the study's contact_tolerance",
            "type": "number"
          },
          "type": {
            "default": "bonded",
            "description": "bonded: the sides move together; separating: they may open, and do not slide while touching; frictionless: they may open and slide freely; friction: they may open, and slide once the friction (friction times the pressure) gives way (mitcad#3278)",
            "enum": [
              "bonded",
              "separating",
              "frictionless",
              "friction"
            ],
            "type": "string"
          }
        },
        "required": [
          "name"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "convergence": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "additionalProperties": false,
          "properties": {
            "max_solves": {
              "default": 5,
              "maximum": 10,
              "minimum": 2,
              "type": "integer"
            },
            "probe": {
              "description": "The point (mm) a watched probe reads",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "refinement": {
              "default": "global",
              "description": "Refine every element, or where the estimated error is large",
              "enum": [
                "global",
                "local"
              ],
              "type": "string"
            },
            "tolerance": {
              "default": 0.02,
              "description": "Converged when the watched value changes less than this share between two solves",
              "type": "number"
            },
            "watch": {
              "default": "max_von_mises",
              "description": "The result whose change decides convergence",
              "enum": [
                "max_von_mises",
                "max_displacement",
                "probe"
              ],
              "type": "string"
            }
          },
          "type": "object"
        }
      ],
      "description": "A static study's mesh convergence: true for the defaults, false to turn it off, or its settings"
    },
    "cooling": {
      "additionalProperties": false,
      "description": "A cooling study's heat, air, fans and vents; the whole object replaces the study's, each value left out takes its default. The bodies conduct by their materials",
      "properties": {
        "ambient": {
          "default": 20,
          "description": "The temperature of the surrounding air and of the walls and things around (°C)",
          "type": "number"
        },
        "cell_size": {
          "description": "The cells' size at the bodies (mm) in place of the detail's; a gap between fins needs four",
          "type": "number"
        },
        "detail": {
          "default": "normal",
          "description": "The cells across the bodies' middle dimension: 40, 64 or 100",
          "enum": [
            "quick",
            "normal",
            "fine"
          ],
          "type": "string"
        },
        "down": {
          "default": [
            0,
            0,
            -1
          ],
          "description": "Where things fall to, in the design's coordinates; warm air rises the other way",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "emissivities": {
          "description": "The share of a black surface's heat bodies radiate; a body left out has 0.2 when its material is a metal, else 0.9",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body, by uid or name",
                "type": "string"
              },
              "emissivity": {
                "description": "Bare metal 0.05 to 0.3, anodized or painted 0.8 to 0.95",
                "maximum": 1,
                "minimum": 0,
                "type": "number"
              }
            },
            "required": [
              "body",
              "emissivity"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "fans": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "curve": {
                "description": "Its curve: rows of a flow (m³/h) and the pressure there (Pa), the flow rising, the pressure not; or study in its place",
                "items": {
                  "items": {
                    "minimum": 0,
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "minItems": 2,
                "type": "array"
              },
              "face": {
                "description": "The flat face it blows through, by name; what lies behind it in its body is opened",
                "type": "string"
              },
              "inward": {
                "default": false,
                "description": "It blows into the face, not out of it",
                "type": "boolean"
              },
              "name": {
                "description": "Its name, no other fan's or vent's of the study",
                "type": "string"
              },
              "occurrence": {
                "description": "The placement of the face's body when the study has it in several (O1/O4); left out: the first",
                "type": "string"
              },
              "study": {
                "description": "The fan study that gives the curve, in place of curve",
                "type": "string"
              }
            },
            "required": [
              "name",
              "face"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "heat": {
          "description": "The bodies that are heated or held at a temperature; at least one is needed to solve",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body, by uid or name",
                "type": "string"
              },
              "occurrence": {
                "description": "Its placement when the study has it in several (O1/O4); left out: each of them",
                "type": "string"
              },
              "power": {
                "description": "The heat made evenly in it (W)",
                "type": "number"
              },
              "temperature": {
                "description": "Held at this temperature (°C) in place of a heat",
                "type": "number"
              }
            },
            "required": [
              "body"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m), which thins the air",
          "type": "number"
        },
        "vents": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "face": {
                "description": "The flat face with the holes, by name; what lies behind it in its body is opened",
                "type": "string"
              },
              "name": {
                "description": "Its name, no other fan's or vent's of the study",
                "type": "string"
              },
              "occurrence": {
                "description": "The placement of the face's body when the study has it in several (O1/O4); left out: the first",
                "type": "string"
              },
              "open": {
                "description": "The open share of the face",
                "exclusiveMinimum": 0,
                "maximum": 1,
                "type": "number"
              }
            },
            "required": [
              "name",
              "face",
              "open"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "wind": {
          "additionalProperties": false,
          "description": "A steady wind; left out: still air, which rises by its own warmth",
          "properties": {
            "direction": {
              "description": "Where it blows to, in the design's coordinates; its length does not matter",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "speed": {
              "description": "m/s",
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "required": [
            "direction",
            "speed"
          ],
          "type": "object"
        }
      },
      "type": "object"
    },
    "drop": {
      "additionalProperties": false,
      "description": "A drop test's fall on a hard floor or a hard ball's knock, solved in time; the whole object replaces the study's. It needs a height or a speed, and each body's material its density. A falling study takes no supports, and no drop study uses its loads",
      "properties": {
        "ball": {
          "additionalProperties": false,
          "description": "A hard ball that strikes the bodies, which rest; left out: the bodies fall",
          "properties": {
            "at": {
              "additionalProperties": false,
              "description": "The one face, edge or corner it hits, in its middle",
              "properties": {
                "edges": {
                  "items": {
                    "type": "string"
                  },
                  "maxItems": 1,
                  "type": "array"
                },
                "faces": {
                  "items": {
                    "type": "string"
                  },
                  "maxItems": 1,
                  "type": "array"
                },
                "vertices": {
                  "items": {
                    "type": "string"
                  },
                  "maxItems": 1,
                  "type": "array"
                }
              },
              "type": "object"
            },
            "diameter": {
              "description": "mm; left out: a steel ball's of that mass",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "direction": {
              "description": "The way it flies; left out: square into the surface",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "mass": {
              "description": "kg",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "point": {
              "description": "The point (mm) it flies towards; with a face the face's nearest point to it",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "mass"
          ],
          "type": "object"
        },
        "bodies": {
          "description": "What bodies do past their elastic limit where it is not their material's own: by default a body yields along its material's stress-strain curve and breaks at its elongation at break, and one without a curve stays elastic",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body's uid",
                "type": "string"
              },
              "breaking_strain": {
                "description": "The plastic strain it breaks at",
                "exclusiveMinimum": 0,
                "type": "number"
              },
              "curve": {
                "description": "Its own stress-strain curve: [strain, stress in MPa] from the yield point on",
                "items": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "elastic": {
                "default": false,
                "description": "It stays elastic",
                "type": "boolean"
              },
              "never_breaks": {
                "default": false,
                "description": "It does not break, whatever its material gives",
                "type": "boolean"
              },
              "rate": {
                "additionalProperties": false,
                "description": "How fast straining strengthens it (Johnson and Cook); left out: not at all",
                "properties": {
                  "coefficient": {
                    "description": "The share the yield stress grows by for each e-fold of the strain rate",
                    "minimum": 0,
                    "type": "number"
                  },
                  "reference": {
                    "default": 0.001,
                    "description": "The strain rate its curve was measured at (1/s)",
                    "exclusiveMinimum": 0,
                    "type": "number"
                  }
                },
                "required": [
                  "coefficient"
                ],
                "type": "object"
              },
              "tangent_modulus": {
                "description": "The slope past yield (MPa; 0: perfectly plastic)",
                "minimum": 0,
                "type": "number"
              },
              "yield_strength": {
                "description": "MPa, with a tangent modulus; left out: the material's",
                "exclusiveMinimum": 0,
                "type": "number"
              }
            },
            "required": [
              "body"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "direction": {
          "description": "The way down to the floor; left out: -Z, or as first tells",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "first": {
          "additionalProperties": false,
          "description": "The one face, edge or corner that hits the floor first, instead of a direction: square onto a face, the center of mass above an edge or a corner. With a ball: what lies on the floor (without it and a direction there is no floor)",
          "properties": {
            "edges": {
              "items": {
                "type": "string"
              },
              "maxItems": 1,
              "type": "array"
            },
            "faces": {
              "items": {
                "type": "string"
              },
              "maxItems": 1,
              "type": "array"
            },
            "vertices": {
              "items": {
                "type": "string"
              },
              "maxItems": 1,
              "type": "array"
            }
          },
          "type": "object"
        },
        "frames": {
          "default": 40,
          "description": "The moments kept",
          "maximum": 400,
          "minimum": 1,
          "type": "integer"
        },
        "friction": {
          "default": 0.3,
          "description": "The coefficient of friction on the floor and between bodies without a contact of their own",
          "minimum": 0,
          "type": "number"
        },
        "height": {
          "description": "The height the bodies, or the ball, fall from (mm)",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "mass_scaling": {
          "description": "Elements that need a shorter time step than this (s) are made heavier, which solves faster and less exactly; left out: no mass is added",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "speed": {
          "description": "The speed at the impact (m/s, at most 1000), instead of a height",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "time": {
          "description": "The time solved (s); left out: found from the size, the speed and the materials, and ended when the impact is over",
          "exclusiveMinimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    },
    "eigen": {
      "additionalProperties": false,
      "description": "A modal or buckling study's settings; left out: the defaults",
      "properties": {
        "load_case": {
          "description": "Modal: the load case that prestresses it; buckling: the one that buckles it (default its first)",
          "type": "string"
        },
        "max_frequency": {
          "description": "Modal: every mode up to this frequency (Hz) instead of a number of modes",
          "type": "number"
        },
        "min_frequency": {
          "description": "Modal: the frequency range's lowest frequency (Hz, default 0; needs max_frequency)",
          "type": "number"
        },
        "modes": {
          "description": "How many modes (modal, default 8) or load multipliers (buckling, default 4)",
          "maximum": 200,
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "fan": {
      "additionalProperties": false,
      "description": "A fan study's operating point and what may be set right about the fan found; the whole object replaces the study's. The study needs the rotor and its housing, a blower's lid too",
      "properties": {
        "axis": {
          "additionalProperties": false,
          "description": "An axis: a point on it and its direction (mm)",
          "properties": {
            "direction": {
              "description": "Its direction",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "description": "A point on the axis",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "origin",
            "direction"
          ],
          "type": "object"
        },
        "gap": {
          "description": "The gap (mm) round an axial rotor's tips, or at the inlet of a blower's wheel; left out: read off the housing",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m)",
          "maximum": 20000,
          "minimum": -500,
          "type": "number"
        },
        "reverse": {
          "default": false,
          "description": "It turns the other way than found",
          "type": "boolean"
        },
        "rotation_speed": {
          "description": "The rotation speed (rpm); needed to solve",
          "maximum": 200000,
          "minimum": 0,
          "type": "number"
        },
        "temperature": {
          "default": 15,
          "description": "The air's temperature there (°C)",
          "maximum": 60,
          "minimum": -90,
          "type": "number"
        }
      },
      "type": "object"
    },
    "fatigue": {
      "additionalProperties": false,
      "description": "A fatigue study's static study, how its loads repeat and what makes the part weaker than the material's smooth specimen; the whole object replaces the study's, each value left out takes its default. A fatigue study has no bodies, supports, loads or mesh of its own",
      "properties": {
        "criterion": {
          "default": "signed_von_mises",
          "description": "The stress that is counted: the von Mises stress, tension where the mean of the normal stresses pulls and compression where it presses, or the principal stress largest in size",
          "enum": [
            "signed_von_mises",
            "largest_principal"
          ],
          "type": "string"
        },
        "diameter": {
          "description": "The diameter of the loaded section (mm), for the size's effect; left out: not counted",
          "exclusiveMinimum": 0,
          "maximum": 254,
          "type": "number"
        },
        "events": {
          "description": "The load cycles; the damage of all of them adds up, counted as if they took turns. At least one is needed to solve",
          "items": {
            "properties": {
              "cycles": {
                "description": "How many times: cycles, or passes of a history",
                "exclusiveMinimum": 0,
                "type": "number"
              },
              "factors": {
                "description": "history: what the load case is multiplied by, in time order",
                "items": {
                  "type": "number"
                },
                "type": "array"
              },
              "file": {
                "description": "history: the name of the file the factors came from",
                "type": "string"
              },
              "load_case": {
                "description": "The static study's load case, every load of which comes and goes together (for one that stays on: between a case with all loads and one with only that); left out: its only one",
                "type": "string"
              },
              "name": {
                "description": "What happens: a start, a braking",
                "type": "string"
              },
              "other": {
                "description": "between: the other load case",
                "type": "string"
              },
              "ratio": {
                "description": "ratio: the lowest load over the highest",
                "exclusiveMaximum": 1,
                "type": "number"
              },
              "type": {
                "description": "reversed: the load case one way and the other; zero_to_full: from no load to the load case; ratio: from the load case to ratio times it; between: from one load case to another; history: factors of the load case one after another, counted by the rainflow method",
                "enum": [
                  "reversed",
                  "zero_to_full",
                  "ratio",
                  "between",
                  "history"
                ],
                "type": "string"
              }
            },
            "required": [
              "cycles",
              "type"
            ],
            "type": "object"
          },
          "maxItems": 50,
          "type": "array"
        },
        "finish": {
          "default": "machined",
          "description": "The surface finish",
          "enum": [
            "polished",
            "ground",
            "machined",
            "hot_rolled",
            "as_forged"
          ],
          "type": "string"
        },
        "frequency": {
          "description": "Of a vibration study: the frequency its stress is taken at (Hz); left out: that of its largest stress",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "loading": {
          "default": "axial",
          "description": "The kind of loading of the critical section; axial is the careful choice up to 34 mm thick, over that bending with its diameter",
          "enum": [
            "bending",
            "axial",
            "torsion"
          ],
          "type": "string"
        },
        "mean_stress": {
          "default": "goodman",
          "description": "How a mean tension lowers what the part stands",
          "enum": [
            "goodman",
            "gerber",
            "soderberg",
            "none"
          ],
          "type": "string"
        },
        "notch": {
          "default": 1,
          "description": "The fatigue notch factor of a notch that is not modeled; divides the curve",
          "maximum": 10,
          "minimum": 1,
          "type": "number"
        },
        "reliability": {
          "default": 99,
          "description": "The share of parts that stand the endurance limit (%); fewer live as long as told at short lives",
          "enum": [
            50,
            90,
            95,
            99,
            99.9,
            99.99
          ],
          "type": "number"
        },
        "study": {
          "description": "The static study whose stresses repeat, or the vibration study whose stress swings (its load cycles are reversed); it is solved first when its results are not current",
          "type": "string"
        }
      },
      "type": "object"
    },
    "flight": {
      "additionalProperties": false,
      "description": "How an aircraft study's test flight starts; the whole object replaces the study's and changing it keeps the results current",
      "properties": {
        "height": {
          "default": 30,
          "description": "The start height over the ground (m)",
          "exclusiveMinimum": 0,
          "maximum": 1000,
          "type": "number"
        },
        "propeller": {
          "description": "The solved propeller study whose propeller pulls the aircraft, at its place in the design; left out: a glider",
          "type": "string"
        },
        "speed": {
          "description": "The start speed through the air (m/s); left out: the speed at which the aircraft balances hands off",
          "exclusiveMinimum": 0,
          "maximum": 100,
          "type": "number"
        },
        "throttle": {
          "default": 0,
          "description": "The throttle at the start: the share of the propeller study's rotation speed",
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "wind_direction": {
          "default": 0,
          "description": "Where the wind blows from, in degrees clockwise from the start heading: 0 a head wind, 90 from the right",
          "maximum": 360,
          "minimum": -360,
          "type": "number"
        },
        "wind_speed": {
          "default": 0,
          "description": "The wind 2 m over the ground (m/s); it grows with the height",
          "maximum": 100,
          "minimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    },
    "idealisations": {
      "description": "Bodies of a static study modeled as beams (along their long axis, their section the body cut across its middle) or shells (on their mid-surface, of the given thickness) instead of solids; the list given replaces the study's, an empty one makes every body solid again",
      "items": {
        "additionalProperties": false,
        "properties": {
          "as": {
            "description": "beam: a member along the body's long axis; shell: a shell on its mid-surface",
            "enum": [
              "beam",
              "shell"
            ],
            "type": "string"
          },
          "body": {
            "description": "The body's uid, one of the study's bodies",
            "type": "string"
          },
          "elements": {
            "default": 10,
            "description": "beam: the elements it is divided into",
            "maximum": 100,
            "minimum": 1,
            "type": "integer"
          },
          "pinned": {
            "default": false,
            "description": "beam: its ends pinned (no bending moment into its joints); an end at a joint of BUILD is joined as that joint says instead",
            "type": "boolean"
          },
          "thickness": {
            "description": "shell: the thickness (mm); left out or 0 for a sheet metal body, which takes its Sheet Rules' thickness",
            "type": "number"
          }
        },
        "required": [
          "body",
          "as"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "infill": {
      "description": "A print strength study's infill optimization: the wall loops and the infill in zones that make the part stiffest for its loads at the mass its own print has, or the lightest print that carries them (target lightest). Takes a study of one body without gravity. true: the defaults (or the settings it has); false: off; the whole object replaces the study's",
      "oneOf": [
        {
          "type": "boolean"
        },
        {
          "additionalProperties": false,
          "properties": {
            "cap": {
              "default": 70,
              "description": "The highest infill density (%)",
              "type": "number"
            },
            "floor": {
              "default": 10,
              "description": "The lowest infill density (%)",
              "type": "number"
            },
            "levels": {
              "default": 3,
              "description": "The densities the infill is printed in",
              "maximum": 5,
              "minimum": 2,
              "type": "integer"
            },
            "max_displacement": {
              "description": "Only with target lightest: the largest displacement (mm) the loaded faces may have in any load case; left out: not limited",
              "type": "number"
            },
            "max_iterations": {
              "default": 100,
              "description": "The most design iterations per wall loop count",
              "maximum": 1000,
              "minimum": 1,
              "type": "integer"
            },
            "member_size": {
              "description": "The smallest member (mm); left out: twice the line width",
              "type": "number"
            },
            "min_safety_factor": {
              "description": "Only with target lightest: the lowest safety factor the print may have; left out: 2",
              "type": "number"
            },
            "target": {
              "description": "What it aims at",
              "oneOf": [
                {
                  "description": "The stiffest print: the mean infill density aimed at with the study's own wall loops (%), with the shell the mass kept; left out: the study's infill density",
                  "type": "number"
                },
                {
                  "description": "The lightest print whose material and layer adhesion safety factors reach min_safety_factor in every load case and, when given, whose loaded faces keep within max_displacement",
                  "enum": [
                    "lightest"
                  ],
                  "type": "string"
                }
              ]
            },
            "voxel_size": {
              "description": "The voxels' side (mm); left out: the box in about 60 000 voxels",
              "type": "number"
            },
            "wall_loops": {
              "description": "The fewest and the most wall loops tried; the same twice keeps them; left out: the study's own count to twice it",
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "type": "object"
        }
      ]
    },
    "kind": {
      "description": "The analysis (default static): linear static, modal, buckling, thermal, thermal stress, nonlinear, topology (Topology Optimization in the app), print strength, a propeller's performance, what a wind turbine's rotor takes from the wind, a fan's pressure over its flow (axial, ducted or a blower, with its housing), airflow: the flow of air, water or another fluid around the bodies (External Flow in the app), a pump impeller's performance, how a fixed-wing aircraft flies (aerodynamics; Aircraft in the app), the fatigue of a static study's bodies under repeated loads, the vibration of the bodies over a range of frequencies (a harmonic response or a random vibration), a drop (Drop Test in the app): the bodies fall on a floor or are struck by a ball, or the temperatures of bodies cooled by still or moving air",
      "enum": [
        "static",
        "modal",
        "buckling",
        "thermal",
        "thermal_stress",
        "nonlinear",
        "topology",
        "print_strength",
        "propeller",
        "wind_turbine",
        "fan",
        "airflow",
        "pump",
        "aerodynamics",
        "fatigue",
        "vibration",
        "drop",
        "cooling"
      ],
      "type": "string"
    },
    "load_cases": {
      "description": "Load cases: loads with factors; none: one case of every load",
      "items": {
        "additionalProperties": false,
        "properties": {
          "loads": {
            "description": "[load name, factor] pairs",
            "items": {
              "maxItems": 2,
              "minItems": 2,
              "prefixItems": [
                {
                  "type": "string"
                },
                {
                  "type": "number"
                }
              ],
              "type": "array"
            },
            "type": "array"
          },
          "name": {
            "description": "The case's name",
            "type": "string"
          }
        },
        "required": [
          "name",
          "loads"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "loads": {
      "description": "The loads",
      "items": {
        "additionalProperties": false,
        "properties": {
          "acceleration": {
            "description": "gravity: mm/s²",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "angle": {
            "description": "aircraft: the angle of attack (degrees), left out: the solved flight's",
            "type": "number"
          },
          "area": {
            "additionalProperties": false,
            "description": "force, pressure: the part of the faces the load acts on: profiles of a sketch that lies on them. faces may then be left out: they are those the profiles lie on. A total force is spread over the area; the mesh is finer there unless the study gives the faces a size. In place of sketch and regions an outline: what a load keeps when its sketch went with its component's features",
            "properties": {
              "occurrence": {
                "description": "The occurrence path of the sketch; needed when its component is placed more than once",
                "type": "string"
              },
              "outline": {
                "additionalProperties": false,
                "description": "In place of a sketch: closed curves on a plane, in the coordinates of the component occurrence places (the design's without one)",
                "properties": {
                  "loops": {
                    "description": "The closed boundaries, holes among them, each its curves in order as a sketch profile's segments: line (start, end), arc (center, radius, start_angle, end_angle), circle (center, radius), ellipse, ellipse_arc, b_spline; angles in radians",
                    "items": {
                      "items": {
                        "type": "object"
                      },
                      "minItems": 1,
                      "type": "array"
                    },
                    "minItems": 1,
                    "type": "array"
                  },
                  "origin": {
                    "description": "The plane's origin (mm)",
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "x_axis": {
                    "description": "The curves' x axis",
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "y_axis": {
                    "description": "The curves' y axis",
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "required": [
                  "origin",
                  "x_axis",
                  "y_axis",
                  "loops"
                ],
                "type": "object"
              },
              "regions": {
                "description": "The profiles' region keys, as the sketch's regions list them",
                "items": {
                  "type": "string"
                },
                "type": "array"
              },
              "sketch": {
                "description": "The sketch's uid (F3)",
                "type": "string"
              }
            },
            "type": "object"
          },
          "axis": {
            "additionalProperties": false,
            "description": "An axis: a point on it and its direction (mm)",
            "properties": {
              "direction": {
                "description": "Its direction",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "origin": {
                "description": "A point on the axis",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "origin",
              "direction"
            ],
            "type": "object"
          },
          "axis_reference": {
            "additionalProperties": false,
            "description": "A pin's, moment's, bearing load's or rotation's axis taken from the design's geometry, so that it follows when the design changes; axis then only keeps the numbers of the pick. Give it whenever there is such geometry",
            "properties": {
              "occurrence": {
                "description": "The occurrence path the reference is in (O1/O4), when its component is placed more than once",
                "type": "string"
              },
              "reference": {
                "description": "A round face (its axis), an axis, a straight or a circular edge, in a feature's form: {\"body\": \"F1.b0\", \"face\": \"F1:side0\"}, {\"body\": \"F1.b0\", \"edge\": \"E{F1:top|F1:side0}\"}, \"z\", \"F5\""
              }
            },
            "required": [
              "reference"
            ],
            "type": "object"
          },
          "direction": {
            "additionalProperties": false,
            "description": "force, remote, bearing: where the force points, by the design's geometry instead of by its three numbers, so that it turns with the design; the length of force is then its size. Not together with frame, except on a remote load",
            "properties": {
              "flip": {
                "default": false,
                "description": "The other way",
                "type": "boolean"
              },
              "occurrence": {
                "description": "along: the occurrence path the reference is in (O1/O4), when its component is placed more than once",
                "type": "string"
              },
              "reference": {
                "description": "along: a straight edge, an axis, a sketch line, a round face (its axis), a flat face or a plane (its normal), in a feature's form: {\"body\": \"F1.b0\", \"face\": \"F1:top\"}, {\"body\": \"F1.b0\", \"edge\": \"E{F1:top|F1:side0}\"}, \"z\", \"F5\""
              },
              "type": {
                "description": "normal (a force on flat faces only): straight into its own faces, out of them with flip; along: along reference",
                "enum": [
                  "normal",
                  "along"
                ],
                "type": "string"
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          "edges": {
            "description": "Edges by their topological names (E{F1:top|F1:side0})",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "faces": {
            "description": "Faces by their topological names (F1:top)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "force": {
            "description": "force, remote, bearing: the force (N)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "frame": {
            "additionalProperties": false,
            "description": "The coordinate system the item's typed directions (and a remote load's point) are given in: a Coordinate System feature, or a component's axes where an occurrence places it; one of the two. Not for a pressure, a moment, a fixed, frictionless, pin or elastic support",
            "properties": {
              "coordinate_system": {
                "description": "A Coordinate System feature's uid (F12)",
                "type": "string"
              },
              "occurrence": {
                "description": "An occurrence path from the root (O1/O4)",
                "type": "string"
              }
            },
            "type": "object"
          },
          "inertia": {
            "description": "point_mass: its own moments of inertia about its center, about X, Y and Z (kg·mm²); left out: 0",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "liquid": {
            "additionalProperties": false,
            "description": "pressure: a liquid standing against the faces: the pressure grows with the depth below its surface along gravity (the study's first gravity load, else standard gravity along -Z), none above it; the load's pressure is that of the gas on it and acts on the whole faces. Its surface is given by surface or by height",
            "properties": {
              "density": {
                "default": 1.0,
                "description": "g/cm³; water by default",
                "type": "number"
              },
              "height": {
                "description": "Or its height above the design's origin, against gravity (mm)",
                "type": "number"
              },
              "occurrence": {
                "description": "The occurrence path surface is in; needed when its component is placed more than once",
                "type": "string"
              },
              "surface": {
                "description": "A flat face or a plane its surface lies in, square to gravity: {\"body\": \"F1.b0\", \"face\": \"F1:top\"}, a construction plane \"F5\" or \"xy\""
              }
            },
            "type": "object"
          },
          "mass": {
            "description": "point_mass: the mass (kg), positive",
            "type": "number"
          },
          "moment": {
            "description": "moment: its size (N·mm) about axis; remote: the moment vector (N·mm)",
            "type": [
              "number",
              "array"
            ]
          },
          "name": {
            "description": "The load's name, unique in the study",
            "type": "string"
          },
          "point": {
            "description": "remote: the point of application; point_mass: where its center is (mm)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "pressure": {
            "description": "pressure: MPa; with liquid the pressure of the gas on it, on all the faces, 0 when left out",
            "type": "number"
          },
          "speed": {
            "description": "rotation: the rotation speed (rpm); aircraft: the flight speed (m/s), left out: the solved flight's",
            "type": "number"
          },
          "study": {
            "description": "propeller: the propeller study; aircraft: the aircraft study",
            "type": "string"
          },
          "type": {
            "description": "force: a total force (N) over faces by area, edges by length or vertices equally; pressure (MPa, positive pushing in) on faces; moment (N·mm) about axis over faces; gravity: acceleration (mm/s², default [0, 0, -9806.65]) on the bodies' mass, no entities; remote: force and moment at point, carried onto the faces by a distributing coupling; bearing: force (perpendicular to axis) as a cosine pressure over a cylindrical face's loaded half; rotation: every body turning steadily about axis at speed (rpm), its centrifugal force, no entities; propeller: what the air does to the blades at the operating point of the propeller study named in study, on the bodies the two studies share, no entities; that study is solved first when it is not; aircraft: what the air does to the wings, tailplanes and fins of the aircraft study (kind aerodynamics) named in study, strip by strip, on the bodies the two studies share, no entities; that study is solved first when it is not, and speed and angle give the load a flight of its own; point_mass: a mass (kg) at point carried by the faces as a remote load is: it weighs under gravity, pulls under rotation and counts in a modal study, in every load case without being listed",
            "enum": [
              "force",
              "pressure",
              "moment",
              "gravity",
              "remote",
              "bearing",
              "rotation",
              "propeller",
              "aircraft",
              "point_mass"
            ],
            "type": "string"
          },
          "vertices": {
            "description": "Vertices by their topological names (V{F1:side0|F1:side1|F1:top})",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "name",
          "type"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "materials": {
      "description": "Material overrides: a body by uid or name and a material id of the design",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body",
            "type": "string"
          },
          "material": {
            "description": "The material's id",
            "type": "string"
          }
        },
        "required": [
          "body",
          "material"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "mesh": {
      "additionalProperties": false,
      "description": "The mesh's sizes (the analysis mesher, mitcad#2630)",
      "properties": {
        "curvature": {
          "default": 4,
          "description": "Elements per 90° of a curved face's arc",
          "type": "number"
        },
        "growth": {
          "default": 1.3,
          "description": "The largest size ratio of neighboring elements (above 1)",
          "type": "number"
        },
        "local": {
          "description": "Local sizes: faces, edges or vertices (as a support names them) or whole bodies (bodies: their uids, each one of the study's bodies) and size (mm); a whole body's size is its element size in place of max_size",
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "max_size": {
          "description": "The largest element (mm); left out: a twentieth of each body's box diagonal",
          "type": "number"
        },
        "min_size": {
          "description": "The smallest element (mm)",
          "type": "number"
        }
      },
      "type": "object"
    },
    "name": {
      "description": "The study's name; left out: its type's next free name, Static1, Modal1, Thermal2 when Thermal1 exists",
      "type": "string"
    },
    "nonlinear": {
      "additionalProperties": false,
      "description": "A nonlinear study's load steps, displacements and plastic bodies; the whole object replaces the study's. A body whose material has a rubber law (properties.rubber) follows it, and contacts that open and slide are paired anew as the bodies move; both need large displacements",
      "properties": {
        "large_displacements": {
          "default": true,
          "description": "Large displacements and rotations (pressures follow the deformed faces); false: small ones",
          "type": "boolean"
        },
        "load_case": {
          "description": "The load case applied; left out: the first, or every load when there are no load cases",
          "type": "string"
        },
        "max_bisections": {
          "default": 8,
          "description": "How many times a step may be halved before the study stops",
          "maximum": 20,
          "minimum": 0,
          "type": "integer"
        },
        "max_iterations": {
          "default": 25,
          "description": "Newton iterations a step may take before it is halved",
          "maximum": 200,
          "minimum": 1,
          "type": "integer"
        },
        "plastic": {
          "description": "The plastic bodies (von Mises, isotropic hardening); the others stay elastic. An entry with neither a tangent modulus nor a curve takes its material's stress–strain curve",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body's uid",
                "type": "string"
              },
              "curve": {
                "description": "A stress–strain curve instead: [strain, stress in MPa] points from the yield point on",
                "items": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "tangent_modulus": {
                "description": "MPa: the slope of the stress–strain line past yield (bilinear; 0: perfectly plastic)",
                "type": "number"
              },
              "yield_strength": {
                "description": "MPa; left out: the material's yield strength (bilinear hardening only: goes with a tangent modulus)",
                "type": "number"
              }
            },
            "required": [
              "body"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "steps": {
          "default": 10,
          "description": "Equal load steps from nothing to the full load",
          "maximum": 100,
          "minimum": 1,
          "type": "integer"
        },
        "tolerance": {
          "default": 1e-06,
          "description": "The relative out-of-balance force a step converges to",
          "type": "number"
        }
      },
      "type": "object"
    },
    "over_time": {
      "anyOf": [
        {
          "enum": [
            false
          ],
          "type": "boolean"
        },
        {
          "additionalProperties": false,
          "properties": {
            "end": {
              "description": "The end time (s)",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "start": {
              "default": 20,
              "description": "The temperature every body starts from (°C)",
              "type": "number"
            },
            "start_study": {
              "description": "A steady thermal study whose temperatures the bodies start from, instead of start",
              "type": "string"
            },
            "step": {
              "description": "A fixed time step (s); left out: chosen by an error estimate",
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "required": [
            "end"
          ],
          "type": "object"
        }
      ],
      "description": "A thermal study's warming up and cooling down over time, or false: steady (the default); the whole object replaces the study's. Each body's material then needs its density and specific heat"
    },
    "print": {
      "additionalProperties": false,
      "description": "A print strength study's own print values; each one left out comes from the first body's print settings (the build direction from its print orientation, else +Z); the whole object replaces the study's, {} takes every value from the print settings again",
      "properties": {
        "bottom_layers": {
          "description": "The bottom shell's layers",
          "minimum": 0,
          "type": "integer"
        },
        "build_direction": {
          "description": "The direction the layers stack along, in the design's coordinates; its length does not matter",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "infill_density": {
          "description": "The infill density (%)",
          "maximum": 100,
          "minimum": 0,
          "type": "number"
        },
        "infill_pattern": {
          "description": "The infill pattern by its print settings name: its stiffness and strength follow the density by laws from the literature, a pattern with a weak direction (grid, rectilinear, line, honeycomb) by that direction's; concentric and lightning carry nothing",
          "type": "string"
        },
        "layer_height": {
          "description": "The layer height (mm)",
          "type": "number"
        },
        "line_width": {
          "description": "The line width (mm)",
          "type": "number"
        },
        "shear_strength_z": {
          "description": "The shear strength along the layers (MPa); left out: an estimate, 0.6 times the material's tensile strength across the layers",
          "type": "number"
        },
        "top_layers": {
          "description": "The top shell's layers",
          "minimum": 0,
          "type": "integer"
        },
        "wall_loops": {
          "description": "The walls' lines",
          "minimum": 0,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "probes": {
      "description": "Points whose values the results view labels and the report lists; the list given replaces the study's, an empty one clears them; changing them keeps the results current",
      "items": {
        "additionalProperties": false,
        "properties": {
          "at": {
            "description": "The point in the design's coordinates (mm)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "name": {
            "description": "The probe's name, unique in the study",
            "type": "string"
          }
        },
        "required": [
          "name",
          "at"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "propeller": {
      "additionalProperties": false,
      "description": "A propeller study's operating point and what may be set right about the blades found; the whole object replaces the study's",
      "properties": {
        "axis": {
          "additionalProperties": false,
          "description": "An axis: a point on it and its direction (mm)",
          "properties": {
            "direction": {
              "description": "Its direction",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "description": "A point on the axis",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "origin",
            "direction"
          ],
          "type": "object"
        },
        "blade_start": {
          "description": "Where the blades begin (mm from the axis); left out: found",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "flight_speed": {
          "default": 0,
          "description": "The flight speed along the axis (m/s); 0: standing still",
          "maximum": 240,
          "minimum": 0,
          "type": "number"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m)",
          "maximum": 20000,
          "minimum": -500,
          "type": "number"
        },
        "reverse": {
          "default": false,
          "description": "It turns the other way than its blades' edges tell",
          "type": "boolean"
        },
        "rotation_speed": {
          "description": "The rotation speed (rpm); needed to solve",
          "maximum": 200000,
          "minimum": 0,
          "type": "number"
        },
        "temperature": {
          "default": 15,
          "description": "The air's temperature there (°C)",
          "maximum": 60,
          "minimum": -90,
          "type": "number"
        }
      },
      "type": "object"
    },
    "pump": {
      "additionalProperties": false,
      "description": "A pump study's operating point; the whole object replaces the study's",
      "properties": {
        "axis": {
          "additionalProperties": false,
          "description": "An axis: a point on it and its direction (mm)",
          "properties": {
            "direction": {
              "description": "Its direction",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "description": "A point on the axis",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "origin",
            "direction"
          ],
          "type": "object"
        },
        "liquid": {
          "additionalProperties": false,
          "description": "The liquid; left out: water at 20 °C",
          "properties": {
            "density": {
              "description": "other: its density (g/cm³)",
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "temperature": {
              "default": 20,
              "description": "water: its temperature (°C)",
              "maximum": 100,
              "minimum": 0,
              "type": "number"
            },
            "type": {
              "description": "water: at a temperature; other: by its density and viscosity",
              "enum": [
                "water",
                "other"
              ],
              "type": "string"
            },
            "viscosity": {
              "description": "other: its kinematic viscosity (mm²/s)",
              "exclusiveMinimum": 0,
              "maximum": 255,
              "type": "number"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "ring_gap": {
          "default": 0.25,
          "description": "The gap of the wear ring at the suction opening (mm)",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "rotation_speed": {
          "description": "The rotation speed (rpm); needed to solve",
          "maximum": 100000,
          "minimum": 0,
          "type": "number"
        },
        "roughness": {
          "default": 0.05,
          "description": "The equivalent sand roughness of the walls (mm)",
          "minimum": 0,
          "type": "number"
        },
        "throat_area": {
          "description": "The smallest section of the casing's volute (mm²); left out: a casing that suits the impeller",
          "exclusiveMinimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    },
    "solver": {
      "additionalProperties": false,
      "description": "The linear solver",
      "properties": {
        "load_steps": {
          "description": "The load steps of a study with contacts that open and slide or with bolts (mitcad#3278); left out: 1 without friction, 4 with",
          "maximum": 1000,
          "minimum": 1,
          "type": "integer"
        },
        "method": {
          "default": "auto",
          "description": "auto: direct when its factor fits in memory, iterative otherwise",
          "enum": [
            "auto",
            "direct",
            "iterative"
          ],
          "type": "string"
        },
        "tolerance": {
          "description": "The iterative solver's relative tolerance (default 1e-10)",
          "type": "number"
        }
      },
      "type": "object"
    },
    "supports": {
      "description": "The supports",
      "items": {
        "additionalProperties": false,
        "properties": {
          "along": {
            "default": "normal",
            "description": "elastic: normal: along the faces' normal, they slide freely; all: alike in every direction",
            "enum": [
              "normal",
              "all"
            ],
            "type": "string"
          },
          "axes": {
            "description": "displacement: the coordinate system's three axes",
            "type": "array"
          },
          "axial": {
            "default": false,
            "description": "pin: the axial displacement held",
            "type": "boolean"
          },
          "axis": {
            "additionalProperties": false,
            "description": "An axis: a point on it and its direction (mm)",
            "properties": {
              "direction": {
                "description": "Its direction",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "origin": {
                "description": "A point on the axis",
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "origin",
              "direction"
            ],
            "type": "object"
          },
          "axis_reference": {
            "additionalProperties": false,
            "description": "A pin's, moment's, bearing load's or rotation's axis taken from the design's geometry, so that it follows when the design changes; axis then only keeps the numbers of the pick. Give it whenever there is such geometry",
            "properties": {
              "occurrence": {
                "description": "The occurrence path the reference is in (O1/O4), when its component is placed more than once",
                "type": "string"
              },
              "reference": {
                "description": "A round face (its axis), an axis, a straight or a circular edge, in a feature's form: {\"body\": \"F1.b0\", \"face\": \"F1:side0\"}, {\"body\": \"F1.b0\", \"edge\": \"E{F1:top|F1:side0}\"}, \"z\", \"F5\""
              }
            },
            "required": [
              "reference"
            ],
            "type": "object"
          },
          "edges": {
            "description": "Edges by their topological names (E{F1:top|F1:side0})",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "faces": {
            "description": "Faces by their topological names (F1:top)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "frame": {
            "additionalProperties": false,
            "description": "The coordinate system the item's typed directions (and a remote load's point) are given in: a Coordinate System feature, or a component's axes where an occurrence places it; one of the two. Not for a pressure, a moment, a fixed, frictionless, pin or elastic support",
            "properties": {
              "coordinate_system": {
                "description": "A Coordinate System feature's uid (F12)",
                "type": "string"
              },
              "occurrence": {
                "description": "An occurrence path from the root (O1/O4)",
                "type": "string"
              }
            },
            "type": "object"
          },
          "name": {
            "description": "The support's name, unique in the study",
            "type": "string"
          },
          "per_area": {
            "default": false,
            "description": "elastic: the stiffness is per area",
            "type": "boolean"
          },
          "radial": {
            "default": true,
            "description": "pin: the radial displacement held",
            "type": "boolean"
          },
          "stiffness": {
            "description": "elastic: the stiffness over all the faces together (N/mm), or per area (N/mm³) with per_area; positive",
            "type": "number"
          },
          "tangential": {
            "default": true,
            "description": "pin: the turn about the axis held",
            "type": "boolean"
          },
          "type": {
            "description": "fixed: every component held; displacement: the components x, y, z given (mm) along axes (three unit vectors, the global ones by default), the others free; frictionless: the faces' normal held (symmetry planes); pin: a cylindrical face about axis, radial and tangential held by default, axial free; elastic: faces resting on something that gives, with a stiffness",
            "enum": [
              "fixed",
              "displacement",
              "frictionless",
              "pin",
              "elastic"
            ],
            "type": "string"
          },
          "vertices": {
            "description": "Vertices by their topological names (V{F1:side0|F1:side1|F1:top})",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "x": {
            "description": "displacement: along the first axis (mm); left out: free",
            "type": "number"
          },
          "y": {
            "description": "displacement: along the second axis (mm)",
            "type": "number"
          },
          "z": {
            "description": "displacement: along the third axis (mm)",
            "type": "number"
          }
        },
        "required": [
          "name",
          "type"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "temperatures": {
      "additionalProperties": false,
      "description": "A thermal stress study's temperatures: a thermal study's (study) or one for every body (uniform)",
      "properties": {
        "reference": {
          "default": 20,
          "description": "The temperature without thermal strain (°C)",
          "type": "number"
        },
        "study": {
          "description": "The thermal study whose temperatures it takes",
          "type": "string"
        },
        "time": {
          "description": "The time (s) whose temperatures it takes when that study goes over time; left out: its end time",
          "type": "number"
        },
        "uniform": {
          "description": "One temperature for every body (°C)",
          "type": "number"
        }
      },
      "type": "object"
    },
    "thermal": {
      "description": "A thermal study's conditions",
      "items": {
        "additionalProperties": false,
        "properties": {
          "ambient": {
            "description": "convection, radiation: the fluid's or surroundings' temperature (°C)",
            "type": "number"
          },
          "bodies": {
            "description": "heat_generation: the bodies by uid, none: every body of the study; convection and radiation: whole bodies by uid, each all its outer faces, with or instead of faces",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "coefficient": {
            "description": "convection: W/(m²·K)",
            "type": "number"
          },
          "edges": {
            "description": "Edges by their topological names (E{F1:top|F1:side0})",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "emissivity": {
            "description": "radiation: above 0 and at most 1",
            "type": "number"
          },
          "faces": {
            "description": "Faces by their topological names (F1:top)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "flux": {
            "description": "heat_flux: W/m²",
            "type": "number"
          },
          "name": {
            "description": "The condition's name, unique in the study",
            "type": "string"
          },
          "power": {
            "description": "heat_generation: W/m³",
            "type": "number"
          },
          "temperature": {
            "description": "temperature: °C",
            "type": "number"
          },
          "time_table": {
            "description": "In a study over time (over_time) the condition's factor over time: rows of a time (s, never falling) and a factor (0 or more), linear between the rows, the first and last held before and after; two rows of one time are a jump, so 1 and 0 switch it on and off. The factor multiplies a flux, a power, a coefficient or an emissivity; a temperature goes from the starting temperature (0) to its own (1) and lets its place go while the factor stays 0. Left out: constant",
            "items": {
              "items": {
                "minimum": 0,
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "maxItems": 1000,
            "type": "array"
          },
          "type": {
            "description": "temperature: faces, edges or vertices held at temperature (°C); heat_flux: flux (W/m², negative out) into faces; heat_generation: power (W/m³) in bodies (none: every body of the study), no entities; convection: coefficient (W/(m²·K)) to a fluid at ambient (°C) from faces or whole bodies; radiation: emissivity (above 0, at most 1) to surroundings at ambient (°C) from faces or whole bodies",
            "enum": [
              "temperature",
              "heat_flux",
              "heat_generation",
              "convection",
              "radiation"
            ],
            "type": "string"
          },
          "vertices": {
            "description": "Vertices by their topological names (V{F1:side0|F1:side1|F1:top})",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "name",
          "type"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "topology": {
      "additionalProperties": false,
      "description": "A topology optimization's settings: minimum compliance for a target share of the design space's volume (or a target mass), or the lightest shape that carries the loads (target), with kept regions, obstacles and manufacturing constraints; the whole object replaces the study's",
      "properties": {
        "extrusion": {
          "description": "The result is the same along this direction",
          "oneOf": [
            {
              "enum": [
                "x",
                "-x",
                "y",
                "-y",
                "z",
                "-z"
              ],
              "type": "string"
            },
            {
              "description": "A vector in the design's coordinates; its length does not matter",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          ]
        },
        "filter_radius": {
          "description": "The density filter's radius (mm): the thinnest members come out about as thick, some down to half of it; left out: 1.5 voxels",
          "type": "number"
        },
        "keep_bodies": {
          "description": "The study's bodies kept whole: without an occurrence in every placement the study has them in",
          "items": {
            "oneOf": [
              {
                "description": "The body's uid",
                "type": "string"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "body": {
                    "description": "The body's uid",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence path that places it, \"O1/O4\"",
                    "type": "string"
                  }
                },
                "required": [
                  "body"
                ],
                "type": "object"
              }
            ]
          },
          "type": "array"
        },
        "keep_faces": {
          "description": "More faces kept, by their topological names",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "keep_offset": {
          "description": "How far around the faces of the supports and loads the material is kept beyond the voxels the faces pass through (mm; a frictionless support's faces are not kept); left out: 0",
          "type": "number"
        },
        "mass": {
          "description": "A target mass (kg) instead of the volume fraction",
          "type": "number"
        },
        "max_displacement": {
          "description": "Only with target lightest: the largest displacement (mm) the loaded faces may have in any load case; left out: not limited",
          "type": "number"
        },
        "max_iterations": {
          "default": 200,
          "description": "The most design iterations",
          "maximum": 2000,
          "minimum": 1,
          "type": "integer"
        },
        "milling": {
          "description": "The direction a milling tool moves into the part: every void opens towards the tool",
          "oneOf": [
            {
              "enum": [
                "x",
                "-x",
                "y",
                "-y",
                "z",
                "-z"
              ],
              "type": "string"
            },
            {
              "description": "A vector in the design's coordinates; its length does not matter",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          ]
        },
        "min_safety_factor": {
          "description": "The lowest safety factor (yield strength over von Mises stress) the result may have: a stress constraint during the optimization (the method of moving asymptotes); needs the material's yield strength. With target lightest the factor the checked body must have; left out: 2",
          "type": "number"
        },
        "obstacles": {
          "description": "Bodies of the design whose volume stays empty, each where its occurrence places it (left out: its component's first placement); not a placement the study analyses",
          "items": {
            "oneOf": [
              {
                "description": "The body's uid",
                "type": "string"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "body": {
                    "description": "The body's uid",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence path that places it, \"O1/O4\"",
                    "type": "string"
                  }
                },
                "required": [
                  "body"
                ],
                "type": "object"
              }
            ]
          },
          "type": "array"
        },
        "overhang": {
          "additionalProperties": false,
          "description": "3D printing: no overhang flatter than the angle",
          "properties": {
            "angle": {
              "default": 45,
              "description": "The smallest angle from the build plate an overhang may have (degrees)",
              "type": "number"
            },
            "build": {
              "description": "The build direction",
              "oneOf": [
                {
                  "enum": [
                    "x",
                    "-x",
                    "y",
                    "-y",
                    "z",
                    "-z"
                  ],
                  "type": "string"
                },
                {
                  "description": "A vector in the design's coordinates; its length does not matter",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              ]
            }
          },
          "required": [
            "build"
          ],
          "type": "object"
        },
        "smoothing": {
          "default": 10,
          "description": "Smoothing steps of the shape",
          "maximum": 200,
          "minimum": 0,
          "type": "integer"
        },
        "symmetry": {
          "description": "Symmetry planes, at most one across each axis",
          "items": {
            "additionalProperties": false,
            "properties": {
              "at": {
                "description": "The plane's coordinate along the axis (mm)",
                "type": "number"
              },
              "axis": {
                "description": "The axis the plane lies across",
                "enum": [
                  "x",
                  "y",
                  "z"
                ],
                "type": "string"
              }
            },
            "required": [
              "axis",
              "at"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "target": {
          "description": "lightest: the least volume whose checked body has min_safety_factor in every load case and, when given, max_displacement; not with volume_fraction, mass or verify false. Left out: the stiffest shape of the target volume or mass",
          "enum": [
            "lightest"
          ],
          "type": "string"
        },
        "threshold": {
          "default": 0.5,
          "description": "The density at which the shape's surface lies",
          "type": "number"
        },
        "tolerance": {
          "default": 0.01,
          "description": "The largest change of a density at which the design is done",
          "type": "number"
        },
        "two_sided_milling": {
          "default": false,
          "description": "The tool also comes from the opposite side: every void opens towards one of the two",
          "type": "boolean"
        },
        "verify": {
          "default": true,
          "description": "Whether the shape is checked with a static analysis after the optimization",
          "type": "boolean"
        },
        "volume_fraction": {
          "default": 0.3,
          "description": "The share of the design space's volume the result keeps (the kept regions count)",
          "exclusiveMaximum": 1,
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "voxel_size": {
          "description": "The voxels' side (mm); left out: the box in about 60 000 voxels, a whole number of them across its thinnest side. A given size that does not divide a thin side makes it thicker or thinner on the voxels: the results' design_space tells by how much",
          "type": "number"
        }
      },
      "type": "object"
    },
    "vibration": {
      "additionalProperties": false,
      "description": "A vibration study's shaking, frequencies and damping; the whole object replaces the study's, each value left out takes its default. The bodies, materials, supports, bonded contacts, point masses and mesh are the study's own",
      "properties": {
        "damping": {
          "default": 0.02,
          "description": "The share of critical damping of every mode; at a natural frequency half of it doubles the result. Usual: one piece of metal 0.002 to 0.01, bolted or riveted metal 0.02 to 0.05, printed or molded plastic 0.01 to 0.04",
          "maximum": 0.5,
          "minimum": 0.0001,
          "type": "number"
        },
        "from": {
          "default": 10,
          "description": "The lowest frequency (Hz)",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "mode_damping": {
          "description": "Modes with a damping of their own",
          "items": {
            "additionalProperties": false,
            "properties": {
              "damping": {
                "description": "Its share of critical damping",
                "maximum": 0.5,
                "minimum": 0.0001,
                "type": "number"
              },
              "mode": {
                "description": "1 is the lowest",
                "minimum": 1,
                "type": "integer"
              }
            },
            "required": [
              "mode",
              "damping"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "shaking": {
          "anyOf": [
            {
              "additionalProperties": false,
              "description": "The study's forces, pressures and moments, all at the same frequency, each between its size and its opposite",
              "properties": {
                "phases": {
                  "description": "The loads that are ahead of the others",
                  "items": {
                    "additionalProperties": false,
                    "properties": {
                      "load": {
                        "description": "The load's name",
                        "type": "string"
                      },
                      "phase": {
                        "description": "How far it is ahead (degrees)",
                        "type": "number"
                      }
                    },
                    "required": [
                      "load",
                      "phase"
                    ],
                    "type": "object"
                  },
                  "type": "array"
                },
                "type": {
                  "enum": [
                    "loads"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "The supports, all together, with the same amplitude at every frequency",
              "properties": {
                "direction": {
                  "description": "The direction the supports move in",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "motion": {
                  "default": "acceleration",
                  "description": "What size is: acceleration in g, displacement in mm, speed in mm/s",
                  "enum": [
                    "acceleration",
                    "displacement",
                    "speed"
                  ],
                  "type": "string"
                },
                "size": {
                  "description": "The amplitude: from the middle to the end of the swing",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "type": {
                  "enum": [
                    "supports"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "type",
                "direction",
                "size"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "The supports at random, by the power spectral density of their acceleration",
              "properties": {
                "direction": {
                  "description": "The direction the supports move in",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "spectrum": {
                  "description": "[frequency (Hz), density (g²/Hz)] with rising frequencies, straight lines between them on logarithmic scales; its ends are the study's range",
                  "items": {
                    "items": {
                      "exclusiveMinimum": 0,
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "maxItems": 200,
                  "minItems": 2,
                  "type": "array"
                },
                "type": {
                  "enum": [
                    "random"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "type",
                "direction",
                "spectrum"
              ],
              "type": "object"
            }
          ],
          "description": "What shakes the bodies (default: the loads)"
        },
        "to": {
          "default": 1000,
          "description": "The highest frequency (Hz)",
          "exclusiveMinimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    },
    "wind_turbine": {
      "additionalProperties": false,
      "description": "A wind turbine study's operating point and what may be set right about the rotor found; the whole object replaces the study's",
      "properties": {
        "axis": {
          "additionalProperties": false,
          "description": "An axis: a point on it and its direction (mm)",
          "properties": {
            "direction": {
              "description": "Its direction",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "description": "A point on the axis",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "origin",
            "direction"
          ],
          "type": "object"
        },
        "blade_start": {
          "description": "Where the blades begin (mm from the axis); left out: found",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "height": {
          "default": 0,
          "description": "The height above the sea (m)",
          "maximum": 20000,
          "minimum": -500,
          "type": "number"
        },
        "reverse": {
          "default": false,
          "description": "It turns the other way than its blades' edges tell",
          "type": "boolean"
        },
        "rotation_speed": {
          "description": "The rotation speed (rpm); needed to solve; the results name the best one",
          "maximum": 200000,
          "minimum": 0,
          "type": "number"
        },
        "temperature": {
          "default": 15,
          "description": "The air's temperature there (°C)",
          "maximum": 60,
          "minimum": -90,
          "type": "number"
        },
        "wind_from_other_side": {
          "default": false,
          "description": "The wind comes from the other side than the one from which it gives the rotor more power",
          "type": "boolean"
        },
        "wind_speed": {
          "description": "The wind along the axis (m/s); needed to solve",
          "maximum": 100,
          "minimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_simulation_study",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Simulation studies

| Command | Fields | Result |
|---|---|---|
| `add_simulation_study` | `name` (when left out, the next free name of its `kind`: `Static1`, `Modal1`, `Buckling1`, `Thermal1`, `ThermalStress1`, `Nonlinear1`, `Topology1`, `Aircraft1` for `aerodynamics`, `DropTest1` for `drop`; `Thermal2` when `Thermal1` exists), `kind`, `bodies` (uids or names, or `{body, occurrence}`: the body in a placement, [a component placed more than once](#simulation-a-component-placed-repeatedly)), `materials` (`{body, material}`, the body by uid or name), `supports`, `loads`, `load_cases`, `mesh`, `solver`, `contact_tolerance` (each in the file form above) | `name`; undo step `Add Bracket` |

## Modal and buckling studies

Modal and buckling analysis (the
settings in `core/model/src/simulation/eigen.rs`, the analyses in
`core/fea/src/modal.rs`). A study's `kind` is `static` (the default),
`modal` or `buckling` (or `thermal` and `thermal_stress`: [Thermal
simulation studies](#thermal-simulation-studies)), given by
`add_simulation_study` and changed by
`edit_simulation_study` (`"kind"`); its `eigen` settings (left out when
they are the defaults) say what it computes:

```json
{"cmd": "add_simulation_study", "name": "Vibration", "kind": "modal", "bodies": ["Body1"],
 "eigen": {"modes": 8}}
{"cmd": "edit_simulation_study", "name": "Vibration",
 "eigen": {"min_frequency": 100, "max_frequency": 2000, "load_case": "Preload"}}
{"cmd": "add_simulation_study", "name": "Column", "kind": "buckling", "bodies": ["Body1"],
 "supports": [{"name": "Foot", "faces": ["F1:side3"], "type": "fixed"}],
 "loads": [{"name": "Push", "faces": ["F1:side1"], "type": "force", "force": [-1000, 0, 0]}],
 "eigen": {"modes": 4}}
```

- `modes`: how many modes (modal; default 8) or load multipliers
  (buckling; default 4), 1 to 200.

- `min_frequency`, `max_frequency` (Hz, modal only): every mode in the
  range instead of a number of modes (`min_frequency` defaults to 0 and
  needs `max_frequency`); a range holding more than 200 modes is refused
  in words ("narrow the range").

- `load_case`: a modal study's prestress (the static state of that load
  case stiffens or softens the model: `K + K_G`; none: no prestress); a
  buckling study's load (none: its first load case, or every load when it
  has no cases). It must name one of the study's `load_cases`.

## Simulation: contacts between bodies

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `contacts` (the rows in the form above; each given replaces the study's) and `auto_contacts` | as above |

## Simulation: mesh convergence, mortar tie

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `convergence` (the settings above, `true` or `false`) | as above |
| `simulation_results`, `solve_simulation_study` | as before | also `convergence` when the study was solved with it |

## Nonlinear simulation studies

Large displacements and plasticity
(the study's part in `core/model/src/simulation/nonlinear.rs`,
the solver in `mitcad-fea`'s `nonlinear.rs` and `plasticity.rs`). One more
`kind` of the studies above, `nonlinear`, with the same commands, queries,
results folder and undo: supports, loads, load cases, contacts, mesh and
solver as a static study's, and its `nonlinear` part:

- **Check** (`simulation_check`), besides a static study's entities: no
  supports, nothing that loads it (`the study has no loads and no
  prescribed displacement`), a plastic body whose hardening cannot be used
  (`body Body1: plasticity needs a yield strength: the material gives none
  and the study none either`, `body Body1: the tangent modulus of Steel
  must be 0 or more and below its Young's modulus`). A curve, the study's or
  the material's, whose first strain is 50 times the elastic strain of its
  stress or more is solved as it is and noted (`notes`): `body Body1: the
  strains of the stress–strain curve look like percent, as the first one is
  far beyond what its stress gives; give them as fractions (0.002 for
  0.2 %)`. `add_simulation_study`
  and `edit_simulation_study` refuse the settings out of range, a load
  case the study does not have, a plastic body that is not one of the
  study's or is listed twice, one with both a tangent modulus and a curve
  (`Bar: plastic body Body1 takes a tangent modulus or a stress–strain
  curve, not both`), a curve with a yield strength, and a yield strength
  without a tangent modulus.

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `kind` `nonlinear` and `nonlinear` (the object above; a given one replaces the study's) | as above |

## Simulation: sliding contacts, bolt preload

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `bolts` (the rows in the form above; each given replaces the study's), a contact's `type` and `friction`, `solver.load_steps` | as above |
| `simulation_results` | as before | each case also `contacts`, `bolts`, `load_steps`, `contact_iterations` |
| `simulation_field` | `quantity` also `contact_pressure`, `contact_gap`, `contact_sliding`, `contact_status` | as before, `unit` MPa, mm or none |

## Simulation: bolts found on the design

- **The rows.** A found bolt has `automatic: true` and its `nominal` size:
  `source` (`library` or `thread`), `designation` (a library fastener's
  `M5x20`, a thread's own, `M8x1.25`), `diameter` and `pitch` (mm), a
  library fastener's `length` (mm). A fresh finding updates an automatic
  bolt on the same body (its section and size; its name, preload and
  suppression stay) and drops one found no more; bolts added by hand stay,
  and a body that has one is not proposed again. New bolts are named
  `Bolt<n>`. `add_simulation_study` and `edit_simulation_study` take
  `automatic` and `nominal` in the rows as they are given back; a
  `nominal` without a positive diameter or pitch, or with a length that is
  not positive, is refused (`Joint: bolt Bolt1: its nominal size needs a
  positive diameter and pitch`).

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a bolt row also `automatic` and `nominal` | as before |

## Topology studies

- **Check** (`simulation_check`), besides a static study's entities and
  the kept faces: no supports, no loads, gravity (`load Weight: a topology
  optimization takes no gravity, as its weight changes with its shape`), a
  displacement other than 0, mesh convergence, bodies of different
  materials, an obstacle that is gone. `add_simulation_study` and
  `edit_simulation_study` refuse values out of range (`Arm: the volume
  fraction must be between 0 and 1`), two symmetry planes across one axis,
  a kept body that is not the study's, an obstacle that is.

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `kind` `topology` and `topology` (the object above; a given one replaces the study's) | as above |

## Simulation: beams, shells and mixed models

- **Commands:** `add_simulation_study` and `edit_simulation_study` take
  `idealisations` (the list replaces the study's; an empty one makes every
  body solid again).

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `idealisations` | as before |
| `simulation_results`, `solve_simulation_study` | as before | also `members`, `shells`, `beams_and_shells`, per case `beams_and_shells` |
| `simulation_field` | as before | also the beam and shell bodies' surfaces |

## Simulation: bodies in their occurrences

- **Which placement.** A study body keeps the occurrence path it was
  picked in (the file form's `occurrence`) and is placed through it;
  without one (as `add_simulation_study` takes bodies by uid or name), by
  its component's first placement. The root's bodies and those of a
  component placed nowhere stay where they are. A component placed more
  than once is studied in each placement listed, each a study body of its
  own ([Simulation: a component placed
  repeatedly](#simulation-a-component-placed-repeatedly)).

## Simulation: a component placed repeatedly

- **Bodies in commands.** `add_simulation_study` and
  `edit_simulation_study` take each of `bodies` as before (a uid or a
  name: in the file form without `occurrence`, placed by its component's
  first placement) or as `{"body": "F1.b0", "occurrence": "O2"}` (as
  `set_isolation` takes a body): the body by uid or name, the occurrence
  path from the root by uids (`"O1/O4"`) or names (`"Arm:1/Screw:2"`),
  kept as the study body's `occurrence` (uids). An occurrence that is not
  there is refused (`there is no occurrence …`); a path that does not
  end in the body's component is refused (`<study>: body … is not in the
  component that its occurrence places`), and so is one body twice in the
  same placement (`<study>: body … is listed more than once in the same
  placement`; a body given without a path is in its first placement, so
  `"F1.b0"` and `{"body": "F1.b0", "occurrence": "O1"}` are the same
  placement when `O1` is the first).

## Simulation: glyphs, probes, sections and mesh sizes

- **Probes** kept with a study: `add_simulation_study` and
  `edit_simulation_study` take `probes`, a list of `{"name": "P1", "at":
  [x, y, z]}` (the design's coordinates, mm; the list given replaces the
  study's, an empty one clears them). The file form keeps them (left out
  when there are none). Names must be unique and points finite (`<study>:
  probe P1 is listed more than once`, `… has no finite point`), at most
  100. Probes only read the results: the results key leaves them out
  (`SimulationStudy::solved_part`), so changing them keeps the results
  current.

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

## Thermal simulation studies

Heat conduction and thermal stress (the data in
`core/model/src/simulation/thermal.rs`, the
solver in `mitcad-fea`'s `thermal.rs` and `analysis.rs`). A thermal study is
steady unless it has `over_time`
([below](#thermal-studies-over-time)). Two more `kind`s
of the studies above, with the same commands, queries, results folder and
undo:

- **Check** (`simulation_check`), besides the faces, edges and vertices
  the conditions name: a thermal study's body without a conductivity
  (`body Body1: thermal conductivity not given for Steel`), a study
  without conditions or without a fixed temperature, convection or
  radiation (then its temperature is not determined); a thermal stress
  study's body without its elastic values or its expansion, its
  temperatures' study gone or of another kind (`there is no thermal study
  Heat to take the temperatures from`), that study's conditions on faces
  this study's bodies do not have (`the temperatures' study Heat: Hot:
  face F9:top is on none of the study's bodies`), a study without
  supports. `add_simulation_study` and `edit_simulation_study` refuse a
  `temperatures.study` that names no thermal study, thermal conditions on
  another kind, supports or loads on a thermal study, and a thermal stress
  study without `temperatures` (`uniform` or `study`, not both).

- **Commands:** `add_simulation_study` and `edit_simulation_study` take
  `thermal` (the conditions) and `temperatures`; `edit_simulation_study`
  also `kind` (changing a study to another kind drops `temperatures`
  unless it becomes a thermal stress study; its parts must suit the new
  kind).

## Simulation: print strength

Its print values come from the first body's print settings (the
`print_settings` levels: body, occurrence, component, plate, the
design's): `layer_height`, `extrusion_width` (a percentage of the
nozzle's diameter turned into mm; 0, automatic, gives none),
`perimeters`, `top_solid_layers`, `bottom_solid_layers`, `fill_density`
and `fill_pattern`. The build direction is up from the bed of the body's
print orientation (`set_print_orientation`), in the design's axes, else
+Z. Every body of the study takes them; a body whose own values differ
from them keeps the study from being solved, and the check names it. The
study's own `print` part sets any of them instead:

```json
{"cmd": "add_simulation_study", "kind": "print_strength", "bodies": ["F1.b0"],
 "print": {"layer_height": 0.2, "infill_density": 30, "infill_pattern": "gyroid",
           "build_direction": [0, 0, 1], "shear_strength_z": 15}}
```

`print` holds `layer_height` and `line_width` (mm), `wall_loops`,
`top_layers` and `bottom_layers` (whole numbers), `infill_density` (%,
0 to 100), `infill_pattern` (a print settings name), `build_direction`
(any length) and `shear_strength_z` (MPa, the shear strength along the
layers; left out, an uncalibrated estimate of 0.6 times the tensile strength
across them). In
`edit_simulation_study` the whole object replaces the study's, and `{}`
takes every value from the print settings again. Another kind refuses
it ("only a print strength study takes print values"). The material is
the filament chosen in the body's print settings, else the body's own;
a study material overrides both.

## Simulation: an optimized infill

In `add_simulation_study` and `edit_simulation_study` `infill` replaces
the whole part; `true` takes the defaults (or keeps the settings it has),
`false` turns it off. Another kind of study refuses it. Check and Solve
refuse in words: more than one body, a gravity load ("an infill
optimization takes no gravity, as the part's weight changes with its
infill") or a rotation, supports that move, a target outside `floor` to `cap`, and at the
solve a part whose shell leaves no interior or is heavier than the budget
at every count.

## Simulation: propeller performance

```json
{"cmd": "add_simulation_study", "kind": "propeller", "bodies": ["Propeller"],
 "propeller": {"rotation_speed": 6000, "flight_speed": 8}}
```

`propeller` is the operating point and what may be set right about the
blades found; the whole object replaces the study's in
`edit_simulation_study`. A study of another kind refuses it (`Bracket: only a
propeller study takes a propeller's operating point`).

**Strength.** Two loads of the other kinds belong to a body that turns:

```json
{"cmd": "add_simulation_study", "name": "Root", "bodies": ["Propeller"],
 "supports": [{"name": "Hub", "faces": ["F1:side(c1)"], "type": "fixed"}],
 "loads": [{"name": "Air", "type": "propeller", "study": "Propeller1"},
           {"name": "Spin", "type": "rotation", "speed": 6000,
            "axis": {"origin": [0, 0, 0], "direction": [1, 0, 0]}}]}
```

## Simulation: airflow

`add_simulation_study` and `edit_simulation_study` take `airflow`, the incoming
flow; the whole object replaces the study's, and a value left out takes its default:

| Field | Meaning | Default |
|---|---|---|
| `direction` | where the flow goes to, in the design; any length | `[1, 0, 0]` |
| `speed` | m/s; at most 0.3 times the speed of sound | 10 |
| `fluid` | `"air"`, `"water"` or `{"density", "viscosity"}` (kg/m³, Pa·s) | `"air"` |
| `temperature` | °C, at `height`; it does not follow the height (the standard atmosphere has −4.5 °C at 3000 m) | 15 |
| `height` | above the sea, m; thins the air | 0 |
| `ground` | the gap from the bodies down to a ground that moves with the flow, mm | none |
| `detail` | `quick`, `normal`, `fine`: 40, 64 or 100 cells across the bodies' middle dimension | `normal` |
| `cell_size` | the cells at the bodies, mm, in place of `detail` | none |

```json
{"cmd": "add_simulation_study", "kind": "airflow", "bodies": ["Body1"],
 "airflow": {"direction": [1, 0, 0], "speed": 15, "ground": 40}}
```

An incoming flow on another kind of study is refused, and changing the kind drops it. A
fluid given by its numbers takes the speed of sound of air (under 50 kg/m³) or
of water.

## Simulation: pump performance

```json
{"cmd": "add_simulation_study", "kind": "pump", "bodies": ["Impeller"],
 "pump": {"rotation_speed": 2950, "liquid": {"type": "water", "temperature": 20},
          "ring_gap": 0.25, "roughness": 0.05, "throat_area": 642}}
```

## Simulation: aerodynamics of an aircraft

```json
{"cmd": "add_simulation_study", "kind": "aerodynamics", "bodies": ["Battery"],
 "aerodynamics": {
   "surfaces": [{"name": "Wing", "role": "wing", "bodies": ["Wing"]},
                {"name": "Tailplane", "role": "tailplane", "bodies": ["Tail"]},
                {"name": "Fin", "role": "fin", "bodies": ["Fin"]}],
   "controls": [{"name": "Elevator", "kind": "elevator", "surface": "Tailplane", "bodies": ["Elevator"]},
                {"name": "Ailerons", "kind": "aileron", "surface": "Wing",
                 "from": 0.55, "to": 0.95, "hinge": 0.75}],
   "fuselage": ["Fuselage"], "speed": 9}}
```

A body is given by its uid or name, or as `{body, occurrence}`. One that
`aerodynamics` names and the study does not have joins the study; the
study's other bodies (a battery, a motor) count in the mass only. The whole
object replaces the study's in `edit_simulation_study`. A study of another
kind refuses it.

## Simulation: test flight

A study keeps how its flight starts in `flight`, given to
`add_simulation_study` and `edit_simulation_study` (the whole object
replaces the study's; changing it keeps the results current; a study of
another kind refuses it: `Bracket: only an aircraft study takes flight
settings`):

| Field | Meaning | When left out |
|---|---|---|
| `height` | the center of gravity's start height over the ground, m (above 0, at most 1000) | 30 |
| `speed` | the start speed through the air, m/s (at most 100) | the speed at which the aircraft balances hands off |
| `wind_speed` | the steady wind 2 m over the ground, m/s; it grows with the height by the one-seventh power | 0 |
| `wind_direction` | where the wind blows from, degrees clockwise from the start heading: 0 a head wind, 90 from the right | 0 |
| `throttle` | the throttle at the start, 0 to 1: the share of the propeller study's rotation speed | 0 |
| `propeller` | the propeller study whose propeller pulls the aircraft; it must be solved | a glider: the throttle does nothing |

| Query | Fields | Result |
|---|---|---|
| `simulation_flight` | `study`, `seconds` (at most 600), `controls` (rows `{t, elevator, ailerons, rudder, throttle}` with growing `t`, straight between two rows; none: hands off), `every` (seconds between the states given, 0.1; at most 20,000 states), `start` (a `flight` object in place of the study's) | `trim` (null when the aircraft cannot be balanced, then `no_trim` says why), `states`, `events` (`stall`, `stall_end`, `ground` with its `speed`; each with its `time`), `end` (`reason`: `time`, `ground` or `broken`; `text`), `notes` |
| `simulation_flight_modes` | `study`, `start` | `trim`, `modes`, `stable`, `notes` |

- **Controls:** `elevator`, `ailerons` and `rudder` from -1 to 1: positive
  raises the nose, rolls to the right and turns the nose to the right. They
  are added to the trimmed elevator, so 0 goes on with the trimmed flight.
  `throttle` is the share of the propeller study's rotation speed; left out,
  the start's.

- **The propeller** pulls where its study's axis is in the design: its thrust
  and torque follow from the study's curves by the advance ratio, the airframe
  takes the torque's reaction, and its bodies' inertia makes it a gyroscope.
  Flown faster than it pulls it brakes, and with the throttle at 0 it stands
  still and brakes; one that turns freely or folds
  brakes less, which is left out (`notes` say so).
  It is refused when it pulls backwards. Its mass counts when its bodies are
  the aerodynamics study's too, or as an added mass.

- **A state:** `time` (s), `forward` and `right` (m, from the start along and
  across its heading), `height` (m), `roll`, `pitch`, `heading` (degrees),
  `speed` through the air and `climb_rate` (m/s), `angle_of_attack` and
  `sideslip` (degrees), `load_factor` (the lift in weights), `stalled` (the
  share of the wing and tail area past stall) and the `controls` as they are,
  the trim in them.

- **`trim`**, the steady straight flight: `speed` (m/s), `angle_of_attack` and
  `climb_angle` (degrees, negative in a glide), `elevator`, `throttle`,
  `neutral_point_behind` (mm behind the center of gravity; negative is
  unstable), `stalled`. It balances the lift, the thrust and the pitching: a
  running propeller's torque is not balanced and rolls the aircraft (`notes`
  say to which side).

- **`modes`**, the aircraft's own motions about it: `kind` (`fast_pitching`,
  `slow_pitching`, `side_swing`, `roll`, `spiral`), `text` (`The slow
  pitching motion: 4.6 s, halves in 7.1 s`; times under a second with two or
  three decimals), `period`, `time_to_half` and
  `time_to_double` (s; null when it has none) and `root` (its real and
  imaginary part, 1/s). `stable` is false when any but the spiral grows.

- **A motion's `shape`**, for a moving picture of it: the aircraft's way beside
  the steady flight, `forward`, `right` and `up` (m, along its own axes), and
  its turning, `roll` (to the right), `pitch` (nose up) and `yaw` (nose to the
  right) in degrees, each with an `amplitude` and a `phase` (degrees). At the
  time `t` each is `amplitude · e^(root[0] t) · cos(root[1] t + phase)`. The
  largest turning is 1° at phase 0 and the others are in proportion; the motion
  is a small one, so all six may be made larger or smaller together.

- An aircraft that cannot be balanced is refused in words (`hands off, the
  nose rises at every speed: move the center of gravity forward, or give a
  speed to start from`). With a `speed` it flies all the same. The center of
  gravity is named only when moving it gives a stable balance; else the answer
  is `no steady flight was found: give a speed to start from`.

```json
{"query": "simulation_flight", "study": "Aircraft1", "seconds": 20, "every": 0.5,
 "controls": [{"t": 0}, {"t": 2, "elevator": 0.3}, {"t": 3}],
 "start": {"height": 50, "wind_speed": 3}}
```

## Simulation: supports, point masses and liquids

Four conditions a part has round it (the data in
`core/model/src/simulation/conditions.rs`, found in the design by
`core/model/src/document/simulation_conditions.rs`), given in the `supports`
and `loads` of `add_simulation_study` and `edit_simulation_study`.

```json
{"cmd": "add_simulation_study", "name": "Rack", "bodies": ["F1.b0"],
 "supports": [{"name": "Feet", "faces": ["F1:bottom"], "type": "elastic",
               "stiffness": 2000, "along": "all"}],
 "loads": [{"name": "Motor", "faces": ["F1:top"], "type": "point_mass",
            "point": [50, 10, 40], "mass": 1.5, "inertia": [900, 900, 400]},
           {"name": "Weight", "type": "gravity"},
           {"name": "Water", "faces": ["F1:side0"], "type": "pressure", "pressure": 0,
            "liquid": {"density": 1, "surface": {"body": "F1.b0", "face": "F1:top"}}},
           {"name": "Foot", "type": "force", "force": [0, 0, -90],
            "area": {"sketch": "F3", "regions": ["r{c1}"]}}]}
```

## Thermal studies over time

```json
{"cmd": "add_simulation_study", "name": "Cooling", "kind": "thermal", "bodies": ["Body1"],
 "thermal": [
   {"name": "Air", "bodies": ["F1.b0"], "type": "convection", "coefficient": 25, "ambient": 20},
   {"name": "Coil", "type": "heat_generation", "power": 50000,
    "time_table": [[0, 1], [600, 1], [600, 0]]}],
 "over_time": {"end": 3600, "start": 20}}
{"cmd": "edit_simulation_study", "name": "Cooling", "over_time": false}
{"query": "simulation_results", "study": "Cooling", "time": 600}
{"query": "simulation_field", "study": "Cooling", "quantity": "time_to_reach", "reach": 60}
```

- **`over_time`** (`add_simulation_study`, `edit_simulation_study`; the whole
  object replaces the study's): `end`, the end time; `step`, a fixed time step
  (left out: chosen by an error estimate, 0.1 % of the range of temperatures);
  `start`, the temperature every body starts from (default 20), or
  `start_study`, a steady thermal study whose conditions are solved on this
  study's mesh for it. A change to another kind drops it.

## Simulation: fatigue

```json
{"cmd": "add_simulation_study", "kind": "fatigue", "fatigue": {
  "study": "Static1",
  "events": [
    {"name": "Start", "cycles": 100000, "type": "zero_to_full", "load_case": "Service"},
    {"name": "Brake", "cycles": 5000, "type": "between", "load_case": "Service", "other": "Braking"}],
  "criterion": "signed_von_mises", "mean_stress": "goodman",
  "finish": "machined", "diameter": 20, "loading": "bending", "reliability": 99, "notch": 1}}
```

## Simulation: vibration

```json
{"cmd": "add_simulation_study", "kind": "vibration", "bodies": ["Bracket"],
 "supports": [{"name": "Base", "faces": ["F1:side3"], "type": "fixed"}],
 "vibration": {
   "shaking": {"type": "supports", "direction": [0, 0, 1], "motion": "acceleration", "size": 5},
   "from": 10, "to": 500, "damping": 0.02, "mode_damping": [{"mode": 1, "damping": 0.01}]}}
```

## Simulation: drop

A study of the kind `drop`, **Drop Test** in the app and named `DropTest1` when
no name is given, lets its bodies fall on a hard floor, or strikes them with a
hard ball, and solves what happens in time with their inertia.
`add_simulation_study` and `edit_simulation_study` take its settings as `drop`;
the whole object replaces the study's:

```json
{"cmd": "add_simulation_study", "kind": "drop", "bodies": ["Case"],
 "materials": [{"body": "Case", "material": "abs"}], "mesh": {"max_size": 3},
 "drop": {"height": 1000, "first": {"vertices": ["V{F1:side0|F1:side3|F1:top}"]}}}
```

| Field | |
|---|---|
| `height` or `speed` | what is fallen, in mm, or the speed at the impact, in m/s (at most 1000): the bodies', or the ball's. One of them is needed |
| `direction` or `first` | the way down as a vector, or the one face, edge or corner that hits first (`{"faces": […]}`, `{"edges": […]}`, `{"vertices": […]}`): the bodies fall square onto a face, and with their center of mass above an edge or a corner. Without either the way down is −Z. What cannot hit first, because another part of the bodies is lower then, is refused by the solve |
| `friction` | the coefficient on the floor and between bodies without a contact of their own; 0.3 |
| `ball` | `{"mass": kg, "diameter": mm, "at": {"faces": […]}, "point": [x, y, z], "direction": [x, y, z]}`: a hard ball flies into the bodies, which rest. `mass` is needed, and `at` (a face, an edge or a corner, hit in its middle) or `point`; with a face, `point` chooses the place on it. Without `diameter` it is a steel ball's, without `direction` it flies square into the surface. A struck study may have supports, and has a floor only when `direction` or `first` is given |
| `time` | the time solved, in s; without it, it is found from the size, the speed and the materials, and the solve ends when the impact is over |
| `mass_scaling` | a time step in s: elements that need a shorter one are made heavier. Without it no mass is added |
| `frames` | the moments kept, 1 to 400; 40 |
| `bodies` | what a body does past its elastic limit where that is not its material's own: `{"body": uid}` with `elastic: true`, or `tangent_modulus` (MPa, and `yield_strength` when not the material's), or `curve` (`[[strain, MPa], …]`); `breaking_strain` or `never_breaks: true`; `rate: {"coefficient": C, "reference": 1/s}`, by which the yield stress grows with the speed of straining (`1 + C ln(rate / reference)`) |

## Simulation: cooling

`add_simulation_study` and `edit_simulation_study` take `cooling`; the whole
object replaces the study's, and a value left out takes its default:

| Field | Meaning | Default |
|---|---|---|
| `ambient` | the surrounding air's temperature, °C; walls and things around have it too | 20 |
| `height` | above the sea, m; thins the air | 0 |
| `wind` | `{"direction", "speed"}`: where it blows to, any length, and m/s | none: still air |
| `down` | where things fall to, in the design; warm air rises the other way | `[0, 0, -1]` |
| `heat` | the bodies that are heated: `{"body", "power"}` (W, made evenly in it) or `{"body", "temperature"}` (°C, held) | none |
| `emissivities` | `{"body", "emissivity"}`, 0 to 1 | 0.2 for metals, 0.9 for the rest |
| `fans` | `{"name", "face", "curve", "inward"}`: a flat face the fan blows through, its curve as rows of flow (m³/h) and pressure (Pa) with the flow rising, or in its place `"study"`, a [fan study](#simulation-fan-performance) that gives it; it blows out of the face unless `inward` | none |
| `vents` | `{"name", "face", "open"}`: a flat face with holes and its open share, above 0 to 1 | none |
| `detail` | `quick`, `normal`, `fine`: 40, 64 or 100 cells across the bodies' middle dimension | `normal` |
| `cell_size` | the cells at the bodies, mm, in place of `detail` | none |

```json
{"cmd": "add_simulation_study", "kind": "cooling", "bodies": ["Case", "Chip"],
 "cooling": {"ambient": 30, "heat": [{"body": "Chip", "power": 12}],
             "fans": [{"name": "Fan", "face": "F1:side1", "curve": [[0, 25], [36, 0]]}],
             "vents": [{"name": "Grille", "face": "F1:side3", "open": 0.6}]}}
```

A `body` is a uid or a name. A body the study has in several places takes
`occurrence` in `heat`, `fans` and `vents`: a heat without one is every
placement's, a face without one the first's. Fans and vents are laid into the
case's wall as it is modeled, closed: the study opens the wall there. Cooling on
another kind of study is refused, and changing the kind drops it. Bodies that
touch pass heat on as one piece.

## Simulation: wind turbine performance

```json
{"cmd": "add_simulation_study", "kind": "wind_turbine", "bodies": ["Rotor"],
 "wind_turbine": {"wind_speed": 8, "rotation_speed": 450}}
```

`wind_turbine` is the operating point and what may be set right about the
rotor found; the whole object replaces the study's in `edit_simulation_study`.
A study of another kind refuses it.

## Simulation: fan performance

```json
{"cmd": "add_simulation_study", "kind": "fan", "bodies": ["Rotor", "Frame"],
 "fan": {"rotation_speed": 2000}}
```

MitCad finds which body turns: the smallest one with blades. The rotor has to be
one body. Round an axial rotor it reads the duct beside the tips, its gap, a
ring at the tips, how round the inlet is, the free area of the outlet and the
vanes or struts; round a blower's wheel the spiral, its tongue, its smallest
section and its outlet. The spiral tells which way the wheel turns, also when
its blades lean forward.

## Simulation: aircraft loads

```json
{"cmd": "add_simulation_study", "name": "Spar", "bodies": ["Spar"],
 "supports": [{"name": "Root", "faces": ["F18:bottom"], "type": "fixed"}],
 "loads": [{"name": "Level", "type": "aircraft", "study": "Aircraft1"},
           {"name": "Pull-up", "type": "aircraft", "study": "Aircraft1", "speed": 18, "angle": 8}],
 "load_cases": [{"name": "Level", "loads": [["Level", 1]]}, {"name": "Pull-up", "loads": [["Pull-up", 1]]}]}
```
