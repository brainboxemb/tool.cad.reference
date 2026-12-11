{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.preflight",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.preflight.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.preflight.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.preflight.json)

## Input JSON Schema

An image request. With \`progressive: true\` it is the GPU form, without it the runtime form; each refuses the other form's keys. Render Image captures the product and queues a job; Check Render Request checks the request and estimates its cost without queuing anything. Neither changes the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` adaptive ` | ` object \| null ` | No | GPU: adaptive sampling: \`pilot\_samples\`, \`min\_samples\`, \`relative\_error\`, \`absolute\_error\` and \`coverage\_error\`. Default: none, the same samples for every pixel. |  |
| ` aging ` | ` array ` of (` object `) | No | Aging layers for the bodies, at most 8: with \`integrator: raytrace\` on the CPU, or on the GPU with \`progressive: true\`; the raster executor refuses them. Default: none. | maxItems: ` 8 ` |
| ` backdrop ` | ` object \| null ` | No | GPU: a gradient behind the product, as Regrade Linear Master's \`presentation\` takes it. Default: none. |  |
| ` caustics ` | ` object \| null ` | No | GPU: photon caustics: \`photons\`, \`radius\_mm\`, \`max\_depth\`, \`seed\` and the optional \`area\_lights\`, \`environment\`, \`guided\_emission\` and \`refresh\_per\_pass\`. Default: none. |  |
| ` clamp_indirect ` | ` number \| null ` | No | GPU: cap each contribution from the first bounce on at this value, from 0.000001 to 1000000, keeping its hue. Biased. Without \`progressive: true\`, only \`null\`. Default: none. |  |
| ` denoise ` | ` boolean ` | No | GPU: denoise the image. Without \`progressive: true\`, only \`false\`. Default: false. | default: ` false ` |
| ` denoise_diagnostics ` | ` boolean ` | No | GPU: keep the denoiser's guide mask, for \`render.export\` with \`format: denoise\_mask\`. Default: false. | default: ` false ` |
| ` denoise_settings ` | ` object ` | No | GPU: the denoiser's \`passes\` (1 to 3), \`strength\` (0 to 1), \`firefly\_suppression\` and \`optical\_filter\`. |  |
| ` environment ` | ` object \| null ` | No | Without \`progressive\`: a CPU HDR environment, with \`integrator: raytrace\`: \`\{path, expected\_sha256?, rotation\_radians?, intensity?, samples?\}\` for a file or \`\{resource, rotation\_radians?, intensity?, samples?\}\` for an HDR saved in the design. With \`progressive: true\`: a GPU environment, by \`kind\`: \`\{kind: builtin\_hdr, id, rotation\_rad?, intensity?\}\`, \`\{kind: hdr, path, expected\_sha256?, rotation\_rad?, intensity?, assume\_linear\_srgb?\}\`, \`\{kind: embedded\_hdr, resource, rotation\_rad?, intensity?, assume\_linear\_srgb?\}\` or \`\{kind: sky, gradient?, rotation\_rad?, intensity?\}\`. An HDR's \`resource\` and \`expected\_sha256\` are its SHA-256, 64 lowercase hex digits. Default: none. |  |
| ` experimental_executor ` | ` string \| null ` | No | Explicitly select the experimental Wavefront V2 image executor for a progressive request or saved gpu\_path job. Saved options are authoritative. Never saved; no fallback. | enum: ` ["wavefront_v2", null] ` |
| ` finishing ` | ` object ` | No | GPU: creative finishing, as Regrade Linear Master's \`presentation\` takes it: \`looks\`, \`photographic\`, \`bloom\`, \`rgb\_gain\`, \`contrast\`, \`saturation\` and \`vignette\`. Default: none. |  |
| ` integrator ` | ` string ` | No | \`raster\` or \`raytrace\` (CPU ray tracing, in a build with it). With \`progressive: true\`, only \`raster\`. Default: raster. | default: ` "raster" `; enum: ` ["raster", "raytrace"] ` |
| ` led_samples ` | ` integer \| null ` | No | CPU only: the samples for the whole LED strip: 1, 4, 16 or 64. Needs \`led\_strip\`. Default: 16. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` led_strip ` | ` object \| null ` | No | CPU only, with \`integrator: raytrace\`: a continuous LED strip, a rectangle in world mm (\`center\_mm\`, \`length\_mm\`, \`width\_mm\`, \`length\_axis\`, \`width\_axis\`, \`color\`, \`intensity\`), lit as area lights. |  |
| ` lens ` | ` object \| null ` | No | GPU: a thin lens, \`\{aperture\_radius\_mm, focus\_distance\_mm\}\`. Default: none, a pinhole camera. |  |
| ` lighting ` | ` object \| null ` | No | GPU: studio lighting in place of the implicit studio. Default: none. |  |
| ` linear_exr ` | ` boolean ` | No | GPU: keep the raw linear FLOAT32 master, for \`render.export\` with \`format: exr\`. Default: false. | default: ` false ` |
| ` max_depth ` | ` integer \| null ` | No | GPU: the most bounces, from 1 to 64. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` metal_energy_compensation ` | ` boolean ` | No | GPU: restore the energy rough isotropic metals lose. Default: false. | default: ` false ` |
| ` nested_media ` | ` boolean ` | No | GPU: trace strictly nested solids (glass in glass, an air bubble) as nested media. Default: false. | default: ` false ` |
| ` progressive ` | ` boolean ` | No | \`true\`: the GPU form, rendered progressively by the GPU path tracer; the keys marked GPU apply. \`false\` or left out: the runtime form, for the raster executor or, with \`integrator: raytrace\`, the CPU ray tracer. Default: false. | default: ` false ` |
| ` raytrace ` | ` object \| null ` | No | Without \`progressive\`: the CPU ray tracer's options (lights, reflections, \`path\`, \`progressive\` sampling, \`output\`, \`budget\` and others; see docs/render-jobs.md), with \`integrator: raytrace\`. With \`progressive: true\`: the GPU's \`dielectrics\`, \`clear\_coats\` and \`textures\` overrides, each a list. |  |
| ` replace ` | ` boolean ` | No | Render Image: cancel the design's active and waiting render jobs before this one starts. Check Render Request ignores it. Default: false. | default: ` false ` |
| ` samples ` | ` integer \| null ` | No | GPU: samples per pixel, from 1 to 65536. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` seed ` | ` integer \| null ` | No | GPU: the random seed. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` settings ` | ` object \| null ` | No | A whole render setup, as \`render.settings.get\` gives one, used without saving it; a setup with a \`job\` as for \`setup\`. Not with \`setup\`. Without either: the default setup, seen from the current camera or fitted to the product. |  |
| ` setup ` | ` string \| null ` | No | A saved render setup, by name. A setup with a saved \`job\` decides the method and its options, and only \`replace\` and \`studio\_weights\` may come with it (\`studio\_weights\` only where its method takes them). Not with \`settings\`. |  |
| ` studio_weights ` | ` array \| null ` | No | Three visibility weights, each from 0 to 1, for the studio's sources: with the raster executor, or on the GPU with its implicit studio (no \`lighting\` and no environment). Never saved. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` supersampling ` | ` integer \| null ` | No | GPU: 1 or 2. At 2 the image is traced at twice the width and height and averaged down. Default: 1. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` texture_filtering ` | ` boolean ` | No | GPU: filter surface maps by the ray's footprint (mip levels and bounded anisotropy). Default: false, which samples the finest level bilinearly. | default: ` false ` |
| ` tone_map ` | ` string \| null ` | No | GPU: the tone response, \`reinhard\` or \`aces\_fitted\`. Default: reinhard. | enum: ` ["reinhard", "aces_fitted", null] ` |
| ` transmission_samples ` | ` integer \| null ` | No | GPU: 1, 2 or 4 strata for the first Fresnel branch. Default: 1. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` transparent_background ` | ` boolean ` | No | Leave the background transparent. Default: false. | default: ` false ` |
| ` volume ` | ` object \| null ` | No | GPU: one homogeneous medium: \`min\_mm\`, \`max\_mm\`, \`extinction\_per\_mm\` (0 to 1000), \`scattering\_albedo\` \[r, g, b\] and \`anisotropy\` (-0.95 to 0.95). Default: none. |  |


### Structure: ` aging `

- ` Array item ` — ` object `

### Structure: ` studio_weights `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "adaptive"
            ],
            "type": "object"
          },
          {
            "required": [
              "backdrop"
            ],
            "type": "object"
          },
          {
            "required": [
              "caustics"
            ],
            "type": "object"
          },
          {
            "required": [
              "denoise_diagnostics"
            ],
            "type": "object"
          },
          {
            "required": [
              "denoise_settings"
            ],
            "type": "object"
          },
          {
            "required": [
              "experimental_executor"
            ],
            "type": "object"
          },
          {
            "required": [
              "finishing"
            ],
            "type": "object"
          },
          {
            "required": [
              "lens"
            ],
            "type": "object"
          },
          {
            "required": [
              "lighting"
            ],
            "type": "object"
          },
          {
            "required": [
              "linear_exr"
            ],
            "type": "object"
          },
          {
            "required": [
              "metal_energy_compensation"
            ],
            "type": "object"
          },
          {
            "required": [
              "nested_media"
            ],
            "type": "object"
          },
          {
            "required": [
              "supersampling"
            ],
            "type": "object"
          },
          {
            "required": [
              "texture_filtering"
            ],
            "type": "object"
          },
          {
            "required": [
              "tone_map"
            ],
            "type": "object"
          },
          {
            "required": [
              "transmission_samples"
            ],
            "type": "object"
          },
          {
            "required": [
              "volume"
            ],
            "type": "object"
          }
        ]
      },
      "properties": {
        "clamp_indirect": {
          "type": "null"
        },
        "denoise": {
          "enum": [
            false
          ]
        },
        "environment": {
          "additionalProperties": false,
          "properties": {
            "expected_sha256": {
              "pattern": "^[0-9a-f]{64}$",
              "type": [
                "string",
                "null"
              ]
            },
            "intensity": {
              "type": "number"
            },
            "path": {
              "type": "string"
            },
            "resource": {
              "pattern": "^[0-9a-f]{64}$",
              "type": [
                "string",
                "null"
              ]
            },
            "rotation_radians": {
              "type": "number"
            },
            "samples": {
              "maximum": 4294967295,
              "minimum": 0,
              "type": "integer"
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "max_depth": {
          "type": "null"
        },
        "progressive": {
          "enum": [
            false
          ]
        },
        "raytrace": {
          "not": {
            "anyOf": [
              {
                "required": [
                  "clear_coats"
                ],
                "type": "object"
              },
              {
                "required": [
                  "textures"
                ],
                "type": "object"
              }
            ]
          }
        },
        "samples": {
          "type": "null"
        },
        "seed": {
          "type": "null"
        }
      }
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "led_samples"
            ],
            "type": "object"
          },
          {
            "required": [
              "led_strip"
            ],
            "type": "object"
          }
        ]
      },
      "properties": {
        "environment": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "additionalProperties": false,
              "properties": {
                "id": {
                  "type": "string"
                },
                "intensity": {
                  "type": "number"
                },
                "kind": {
                  "enum": [
                    "builtin_hdr"
                  ],
                  "type": "string"
                },
                "rotation_rad": {
                  "type": "number"
                }
              },
              "required": [
                "kind",
                "id"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "assume_linear_srgb": {
                  "type": "boolean"
                },
                "expected_sha256": {
                  "pattern": "^[0-9a-f]{64}$",
                  "type": [
                    "string",
                    "null"
                  ]
                },
                "intensity": {
                  "type": "number"
                },
                "kind": {
                  "enum": [
                    "hdr"
                  ],
                  "type": "string"
                },
                "path": {
                  "type": "string"
                },
                "rotation_rad": {
                  "type": "number"
                }
              },
              "required": [
                "kind",
                "path"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "assume_linear_srgb": {
                  "type": "boolean"
                },
                "intensity": {
                  "type": "number"
                },
                "kind": {
                  "enum": [
                    "embedded_hdr"
                  ],
                  "type": "string"
                },
                "resource": {
                  "pattern": "^[0-9a-f]{64}$",
                  "type": "string"
                },
                "rotation_rad": {
                  "type": "number"
                }
              },
              "required": [
                "kind",
                "resource"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "gradient": {
                  "additionalProperties": false,
                  "properties": {
                    "ground": {
                      "items": {
                        "type": "number"
                      },
                      "maxItems": 3,
                      "minItems": 3,
                      "type": "array"
                    },
                    "horizon": {
                      "items": {
                        "type": "number"
                      },
                      "maxItems": 3,
                      "minItems": 3,
                      "type": "array"
                    },
                    "zenith": {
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
                "intensity": {
                  "type": "number"
                },
                "kind": {
                  "enum": [
                    "sky"
                  ],
                  "type": "string"
                },
                "rotation_rad": {
                  "type": "number"
                }
              },
              "required": [
                "kind"
              ],
              "type": "object"
            }
          ]
        },
        "integrator": {
          "enum": [
            "raster"
          ]
        },
        "progressive": {
          "enum": [
            true
          ]
        },
        "raytrace": {
          "additionalProperties": false,
          "properties": {
            "clear_coats": {
              "type": "array"
            },
            "dielectrics": {
              "type": "array"
            },
            "textures": {
              "type": "array"
            }
          },
          "type": "object"
        }
      },
      "required": [
        "progressive"
      ]
    }
  ],
  "description": "An image request. With `progressive: true` it is the GPU form, without it the runtime form; each refuses the other form's keys. Render Image captures the product and queues a job; Check Render Request checks the request and estimates its cost without queuing anything. Neither changes the design.",
  "not": {
    "properties": {
      "settings": {
        "not": {
          "type": "null"
        }
      },
      "setup": {
        "not": {
          "type": "null"
        }
      }
    },
    "required": [
      "setup",
      "settings"
    ]
  },
  "properties": {
    "adaptive": {
      "description": "GPU: adaptive sampling: `pilot_samples`, `min_samples`, `relative_error`, `absolute_error` and `coverage_error`. Default: none, the same samples for every pixel.",
      "type": [
        "object",
        "null"
      ]
    },
    "aging": {
      "description": "Aging layers for the bodies, at most 8: with `integrator: raytrace` on the CPU, or on the GPU with `progressive: true`; the raster executor refuses them. Default: none.",
      "items": {
        "type": "object"
      },
      "maxItems": 8,
      "type": "array"
    },
    "backdrop": {
      "description": "GPU: a gradient behind the product, as Regrade Linear Master's `presentation` takes it. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "caustics": {
      "description": "GPU: photon caustics: `photons`, `radius_mm`, `max_depth`, `seed` and the optional `area_lights`, `environment`, `guided_emission` and `refresh_per_pass`. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "clamp_indirect": {
      "description": "GPU: cap each contribution from the first bounce on at this value, from 0.000001 to 1000000, keeping its hue. Biased. Without `progressive: true`, only `null`. Default: none.",
      "type": [
        "number",
        "null"
      ]
    },
    "denoise": {
      "default": false,
      "description": "GPU: denoise the image. Without `progressive: true`, only `false`. Default: false.",
      "type": "boolean"
    },
    "denoise_diagnostics": {
      "default": false,
      "description": "GPU: keep the denoiser's guide mask, for `render.export` with `format: denoise_mask`. Default: false.",
      "type": "boolean"
    },
    "denoise_settings": {
      "description": "GPU: the denoiser's `passes` (1 to 3), `strength` (0 to 1), `firefly_suppression` and `optical_filter`.",
      "type": "object"
    },
    "environment": {
      "description": "Without `progressive`: a CPU HDR environment, with `integrator: raytrace`: `{path, expected_sha256?, rotation_radians?, intensity?, samples?}` for a file or `{resource, rotation_radians?, intensity?, samples?}` for an HDR saved in the design. With `progressive: true`: a GPU environment, by `kind`: `{kind: builtin_hdr, id, rotation_rad?, intensity?}`, `{kind: hdr, path, expected_sha256?, rotation_rad?, intensity?, assume_linear_srgb?}`, `{kind: embedded_hdr, resource, rotation_rad?, intensity?, assume_linear_srgb?}` or `{kind: sky, gradient?, rotation_rad?, intensity?}`. An HDR's `resource` and `expected_sha256` are its SHA-256, 64 lowercase hex digits. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "experimental_executor": {
      "description": "Explicitly select the experimental Wavefront V2 image executor for a progressive request or saved gpu_path job. Saved options are authoritative. Never saved; no fallback.",
      "enum": [
        "wavefront_v2",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "finishing": {
      "description": "GPU: creative finishing, as Regrade Linear Master's `presentation` takes it: `looks`, `photographic`, `bloom`, `rgb_gain`, `contrast`, `saturation` and `vignette`. Default: none.",
      "type": "object"
    },
    "integrator": {
      "default": "raster",
      "description": "`raster` or `raytrace` (CPU ray tracing, in a build with it). With `progressive: true`, only `raster`. Default: raster.",
      "enum": [
        "raster",
        "raytrace"
      ],
      "type": "string"
    },
    "led_samples": {
      "description": "CPU only: the samples for the whole LED strip: 1, 4, 16 or 64. Needs `led_strip`. Default: 16.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "led_strip": {
      "description": "CPU only, with `integrator: raytrace`: a continuous LED strip, a rectangle in world mm (`center_mm`, `length_mm`, `width_mm`, `length_axis`, `width_axis`, `color`, `intensity`), lit as area lights.",
      "type": [
        "object",
        "null"
      ]
    },
    "lens": {
      "description": "GPU: a thin lens, `{aperture_radius_mm, focus_distance_mm}`. Default: none, a pinhole camera.",
      "type": [
        "object",
        "null"
      ]
    },
    "lighting": {
      "description": "GPU: studio lighting in place of the implicit studio. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "linear_exr": {
      "default": false,
      "description": "GPU: keep the raw linear FLOAT32 master, for `render.export` with `format: exr`. Default: false.",
      "type": "boolean"
    },
    "max_depth": {
      "description": "GPU: the most bounces, from 1 to 64. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "metal_energy_compensation": {
      "default": false,
      "description": "GPU: restore the energy rough isotropic metals lose. Default: false.",
      "type": "boolean"
    },
    "nested_media": {
      "default": false,
      "description": "GPU: trace strictly nested solids (glass in glass, an air bubble) as nested media. Default: false.",
      "type": "boolean"
    },
    "progressive": {
      "default": false,
      "description": "`true`: the GPU form, rendered progressively by the GPU path tracer; the keys marked GPU apply. `false` or left out: the runtime form, for the raster executor or, with `integrator: raytrace`, the CPU ray tracer. Default: false.",
      "type": "boolean"
    },
    "raytrace": {
      "description": "Without `progressive`: the CPU ray tracer's options (lights, reflections, `path`, `progressive` sampling, `output`, `budget` and others; see docs/render-jobs.md), with `integrator: raytrace`. With `progressive: true`: the GPU's `dielectrics`, `clear_coats` and `textures` overrides, each a list.",
      "type": [
        "object",
        "null"
      ]
    },
    "replace": {
      "default": false,
      "description": "Render Image: cancel the design's active and waiting render jobs before this one starts. Check Render Request ignores it. Default: false.",
      "type": "boolean"
    },
    "samples": {
      "description": "GPU: samples per pixel, from 1 to 65536. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "seed": {
      "description": "GPU: the random seed. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "settings": {
      "description": "A whole render setup, as `render.settings.get` gives one, used without saving it; a setup with a `job` as for `setup`. Not with `setup`. Without either: the default setup, seen from the current camera or fitted to the product.",
      "type": [
        "object",
        "null"
      ]
    },
    "setup": {
      "description": "A saved render setup, by name. A setup with a saved `job` decides the method and its options, and only `replace` and `studio_weights` may come with it (`studio_weights` only where its method takes them). Not with `settings`.",
      "type": [
        "string",
        "null"
      ]
    },
    "studio_weights": {
      "description": "Three visibility weights, each from 0 to 1, for the studio's sources: with the raster executor, or on the GPU with its implicit studio (no `lighting` and no environment). Never saved.",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "supersampling": {
      "description": "GPU: 1 or 2. At 2 the image is traced at twice the width and height and averaged down. Default: 1.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "texture_filtering": {
      "default": false,
      "description": "GPU: filter surface maps by the ray's footprint (mip levels and bounded anisotropy). Default: false, which samples the finest level bilinearly.",
      "type": "boolean"
    },
    "tone_map": {
      "description": "GPU: the tone response, `reinhard` or `aces_fitted`. Default: reinhard.",
      "enum": [
        "reinhard",
        "aces_fitted",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "transmission_samples": {
      "description": "GPU: 1, 2 or 4 strata for the first Fresnel branch. Default: 1.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "transparent_background": {
      "default": false,
      "description": "Leave the background transparent. Default: false.",
      "type": "boolean"
    },
    "volume": {
      "description": "GPU: one homogeneous medium: `min_mm`, `max_mm`, `extinction_per_mm` (0 to 1000), `scattering_albedo` [r, g, b] and `anisotropy` (-0.95 to 0.95). Default: none.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "RenderRequest",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What Check Render Request (\`render.preflight\`) returns: the request as a job would run it, and what it would cost, without queuing anything. The reply has the request's form.

- ` anyOf 1 ` — [` RuntimeChecked `](#output-json-schema-type-runtimechecked)
- ` anyOf 2 ` — [` GpuChecked `](#output-json-schema-type-gpuchecked)

### Referenced types

#### Output JSON Schema type Denoising

` object `

How a denoised image is filtered.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bypass ` | ` string ` | Yes | What the filter leaves as rendered, in words. |  |
| ` diagnostics_requested ` | ` boolean ` | Yes | Whether the request asked for the guide mask (\`denoise\_diagnostics\`). |  |
| ` guides ` | ` string ` | Yes | The guide images the filter follows. |  |
| ` limitation ` | ` string ` | Yes | What the filter can't do, in words. |  |
| ` method ` | ` string ` | Yes | The filter: \`edge\_aware\_atrous\`. |  |
| ` optical_policy ` | ` string ` | Yes | How mirrors and glass are filtered, in words. |  |
| ` outlier_policy ` | ` string ` | Yes | What happens to isolated bright pixels, in words, or \`disabled\`. |  |
| ` output_stage ` | ` string ` | Yes | Where in the pipeline the filter runs: \`linear\_before\_tone\_map\`. |  |
| ` passes ` | ` integer ` | Yes | How many passes the filter makes, 1 to 3. | minimum: ` 0 `; format: ` "uint32" ` |
| ` raw_linear_accumulator_preserved ` | ` boolean ` | Yes | Always true: the unfiltered linear image is kept. |  |
| ` settings ` | ` object ` | Yes | The denoise settings, as the render crate gives them. |  |
| ` steps ` | ` array ` of (` integer `) | Yes | Each pass's step between taps, in pixels: 1, 2 and 4. |  |
| ` backend ` | ` string \| null ` | No | For CPU ray tracing: \`native\_cpu\`. |  |
| ` checkpoints ` | ` string \| null ` | No | For CPU ray tracing: which checkpoint images are filtered, in words. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` raw_linear_exr_preserved ` | ` boolean \| null ` | No | For CPU ray tracing, always true: a kept linear EXR is unfiltered. |  |
| ` work_units ` | ` string \| null ` | No | For CPU ray tracing: the filter's work, in words. |  |


#### Output JSON Schema type GpuChecked

` object `

Check Render Request for a GPU request (\`progressive: true\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` admission ` | ` object ` | Yes | The cost the job was admitted with (triangles, scratch and total bytes, and the host's memory where it has one), as the render crate gives it. |  |
| ` dielectric_boundaries ` | ` array ` of (` string `) | Yes | The glass shapes the executor refracts through: \`thin\_sheet\`, \`closed\_box\` and \`closed\_mesh\`. Empty for an executor without glass, and for a runtime request without it. |  |
| ` environment ` | ` object \| null ` | Yes | The environment's metadata, as the render crate gives it: an HDR's, or for a GPU request also a gradient sky's. \`null\` without one, and for a CPU sky or constant environment, which are in \`request\`. |  |
| ` host ` | ` string ` | Yes | The image host that would run it: \`native\_worker\` or \`cooperative\`. |  |
| ` options ` | ` object ` | Yes | The job's options, as the render crate gives them. |  |
| ` refraction ` | ` boolean ` | Yes | Whether glass in the scene refracts. |  |
| ` request ` | ` object ` | Yes | The image request the job would run, as the render crate gives it. |  |
| ` resolved ` | ` object ` | Yes | The backend and executor the request resolved to, with the image's size and format, as the render crate gives them. |  |
| ` retained_options_bytes ` | ` integer ` | Yes | The bytes the options keep while the job runs. \`admission\` counts them. | minimum: ` 0 `; format: ` "uint64" ` |
| ` scene_generation ` | ` integer ` | Yes | The design revision the scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` stage_panels ` | ` integer ` | Yes | How many passive stage panels the setup places. | minimum: ` 0 `; format: ` "uint" ` |
| ` textures ` | ` object \| null ` | Yes | The surface maps the scene uses, as the render crate sums them up, or \`null\` without any. |  |
| ` transparency ` | ` string ` | Yes | How transparency is rendered: \`sorted\_alpha\_approximation\` (raster), \`opaque\_only\`, \`coverage\_alpha\` (a transparent background) or \`physical\_transmission\` (glass that refracts). |  |
| ` coats ` | ` array \| null ` | No | The setup's clear coats, as saved. Left out without any. |  |
| ` denoising ` | [` Denoising `](#output-json-schema-type-denoising) \| ` null ` | No | With denoising on: how the image is denoised. Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` indirect_clamp ` | [` IndirectClamp `](#output-json-schema-type-indirectclamp) \| ` null ` | No | With \`clamp\_indirect\`: how indirect light is clamped. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type IndirectClamp

` object `

How a GPU request's indirect light is clamped (\`clamp\_indirect\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` biased ` | ` boolean ` | Yes | Always true: the clamp darkens real caustics and glints. |  |
| ` from_bounce ` | ` integer ` | Yes | The bounce the clamp starts from: 1, the first indirect one. | minimum: ` 0 `; format: ` "uint32" ` |
| ` keeps_hue ` | ` boolean ` | Yes | Always true: a clamped contribution keeps its hue. |  |
| ` limit ` | ` number ` | Yes | The largest contribution a path keeps. | format: ` "double" ` |
| ` limitation ` | ` string ` | Yes | What the clamp changes beyond the image, in words. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuntimeChecked

` object `

Check Render Request for a runtime request (raster or CPU ray tracing).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` admission ` | ` object ` | Yes | The cost the job was admitted with (triangles, scratch and total bytes, and the host's memory where it has one), as the render crate gives it. |  |
| ` cpu_budget ` | ` string ` | Yes | The CPU resource profile: \`compact\`, \`studio\` or \`workstation\`. Always \`compact\` for a raster request. |  |
| ` cpu_limits ` | ` object ` | Yes | That profile's image, geometry, memory and work limits, as the render crate gives them. |  |
| ` dielectric_boundaries ` | ` array ` of (` string `) | Yes | The glass shapes the executor refracts through: \`thin\_sheet\`, \`closed\_box\` and \`closed\_mesh\`. Empty for an executor without glass, and for a runtime request without it. |  |
| ` environment ` | ` object \| null ` | Yes | The environment's metadata, as the render crate gives it: an HDR's, or for a GPU request also a gradient sky's. \`null\` without one, and for a CPU sky or constant environment, which are in \`request\`. |  |
| ` host ` | ` string ` | Yes | The image host that would run it: \`native\_worker\` or \`cooperative\`. |  |
| ` ignored_controls ` | ` array ` of (` string `) | Yes | The setup's controls the raster image executor leaves out: \`exposure\_ev\`, \`environment\_rotation\` and \`environment\_intensity\`, those not at their neutral value. Empty for CPU ray tracing, which refuses them. |  |
| ` refraction ` | ` boolean ` | Yes | Whether glass in the scene refracts. |  |
| ` request ` | ` object ` | Yes | The image request the job would run, as the render crate gives it. |  |
| ` resolved ` | ` object ` | Yes | The backend and executor the request resolved to, with the image's size and format, as the render crate gives them. |  |
| ` retained_request_bytes ` | ` integer ` | Yes | The bytes the request's lights, environment and resource metadata keep while the job runs, in bytes. \`admission\` counts them. | minimum: ` 0 `; format: ` "uint64" ` |
| ` scene_generation ` | ` integer ` | Yes | The design revision the scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` stage_panels ` | ` integer ` | Yes | How many passive stage panels the setup places. | minimum: ` 0 `; format: ` "uint" ` |
| ` stage_transport ` | ` string ` | Yes | How the CPU ray tracer carries light, in words: direct and mirror light only, or path lighting through a finite number of bounces, through glass too where it refracts. A raster request gets the first. |  |
| ` textures ` | ` object \| null ` | Yes | The surface maps the scene uses, as the render crate sums them up, or \`null\` without any. |  |
| ` transparency ` | ` string ` | Yes | How transparency is rendered: \`sorted\_alpha\_approximation\` (raster), \`opaque\_only\`, \`coverage\_alpha\` (a transparent background) or \`physical\_transmission\` (glass that refracts). |  |
| ` coats ` | ` array \| null ` | No | The setup's clear coats, as saved. Left out without any. |  |
| ` denoising ` | [` Denoising `](#output-json-schema-type-denoising) \| ` null ` | No | With denoising on: how the image is denoised. Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Advisory messages about the captured scene, lighting and estimated CPU work. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Denoising": {
      "description": "How a denoised image is filtered.",
      "properties": {
        "backend": {
          "description": "For CPU ray tracing: `native_cpu`.",
          "type": [
            "string",
            "null"
          ]
        },
        "bypass": {
          "description": "What the filter leaves as rendered, in words.",
          "type": "string"
        },
        "checkpoints": {
          "description": "For CPU ray tracing: which checkpoint images are filtered, in words.",
          "type": [
            "string",
            "null"
          ]
        },
        "diagnostics_requested": {
          "description": "Whether the request asked for the guide mask (`denoise_diagnostics`).",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "guides": {
          "description": "The guide images the filter follows.",
          "type": "string"
        },
        "limitation": {
          "description": "What the filter can't do, in words.",
          "type": "string"
        },
        "method": {
          "description": "The filter: `edge_aware_atrous`.",
          "type": "string"
        },
        "optical_policy": {
          "description": "How mirrors and glass are filtered, in words.",
          "type": "string"
        },
        "outlier_policy": {
          "description": "What happens to isolated bright pixels, in words, or `disabled`.",
          "type": "string"
        },
        "output_stage": {
          "description": "Where in the pipeline the filter runs: `linear_before_tone_map`.",
          "type": "string"
        },
        "passes": {
          "description": "How many passes the filter makes, 1 to 3.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "raw_linear_accumulator_preserved": {
          "description": "Always true: the unfiltered linear image is kept.",
          "type": "boolean"
        },
        "raw_linear_exr_preserved": {
          "description": "For CPU ray tracing, always true: a kept linear EXR is unfiltered.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "settings": {
          "additionalProperties": true,
          "description": "The denoise settings, as the render crate gives them.",
          "type": "object"
        },
        "steps": {
          "description": "Each pass's step between taps, in pixels: 1, 2 and 4.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "work_units": {
          "description": "For CPU ray tracing: the filter's work, in words.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "method",
        "passes",
        "steps",
        "settings",
        "diagnostics_requested",
        "outlier_policy",
        "optical_policy",
        "guides",
        "bypass",
        "limitation",
        "raw_linear_accumulator_preserved",
        "output_stage"
      ],
      "type": "object"
    },
    "GpuChecked": {
      "description": "Check Render Request for a GPU request (`progressive: true`).",
      "properties": {
        "admission": {
          "additionalProperties": true,
          "description": "The cost the job was admitted with (triangles, scratch and total bytes, and the host's\nmemory where it has one), as the render crate gives it.",
          "type": "object"
        },
        "coats": {
          "description": "The setup's clear coats, as saved. Left out without any.",
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "denoising": {
          "anyOf": [
            {
              "$ref": "#/$defs/Denoising"
            },
            {
              "type": "null"
            }
          ],
          "description": "With denoising on: how the image is denoised. Left out otherwise."
        },
        "dielectric_boundaries": {
          "description": "The glass shapes the executor refracts through: `thin_sheet`, `closed_box` and\n`closed_mesh`. Empty for an executor without glass, and for a runtime request without it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "environment": {
          "additionalProperties": true,
          "description": "The environment's metadata, as the render crate gives it: an HDR's, or for a GPU request\nalso a gradient sky's. `null` without one, and for a CPU sky or constant environment, which\nare in `request`.",
          "type": [
            "object",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host": {
          "description": "The image host that would run it: `native_worker` or `cooperative`.",
          "type": "string"
        },
        "indirect_clamp": {
          "anyOf": [
            {
              "$ref": "#/$defs/IndirectClamp"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `clamp_indirect`: how indirect light is clamped."
        },
        "options": {
          "additionalProperties": true,
          "description": "The job's options, as the render crate gives them.",
          "type": "object"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "refraction": {
          "description": "Whether glass in the scene refracts.",
          "type": "boolean"
        },
        "request": {
          "additionalProperties": true,
          "description": "The image request the job would run, as the render crate gives it.",
          "type": "object"
        },
        "resolved": {
          "additionalProperties": true,
          "description": "The backend and executor the request resolved to, with the image's size and format, as the\nrender crate gives them.",
          "type": "object"
        },
        "retained_options_bytes": {
          "description": "The bytes the options keep while the job runs. `admission` counts them.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "scene_generation": {
          "description": "The design revision the scene was captured from.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "stage_panels": {
          "description": "How many passive stage panels the setup places.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "textures": {
          "additionalProperties": true,
          "description": "The surface maps the scene uses, as the render crate sums them up, or `null` without any.",
          "type": [
            "object",
            "null"
          ]
        },
        "transparency": {
          "description": "How transparency is rendered: `sorted_alpha_approximation` (raster), `opaque_only`,\n`coverage_alpha` (a transparent background) or `physical_transmission` (glass that\nrefracts).",
          "type": "string"
        }
      },
      "required": [
        "resolved",
        "admission",
        "request",
        "scene_generation",
        "host",
        "stage_panels",
        "environment",
        "textures",
        "transparency",
        "refraction",
        "dielectric_boundaries",
        "options",
        "retained_options_bytes"
      ],
      "type": "object"
    },
    "IndirectClamp": {
      "description": "How a GPU request's indirect light is clamped (`clamp_indirect`).",
      "properties": {
        "biased": {
          "description": "Always true: the clamp darkens real caustics and glints.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from_bounce": {
          "description": "The bounce the clamp starts from: 1, the first indirect one.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "keeps_hue": {
          "description": "Always true: a clamped contribution keeps its hue.",
          "type": "boolean"
        },
        "limit": {
          "description": "The largest contribution a path keeps.",
          "format": "double",
          "type": "number"
        },
        "limitation": {
          "description": "What the clamp changes beyond the image, in words.",
          "type": "string"
        }
      },
      "required": [
        "limit",
        "from_bounce",
        "keeps_hue",
        "biased",
        "limitation"
      ],
      "type": "object"
    },
    "RuntimeChecked": {
      "description": "Check Render Request for a runtime request (raster or CPU ray tracing).",
      "properties": {
        "admission": {
          "additionalProperties": true,
          "description": "The cost the job was admitted with (triangles, scratch and total bytes, and the host's\nmemory where it has one), as the render crate gives it.",
          "type": "object"
        },
        "coats": {
          "description": "The setup's clear coats, as saved. Left out without any.",
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "cpu_budget": {
          "description": "The CPU resource profile: `compact`, `studio` or `workstation`. Always `compact` for a\nraster request.",
          "type": "string"
        },
        "cpu_limits": {
          "additionalProperties": true,
          "description": "That profile's image, geometry, memory and work limits, as the render crate gives them.",
          "type": "object"
        },
        "denoising": {
          "anyOf": [
            {
              "$ref": "#/$defs/Denoising"
            },
            {
              "type": "null"
            }
          ],
          "description": "With denoising on: how the image is denoised. Left out otherwise."
        },
        "dielectric_boundaries": {
          "description": "The glass shapes the executor refracts through: `thin_sheet`, `closed_box` and\n`closed_mesh`. Empty for an executor without glass, and for a runtime request without it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "environment": {
          "additionalProperties": true,
          "description": "The environment's metadata, as the render crate gives it: an HDR's, or for a GPU request\nalso a gradient sky's. `null` without one, and for a CPU sky or constant environment, which\nare in `request`.",
          "type": [
            "object",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host": {
          "description": "The image host that would run it: `native_worker` or `cooperative`.",
          "type": "string"
        },
        "ignored_controls": {
          "description": "The setup's controls the raster image executor leaves out: `exposure_ev`,\n`environment_rotation` and `environment_intensity`, those not at their neutral value. Empty\nfor CPU ray tracing, which refuses them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "refraction": {
          "description": "Whether glass in the scene refracts.",
          "type": "boolean"
        },
        "request": {
          "additionalProperties": true,
          "description": "The image request the job would run, as the render crate gives it.",
          "type": "object"
        },
        "resolved": {
          "additionalProperties": true,
          "description": "The backend and executor the request resolved to, with the image's size and format, as the\nrender crate gives them.",
          "type": "object"
        },
        "retained_request_bytes": {
          "description": "The bytes the request's lights, environment and resource metadata keep while the job\nruns, in bytes. `admission` counts them.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "scene_generation": {
          "description": "The design revision the scene was captured from.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "stage_panels": {
          "description": "How many passive stage panels the setup places.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "stage_transport": {
          "description": "How the CPU ray tracer carries light, in words: direct and mirror light only, or path\nlighting through a finite number of bounces, through glass too where it refracts. A raster\nrequest gets the first.",
          "type": "string"
        },
        "textures": {
          "additionalProperties": true,
          "description": "The surface maps the scene uses, as the render crate sums them up, or `null` without any.",
          "type": [
            "object",
            "null"
          ]
        },
        "transparency": {
          "description": "How transparency is rendered: `sorted_alpha_approximation` (raster), `opaque_only`,\n`coverage_alpha` (a transparent background) or `physical_transmission` (glass that\nrefracts).",
          "type": "string"
        },
        "warnings": {
          "description": "Advisory messages about the captured scene, lighting and estimated CPU work.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "resolved",
        "admission",
        "request",
        "scene_generation",
        "host",
        "stage_panels",
        "environment",
        "textures",
        "transparency",
        "refraction",
        "dielectric_boundaries",
        "ignored_controls",
        "stage_transport",
        "cpu_budget",
        "cpu_limits",
        "retained_request_bytes"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/RuntimeChecked"
    },
    {
      "$ref": "#/$defs/GpuChecked"
    }
  ],
  "description": "What Check Render Request (`render.preflight`) returns: the request as a job would run it, and\nwhat it would cost, without queuing anything. The reply has the request's form.",
  "title": "RenderChecked"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
setup?: saved name OR settings?: full RenderSetup. A typed job selects raster/cpu_raytrace/gpu_path and its numerical options plus embedded HDR before dispatch; only replace and transient studio_weights may accompany it. Without job, the legacy runtime controls below remain available. See docs/render-settings.md. studio_weights?: three finite 0..1 visibility weights for raster or implicit GPU studio sources only; never saved. integrator?: raster (default) or raytrace; progressive?: false (registered GPU path, CPU integrator/LED options are mutually exclusive); texture_filtering?: false (GPU); CPU raytrace.texture_filtering?: false. Explicitly enables ray-footprint mip and bounded anisotropic map filtering on GPU, and bounded anisotropic filtering on CPU. GPU filtering off retains bilinear LOD0; CPU filtering off retains isotropic mip selection, using the coarsest available mip when footprint data is unavailable. samples?: 1..65536; max_depth?: 1..64; seed?: u32 for progressive; raytrace?: bounded runtime progressive/primary_samples/lights/punctual_lights/area_lights/area_samples/seed/exposure_ev/shadows/reflections/anisotropic_faces/emissions/surface_effects/dielectrics/environment options, only with raytrace. CPU raytrace.lens?: {aperture_radius_mm:0..10000000,focus_distance_mm:0.000001..1000000000}; positive aperture requires explicit CPU progressive sampling and a bounded perspective camera; absent/zero keeps the original CPU ray stream. See docs/render-thin-lens.md. CPU raytrace.volume?: one HomogeneousVolume box with world-mm min_mm/max_mm, extinction_per_mm:0..1000, RGB scattering_albedo:0..1 and anisotropy:-0.95..0.95. Positive extinction requires explicit Indirect lighting and cannot combine with Glass/SSS or surface Denoise. Physical eye/pupil prefixes and the orthographic line/box union preserve camera/model framing under existing ray/profile caps. See docs/render-cpu-volume.md. CPU raytrace.sun? uses the shared finite-disk Sun contract; raytrace.sky? uses {gradient,rotation_rad,intensity}. Both require explicit Indirect lighting, and gradient Sky excludes a constant/HDR environment. Their medium NEE uses the HG response/PDF and physical light source; see docs/render-cpu-celestial.md. CPU transparent_background?:false exports straight-alpha primary geometry coverage for fixed/progressive sampling; body/face opacity must remain 1, and active bloom/backdrop/photographic effects require opaque output. CPU raytrace.output?: {tone_map,finishing,backdrop,linear_exr}; shared presentation supports up to 8192 per side and 33554432 output pixels, CPU exposure remains raytrace.exposure_ev; raw FLOAT32 EXR is retained only at final completion. CPU raytrace.budget?: compact (legacy default), studio or workstation; see docs/render-cpu-resource-profiles.md for explicit image/geometry/memory/work limits. CPU raytrace.progressive?: {samples_per_pixel:1..profile limit, seed:u32}; requires primary_samples:1 and selected reflections.samples:1; area/LED sources and certified planar anisotropy/thin-sheet/axis-aligned-box dielectric continuations share the existing bounded transport and compatibility checks. See docs/render-cpu-progressive.md; environment?: {path: scoped HDR, expected_sha256?: inspected digest, rotation_radians: 0, intensity: 1, samples: 16} OR {resource: saved HDR digest, rotation_radians, intensity, samples}; embedded resources cannot combine with path/hash; explicit sRGB/D65 HDR primaries required. Opaque CPU preview with selected mirror/rough-specular reflections and certified planar anisotropy. HDR with rough reflections or anisotropy requires fully metallic selected bodies and all effective faces; unsupported combinations refuse. Optional raytrace.path:{max_depth:1..64} enables CPU diffuse/specular GI with matched rectangle/HDR light and BSDF MIS plus certified closed-mesh Glass. It requires explicit progressive camera sampling, primary_samples:1 and traced shadows; selected reflections and certified anisotropy refuse before HDR IO without changing intent. CPU Path dielectric subsurface?:{scattering_per_mm:0..100,anisotropy:-0.95..0.95} enables homogeneous free-flight/HG walks inside certified closed media; positive rates require denoising off. Contained light connections include scattering survival; closed refractive light connections and combining Glass with external volume remain unsupported. Absent path keeps the old certified thin_sheet/closed_box producer and refuses subsurface intent explicitly. See docs/render-cpu-general-glass.md and render-raytrace-dielectrics.md. CPU emissions are visible radiance and may light neighbors through sampled Path continuation, without mesh-emitter next-event sampling; surface_effects change roughness/shading normals without geometry changes. led_strip?: continuous world-mm LED rectangle recipe; led_samples?: 1/4/16/64 for the whole strip, default16. At most8directional+8punctual+4rectangle/LED sources; shared area N. See docs/render-light-union.md. transparent_background?: false; replace?: false. With progressive:true, raytrace instead accepts GPU dielectrics/clear_coats/textures; environment instead accepts tagged hdr/embedded_hdr/sky with rotation_rad/intensity; file hdr supports expected_sha256, embedded_hdr uses a document resource digest. See docs/render-hdr-resources.md. GPU lens, studio lighting, tone_map, denoise, clamp_indirect?: 0.000001..1000000 (biased; caps each contribution from the first bounce on, keeping its hue; see docs/render-path.md), bounded finishing/backdrop and linear_exr retention are also available. CPU raytrace and GPU top-level controls accept supersampling:1|2 (default 1; doubles internal width and height at 2, averages scene-linear premultiplied samples before tone mapping, exports selected dimensions), denoise_settings:{passes:1..3,strength:0..1,firefly_suppression:bool,optical_filter:bool}, and denoise_diagnostics:false. Optical filtering defaults to true for eligible mirror/glass guides; optical_filter:false restores legacy opaque-only display denoising. Guides and diagnostics retain their independent eligibility policy and conservative highlight protection. CPU raytrace.threads:0..64 selects bounded automatic workers at 0 (default), serial work at 1 or an explicit count from 2 through 64. Resource checks include internal image buffers and worker scratch. See docs/render-quality-controls.md. Both path tracers accept optional metal_energy_compensation: true for rough isotropic metals (inside CPU raytrace or top-level GPU). Both methods accept optional caustics {photons:1..1048576,radius_mm:0.000001..1000000,max_depth:1..64,seed:u32,area_lights?:false,environment?:false,guided_emission?:false,refresh_per_pass?:false} (inside CPU raytrace; top-level GPU). Optical assignments accept optional model {roughness:0..1,dispersion?:{abbe_number:5..200},thin_film?:{ior:1..3,thickness_nm:0..100000}}. CPU advanced models require Path; rough sheets require straight transmitted shadows off. See docs/render-glass-material-models.md. GPU adaptive?: {pilot_samples:16..256,min_samples:16..samples,relative_error:0..1,absolute_error:0.000001..1000000,coverage_error:0.001..0.25} allocates independent production budgets; pilots are discarded, not a certified error guarantee. transmission_samples?:1|2|4 stratifies the first Fresnel branch with extra path cost. volume?:{min_mm:[x,y,z],max_mm:[x,y,z],extinction_per_mm:0..1000,scattering_albedo:[r,g,b],anisotropy:-0.95..0.95} is one finite homogeneous world-mm medium; active media require explicit lighting/environment and refuse glass, denoise and multiple transmission strata. These fields also persist in GPU job.options. See docs/render-materials/TRANSPORT-MASTER-BATCH-2026-10-23.md; see docs/render-transmission.md, render-environment.md, render-runtime-textures.md, render-thin-lens.md, render-studio-lighting.md and render-denoise.md. Optional CPU raytracing requires a raytrace-cpu build and native host, checked before scene capture. Stale geometry is rejected. See docs/render-jobs.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.preflight",
  "label": "Check Render Request",
  "panel": "",
  "params": "setup?: saved name OR settings?: full RenderSetup. A typed job selects raster/cpu_raytrace/gpu_path and its numerical options plus embedded HDR before dispatch; only replace and transient studio_weights may accompany it. Without job, the legacy runtime controls below remain available. See docs/render-settings.md. studio_weights?: three finite 0..1 visibility weights for raster or implicit GPU studio sources only; never saved. integrator?: raster (default) or raytrace; progressive?: false (registered GPU path, CPU integrator/LED options are mutually exclusive); texture_filtering?: false (GPU); CPU raytrace.texture_filtering?: false. Explicitly enables ray-footprint mip and bounded anisotropic map filtering on GPU, and bounded anisotropic filtering on CPU. GPU filtering off retains bilinear LOD0; CPU filtering off retains isotropic mip selection, using the coarsest available mip when footprint data is unavailable. samples?: 1..65536; max_depth?: 1..64; seed?: u32 for progressive; raytrace?: bounded runtime progressive/primary_samples/lights/punctual_lights/area_lights/area_samples/seed/exposure_ev/shadows/reflections/anisotropic_faces/emissions/surface_effects/dielectrics/environment options, only with raytrace. CPU raytrace.lens?: {aperture_radius_mm:0..10000000,focus_distance_mm:0.000001..1000000000}; positive aperture requires explicit CPU progressive sampling and a bounded perspective camera; absent/zero keeps the original CPU ray stream. See docs/render-thin-lens.md. CPU raytrace.volume?: one HomogeneousVolume box with world-mm min_mm/max_mm, extinction_per_mm:0..1000, RGB scattering_albedo:0..1 and anisotropy:-0.95..0.95. Positive extinction requires explicit Indirect lighting and cannot combine with Glass/SSS or surface Denoise. Physical eye/pupil prefixes and the orthographic line/box union preserve camera/model framing under existing ray/profile caps. See docs/render-cpu-volume.md. CPU raytrace.sun? uses the shared finite-disk Sun contract; raytrace.sky? uses {gradient,rotation_rad,intensity}. Both require explicit Indirect lighting, and gradient Sky excludes a constant/HDR environment. Their medium NEE uses the HG response/PDF and physical light source; see docs/render-cpu-celestial.md. CPU transparent_background?:false exports straight-alpha primary geometry coverage for fixed/progressive sampling; body/face opacity must remain 1, and active bloom/backdrop/photographic effects require opaque output. CPU raytrace.output?: {tone_map,finishing,backdrop,linear_exr}; shared presentation supports up to 8192 per side and 33554432 output pixels, CPU exposure remains raytrace.exposure_ev; raw FLOAT32 EXR is retained only at final completion. CPU raytrace.budget?: compact (legacy default), studio or workstation; see docs/render-cpu-resource-profiles.md for explicit image/geometry/memory/work limits. CPU raytrace.progressive?: {samples_per_pixel:1..profile limit, seed:u32}; requires primary_samples:1 and selected reflections.samples:1; area/LED sources and certified planar anisotropy/thin-sheet/axis-aligned-box dielectric continuations share the existing bounded transport and compatibility checks. See docs/render-cpu-progressive.md; environment?: {path: scoped HDR, expected_sha256?: inspected digest, rotation_radians: 0, intensity: 1, samples: 16} OR {resource: saved HDR digest, rotation_radians, intensity, samples}; embedded resources cannot combine with path/hash; explicit sRGB/D65 HDR primaries required. Opaque CPU preview with selected mirror/rough-specular reflections and certified planar anisotropy. HDR with rough reflections or anisotropy requires fully metallic selected bodies and all effective faces; unsupported combinations refuse. Optional raytrace.path:{max_depth:1..64} enables CPU diffuse/specular GI with matched rectangle/HDR light and BSDF MIS plus certified closed-mesh Glass. It requires explicit progressive camera sampling, primary_samples:1 and traced shadows; selected reflections and certified anisotropy refuse before HDR IO without changing intent. CPU Path dielectric subsurface?:{scattering_per_mm:0..100,anisotropy:-0.95..0.95} enables homogeneous free-flight/HG walks inside certified closed media; positive rates require denoising off. Contained light connections include scattering survival; closed refractive light connections and combining Glass with external volume remain unsupported. Absent path keeps the old certified thin_sheet/closed_box producer and refuses subsurface intent explicitly. See docs/render-cpu-general-glass.md and render-raytrace-dielectrics.md. CPU emissions are visible radiance and may light neighbors through sampled Path continuation, without mesh-emitter next-event sampling; surface_effects change roughness/shading normals without geometry changes. led_strip?: continuous world-mm LED rectangle recipe; led_samples?: 1/4/16/64 for the whole strip, default16. At most8directional+8punctual+4rectangle/LED sources; shared area N. See docs/render-light-union.md. transparent_background?: false; replace?: false. With progressive:true, raytrace instead accepts GPU dielectrics/clear_coats/textures; environment instead accepts tagged hdr/embedded_hdr/sky with rotation_rad/intensity; file hdr supports expected_sha256, embedded_hdr uses a document resource digest. See docs/render-hdr-resources.md. GPU lens, studio lighting, tone_map, denoise, clamp_indirect?: 0.000001..1000000 (biased; caps each contribution from the first bounce on, keeping its hue; see docs/render-path.md), bounded finishing/backdrop and linear_exr retention are also available. CPU raytrace and GPU top-level controls accept supersampling:1|2 (default 1; doubles internal width and height at 2, averages scene-linear premultiplied samples before tone mapping, exports selected dimensions), denoise_settings:{passes:1..3,strength:0..1,firefly_suppression:bool,optical_filter:bool}, and denoise_diagnostics:false. Optical filtering defaults to true for eligible mirror/glass guides; optical_filter:false restores legacy opaque-only display denoising. Guides and diagnostics retain their independent eligibility policy and conservative highlight protection. CPU raytrace.threads:0..64 selects bounded automatic workers at 0 (default), serial work at 1 or an explicit count from 2 through 64. Resource checks include internal image buffers and worker scratch. See docs/render-quality-controls.md. Both path tracers accept optional metal_energy_compensation: true for rough isotropic metals (inside CPU raytrace or top-level GPU). Both methods accept optional caustics {photons:1..1048576,radius_mm:0.000001..1000000,max_depth:1..64,seed:u32,area_lights?:false,environment?:false,guided_emission?:false,refresh_per_pass?:false} (inside CPU raytrace; top-level GPU). Optical assignments accept optional model {roughness:0..1,dispersion?:{abbe_number:5..200},thin_film?:{ior:1..3,thickness_nm:0..100000}}. CPU advanced models require Path; rough sheets require straight transmitted shadows off. See docs/render-glass-material-models.md. GPU adaptive?: {pilot_samples:16..256,min_samples:16..samples,relative_error:0..1,absolute_error:0.000001..1000000,coverage_error:0.001..0.25} allocates independent production budgets; pilots are discarded, not a certified error guarantee. transmission_samples?:1|2|4 stratifies the first Fresnel branch with extra path cost. volume?:{min_mm:[x,y,z],max_mm:[x,y,z],extinction_per_mm:0..1000,scattering_albedo:[r,g,b],anisotropy:-0.95..0.95} is one finite homogeneous world-mm medium; active media require explicit lighting/environment and refuse glass, denoise and multiple transmission strata. These fields also persist in GPU job.options. See docs/render-materials/TRANSPORT-MASTER-BATCH-2026-10-23.md; see docs/render-transmission.md, render-environment.md, render-runtime-textures.md, render-thin-lens.md, render-studio-lighting.md and render-denoise.md. Optional CPU raytracing requires a raytrace-cpu build and native host, checked before scene capture. Stale geometry is rejected. See docs/render-jobs.md",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | input: modified |
| [0.57.0](../../0.57.0/commands/render.preflight.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.preflight.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.preflight.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.preflight.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.preflight.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.preflight.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
