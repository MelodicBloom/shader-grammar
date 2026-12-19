# AETHER Creative Observatory — build specification v0.1

**Status: draft for review; specification only.** No implementation, deployment, hardware performance or participant-study success is claimed. Working visual baseline: **B / Creative Observatory**, with restrained material lighting informed by the research below. The user has requested a concrete process and specification; the prior generated boards are illustrative references, not measured renderer output or a recorded final art-direction approval.

The parameter registry is [parameters.json](parameters.json). Constants and defaults there are normative for this draft. Changes require a spec-version change and fixture review. “MUST” identifies an acceptance requirement; “target” identifies an unverified goal. Parameter “energy” is replaced by **Expansion** and kept separate from exposure. All geometry coordinates are dimensionless.

## 1. Purpose, values and scope

Primary outcome: a person can discover an interesting form, manipulate it confidently, compare a controlled change, and reproduce the result.

Values, in priority order:

1. **Truthful depth:** actual 3D coordinates, perspective and depth occlusion.
2. **Causal clarity:** shape, pose, camera, appearance and animation have separate state contracts.
3. **Recoverability:** meaningful changes have bounded outcomes and a visible route back.
4. **Reproducibility:** scene intent is portable; exact raster identity is scoped to a recorded render environment.
5. **Inclusive control:** keyboard and touch alternatives for every essential gesture; reduced motion.
6. **Visual restraint:** material, light and motion earn their cost by improving form recognition.
7. **Honest evidence:** correctness, preference, comprehension and performance are reported separately.

In scope: one interactive sculpture, three known fixtures, Shape/View/Appearance/Compare controls, three view bookmarks, reference comparison, guided invariant inquiry, versioned links, scene/comparison JSON and PNG export, fallback and context recovery.

Deferred: audio input, gyroscope, WebXR, physical force simulation, physical energy claims, multiplayer, freeform node editors, a general image-to-3D solver, live AI personas and unbounded random effects. Do not introduce those dependencies during this iteration.

## 2. Baseline and known issues

Current source lives at `experiments/aether-observatory/` in `MelodicBloom/shader-grammar`. The inspected source uses raw WebGL2, ES modules, GLSL ES3.00, Node 22 in CI, Playwright 1.56.1 and Ubuntu 24.04. Preserve existing application routes `/` and `/applications.html`.

The prior fresh local-build review found:

- Inquiry results preserved canonical state yet enlarged the canvas 753.75→848.75 px: **+95 px**. This becomes a regression fixture.
- At 390 × 844 the Expansion/Energy input started near 1056 px while the sculpture ended near 694 px.
- Essential labels/help were 12 px and 9–10 px respectively.
- Five sampled authored contrast pairs passed 4.5:1; this does not establish full accessibility compliance.

Historical v2 evidence: 41 functional browser assertions passed; completed rendering including readback measured 74.97 ms at 1023 × 783 on software rendering. That is not a normal-frame GPU benchmark and is not a fair comparison to an unmeasured v3 pipeline. Historical receipts stay archived; they do not satisfy v3 gates.

**Mathematical correction:** v2's `w=v+pi*T*sin(2u+phi)` on a circular tube reparameterizes a complete circle. T changes contour paths and finite tessellation, not the continuous surface point set. V3 therefore uses a genuinely rotated **elliptical** tube section. A comparison of corresponding vertices alone is not enough to prove a change of shape.

## 3. Process and gates

| Stage | Work | Reviewable output | Exit condition |
|---|---|---|---|
| S0: freeze baseline | Record source revision, current routes, fixtures, screenshots and historical limits | Baseline receipt | Existing work preserved; facts separated from targets |
| S1: resolve contracts | Review this spec, parameter registry, design baseline and open decisions | Updated spec and decision log | Semantics, units, compatibility policy and layout contract explicit |
| S2: verify mathematics | Implement pure surface, derivative, transform and normalization functions first | Model tests and fixture receipts | Closure, regularity, true torsion, rotation and bounds tests pass |
| S3: fix layout and commands | Stable canvas, DOM controls, labeled XYZ aid, pure reducer, gesture history | Desktop/portrait/landscape workflow captures |0 px canvas drift on results/panels; scene visible while editing |
| S4: develop material | Compare existing-style contours with proposed lit contours at identical v3 fixtures | Controlled stills and timing data | Readable aperture/front-back separation; no rendering error or uncontrolled state |
| S5: add comparison/inquiry | Immutable A/B snapshots, explicit alignment, measured questions, replay/export | E2E task receipts | Hold/cancel/restore/replay are exact in their defined scope |
| S6: verify and review | Functional, visual, accessibility, performance and formative participant checks | Separate result tables and named limitations | Required gates pass; incomplete hardware evidence remains explicitly open |
| S7: package/publish | Commit reviewed source; build immutable artifact; deploy with current audience; retain rollback | Source SHA, saved version, deployment URL, receipt | Exact tested artifact published; native deployment reports success |

No application rebuild starts as part of this specification task. During implementation, each meaningful change records: requirement ID → action → expected outcome → evidence → decision. No effect is accepted merely because it looks more elaborate.

## 4. Requirements and done/failure contract

| ID | MUST requirement | Verification |
|---|---|---|
| G01 | A real closed 3D surface with nonzero thickness; correct depth occlusion | Mathematical model checks, side/edge captures, depth-buffer check |
| G02 | X/Y/Z are rigid **object** rotations; camera distance is separately labeled | Matrix tests, state diffs, axis interaction checks |
| G03 | Torsion changes the ellipse's spatial orientation, not only vertex labels | Analytic support-radius check at fixed u; silhouette/section checks |
| U01 | Inspector results/help do not change the canvas rectangle | Compare DOM rectangle before/after; delta 0 px |
| U02 | Mobile shows active control and sculpture simultaneously |390 × 844 and 844 × 390 flow captures |
| U03 | Rotate/Roll are visible modes with slider and keyboard equivalents | Touch and keyboard E2E |
| D01 | All render-affecting inputs are bounded and versioned | Codec/schema/normalization tests |
| D02 | One changed gesture is one undoable command; cancellation restores start | Gesture, cancellation and undo tests |
| D03 | Same state/environment redraw and restore are byte-identical | Fixed-fixture readback comparison |
| C01 | A is immutable; comparison changes display only | Identity/state/rollback tests |
| C02 | Shape comparison requires aligned pose, camera, phase, appearance and render environment | Alignment and incompatibility tests |
| A01 | Essential actions work without hidden gestures or color alone | Keyboard/touch review, labeled icons/gizmo |
| A02 | Reduced motion starts paused and jumps bookmarks to endpoints | Browser preference tests |
| E01 | WebGL failure/context loss shows one labeled fallback and preserves scene intent | Simulated unavailable/lost/restored context tests |
| P01 | Named hardware meets the defined performance target | Hardware receipt; cannot be inferred from software CI |

Done means required requirements pass with source, environment, fixtures and limits recorded. Failure includes shader/link errors, false 3D, state drift, wrong comparison, silent renderer migration, viewport movement during a controlled trial, unrecoverable interaction or presenting an untested target as a measured result. Functional CI green does not imply hardware performance sign-off.

## 5. Environment and architecture

- **Runtime:** buildless static HTML/CSS/JavaScript ES modules; WebGL2; shaders start `#version 300 es` and use highp where supported. One WebGL context owns the primary sculpture. HTML/SVG owns controls, labels, focus and the orientation gizmo.
- **Development:** Node 22 baseline matching the repository. Add a reproducible dependency lock and use `npm ci` in implementation CI. Preserve current pinned Playwright initially; any upgrade is a separate compatibility change with a recorded browser version. JSDoc plus checkJs, or equivalent strict TypeScript boundary checking, may type the contract without replacing the app framework.
- **CI:** Ubuntu 24.04; Chromium/SwiftShader for deterministic functional checks; optional GPU queries reported as unsupported when absent. CI must run on proposed branches/PRs, not only after merging to main. Browser environments and exact package/browser revisions go into receipts.
- **Browser verification:** record stable Chrome/Edge, Firefox, macOS Safari and iOS Safari versions actually tested. Minimum capability is WebGL2; unsupported devices get an explicitly labeled still fallback. Do not claim an entire browser family is covered by one Chromium run.
- **Hosting:** retain the current Sites project, route and audience. Preserve the source/publication SHA relationship. No sharing/access change is part of this build.
- **Local services:** follow selected Cloud environment preview guidance; avoid managed ports; no server is required for model-only tests.
- **Assets:** use original geometry and shader code; source fonts/icons locally after verifying their licenses. Essential icons are explicit SVG, not font-dependent glyphs. No runtime generation API, telemetry or new account is required.

Proposed modules and ownership:

| Module | Responsibility |
|---|---|
| `model` | Surface and analytic derivatives; independent of UI/GPU |
| `state` | Typed state, constraints, pure reducer, gesture/history semantics |
| `codec` | Versioned scene/comparison links, validation and migrations |
| `renderer` | GPU resources, one render pipeline, readiness, disposal and context lifecycle |
| `appearance` | Immutable material/light definitions and linear-color pipeline |
| `ui` | DOM/SVG layout, commands, focus, accessible announcements |
| `inquiry` | Fixed sampling, invariant results and bounded worker messages |
| `capture` | Explicit output dimensions, render receipts, PNG and JSON exports |

## 6. State and wire protocols

Portable `SceneV3` contains:

```ts
type SceneV3 = {
  schemaVersion: 3;
  modelVersion: 'elliptic-torus-v3';
  rendererVersion: 'lit-contours-v3';
  geometry: { expansion: number; harmonics: number; torsion: number };
  pose: { rx: number; ry: number; rz: number }; // degrees; Rz*Ry*Rx
  camera: { distance: number; projection: 'perspective'; fovY: 42;
            near: 0.1; far: 30; fitRule: 'portrait-v1' };
  appearance: { hue: number; exposure: number; contourOpacity: number;
                contourCount: 24|48; contourWidth: number;
                material: 'graphite-satin-v1'; lightRig: 'studio-v1'; bloom: 0 };
  clock: { phase: number }; // degrees; playback is runtime state
  render: { quality: 'reference'|'balanced'|'low' };
};
```

Runtime state holds playback origin, active gesture, immutable reference A, current B, display A/B, active inspector, undo history and transition progress. These are not silently conflated with the scene.

Links use an explicit envelope `{schemaVersion:3, kind:'scene', scene}` or `{schemaVersion:3, kind:'comparison', referenceA, currentB, compareMode}`. Share opens paused; comparison opens showing B. By default CopyView saves B, while CopyComparison explicitly includes A and B. A has no implicit cross-session persistence until exported/shared.

Parse → structural/version validation → finite-number validation → bounded normalization → canonical key order → renderer selection. Reject unknown versions/enums/fields and malformed structures visibly without replacing the existing state. Clamp finite numeric bounds with a visible normalization notice; never pass NaN/Infinity to shaders. Saved payloads contain all required fields. Normalize angular wraps after quantization so rounding cannot produce 180 degrees or 360 degrees outside the canonical half-open range.

URL input takes precedence over default fixtures. No hidden localStorage setting may override it. Copy uses replaceState; an observed Back/Forward/hash change restores the corresponding payload paused. If an encoded URL exceeds 8192 bytes, offer JSON download rather than truncating fields. UI text is escaped; decoding uses no executable evaluation.

Separate portable intent from a **RenderReceipt**: CSS scene dimensions, framebuffer dimensions, effective pixel ratio, requested quality, actual antialiasing, output encoding, shader/model/renderer revisions, browser/OS/GPU, optional extension availability and source SHA. Device DPR is not a portable promise of pixel equality. Exact comparison requires the same resolved environment.

V2→v3 changes geometry and material. Preserve an isolated legacy v2 renderer for exact legacy replay, or label explicit migration as a changed representation before changing published link behavior. Never call a migrated v2 image an exact replay.

## 7. Parameters and fixtures

| Parameter | Bounds; step | Default | Group |
|---|---|---:|---|
| Expansion E |0–1;0.01 |0.65 | Geometry only |
| Harmonics n | Integer 3–12 |6 | Geometry |
| Torsion T |0–1;0.01 |0.38 | True elliptic-section twist |
| Hue H |0–1 cycles;0.01 |0.48 | Appearance only |
| Exposure gain g |0.6–1.6;0.05 |1 | Appearance only |
| Contour strength o |0.2–0.65;0.05 |0.45 | Appearance only |
| Contour count Nv |{24,48} |48 | Appearance only |
| Contour width W |0.75–1.5CSS px;0.25 |1 | Appearance only |
| Object X/Y/Z |[-180,180) degrees;0.1 |52,-18,16 | Pose |
| Camera distance d |2.8–6.5 model units;0.01 |4.2 | Camera |
| Phase phi |[0,360) degrees;0.001 |0 | Clock |

Use radians inside formulas. The ellipse ratio is fixed eta = 0.72, not another default slider. Lighting, material constants, FOV and quality are immutable versioned profiles. No material variable may read E as an emission multiplier in v3; brightness may still change visibly because a geometry edit changes normals and occlusion.

The registry defines Resonance, SolarBloom and Afterglow. Each fixture inherits appearance defaults and a named quality profile. A fixture receipt stores the complete resolved state, not only overrides. Also test minimum/maximum bounds, n=12/E=1/T=1, all three canonical views and malformed input.

## 8. Mathematical model

### 8.1 A genuinely twisted toroidal surface

Let u,v lie in [0, 2pi), E,T in [0,1], n be an integer 3–12 and phi the saved phase in radians.

```text
R(u) = .76 + .12E + .09 sin(nu + phi)
a = .22 + .07E
b = .72a
h(u) = .055E sin(nu + phi)
alpha(u) = pi T sin(2u + phi)
X(v) = a cos(v)
Y(v) = b sin(v)
q_r = cos(alpha) X - sin(alpha) Y
q_z = sin(alpha) X + cos(alpha) Y
r = R + q_r
p(u,v) = (r cos(u), r sin(u), h + q_z)
```

This rotates an anisotropic ellipse in the radial/Z plane. Using `(a cos(v+alpha),b sin(v+alpha))` would merely relabel the ellipse; that is not the v3 formula.

The surface closes in both u and v because n is integer and alpha is periodic. Its radial coordinate obeys `r >= R-a >= .45+.05E >0`, preserving an aperture and avoiding collapse to the axis. Its section is regular because a,b > 0. At each positive polar angle u, the full section is an ellipse in a unique radial plane; this supplies a useful nonintersection argument for the allowed domain. The draft is an artistic geometric construction, not a wave-equation solution or a power source.

Torsion must be tested with a parameterization-independent quantity. At fixed u, the outer radial support is:

`r_max = R + sqrt(a^2 cos(alpha)^2 + b^2 sin(alpha)^2)`.

For a circle a=b this does not depend on alpha; for v3 a != b it generally does. Test at nontrivial u, not only where alpha is 0 or pi.

### 8.2 Analytic derivatives and normals

```text
R_u = .09n cos(nu+phi)
h_u = .055En cos(nu+phi)
alpha_u = 2pi T cos(2u+phi)
q_ru = -alpha_u q_z
q_zu =  alpha_u q_r
q_rv = -a cos(alpha) sin(v) - b sin(alpha) cos(v)
q_zv = -a sin(alpha) sin(v) + b cos(alpha) cos(v)
r_u = R_u + q_ru
p_u = (r_u cos(u)-r sin(u), r_u sin(u)+r cos(u), h_u+q_zu)
p_v = (q_rv cos(u), q_rv sin(u), q_zv)
N = normalize(cross(p_u,p_v))
```

Normalize again after interpolation. Model rotation transforms normals by the same rigid rotation. Nonuniform scale is excluded; adding it would require an inverse-transpose normal matrix and another model contract.

### 8.3 Rotation and projection

Right-handed frame: +X right, +Y up, +Z toward a camera located at (0,0,d). The camera looks toward the origin. The unrotated ring lies in XY. Use standard right-handed Rx,Ry,Rz on column vectors:

`p_world = Rz(rz) Ry(ry) Rx(rx) p`.

Check `R^T R=I` and det(R)=+1; measure pairwise-distance invariance. Angle wrapping is `wrap(x)=((x+180)%360+360)%360-180`. Multiple Euler triples can represent the same rotation; canonical field equality does not imply a unique physical orientation representation.

For aspect A=width/height, `d_render=d/min(1,A)` and `f=cot(42°/2)`. With D=d_render-z:

```text
clip = (f*x/A, f*y, (far+near)/(far-near)*D - 2*far*near/(far-near), D)
near=.1; far=30
```

The default distance is the full-form fixture; smaller distances deliberately allow close crops. Resizing is a render-environment change, not a geometry edit. Panels/results MUST NOT resize the scene during an experiment. The XYZ gizmo uses the very same rotation matrix, with labeled axes; it cannot use a separate guessed orientation.

### 8.4 Playback and authored view transitions

Playback uses an absolute origin, not accumulated per-frame deltas:

`phi(t)=mod(phi0 + (pi/15)*(t-t0), 2pi)`.

Canonical state stores sampled phase. On pause, edit, reference capture or share, sample once and normalize. Backgrounding pauses without a catch-up jump. No inertial spin or gyroscope input is included.

Bookmark duration 450 ms. Let `s=clamp(elapsed/450 ms,0,1)`, `e(s)=s*s*(3-2*s)` and `Delta_i=wrap(target_i-start_i)`. Evaluate `theta_i=wrap(start_i+Delta_i*e(s))`, then assign the exact target at completion. This is shortest-per-Euler-axis interpolation, not a claim of an SO(3) geodesic; the 180-degree tie follows wrap to -180. Hero=(52,-18,16), Front=(0,0,0), Side=(0,90,0). Bookmarks do not change shape, phase or distance. Reduced motion jumps immediately. Escape restores the start without committing history. A direct edit may interrupt: commit the normalized displayed pose as one partial-transition command, then start the new command; no lost or queued input.

## 9. Art direction and render pipeline

Design tokens are in the registry. The sculpture leads; mint marks actions, cyan/blue carries the artwork, and axis colors always have X/Y/Z labels. Primary controls 14–16 px, help 12–14 px, touch hit areas at least 44 × 44 CSS px. These are design targets and do not substitute for accessibility testing.

Desktop: compact masthead, stable dominant scene, inspector approximately 320 px, persistent transport/reference/share controls. Portrait: stable upper scene and bounded lower control area; at 390 × 844 reserve at least 300 CSS px visible scene height and keep the active 44 px control visible. Landscape 844 × 390: compact masthead, scene plus approximately 260 px side panel, with no long stack preceding the sculpture. Smaller heights may reduce text and collapse optional panels; never hide the only control or the entire sculpture. Focused numeric input/keyboard-open mode retains context or a visible scene preview and a clear return action.

The semantic design contract locks stable viewport, real depth, separate control groups, visible roll, reference comparison and readable labels. Exact spacing and nonessential ornament remain adjustable. Preserve the mobile/landscape intent of the proposed B boards; final implementation requires visual review against them.

### Material and lighting

Start with an opaque graphite shell, restrained contour emission, no bloom, no particles and no automatic exposure. Lights are fixed in **world coordinates**, so rotating the object changes its illumination even though shape is preserved. Do not call that a camera-only lighting-invariant edit.

For azimuth psi and elevation epsilon, the unit direction **toward the light** is:

`L=(cos(epsilon)cos(psi), cos(epsilon)sin(psi), sin(epsilon))`.

Registry values: key 135° / 45° / intensity 1; fill 315° / 30° / intensity .2; rim 45° / -30° / intensity .15; ambient .04. All colors are explicit sRGB hex values converted to linear before lighting. Light/profile IDs are immutable; changes create new profile versions.

Use a deliberately stylized diffuse+BlinnPhong material, not an unimplemented “physical roughness” control. Let V=normalize(camera-p), H_j=normalize(L_j+V), kd=.82, ks=.18 and m=48. Specular is 0 when N·Lj <= 0 or L+V degenerates.

```text
C_surface = .04*c_base + sum_j I_j*c_light_j *
            (kd*c_base*max(N dot L_j,0) + ks*max(N dot H_j,0)^m)
```

All multiplication of RGB terms is component-wise. The legacy E-driven emission factor is removed.

Palette baseline: `c_palette=.52+.48*cos(2pi*(H + (.00,.20,.38)))`, treated as a bounded linear artistic color. Any future angular variation is a separately specified versioned formula, not an unrecorded time effect.

Candidate analytic contours, evaluated on the actual depth-tested surface:

```text
t = Nv*v/(2pi)
d = abs(fract(t+.5)-.5)
pixelDistance = d/max(fwidth(t),1e-5)
coverage = 1-smoothstep(Wfb/2, Wfb/2+1, pixelDistance)
Wfb = Wcss*effectivePixelRatio
lambda = contourOpacity*coverage
C_linear = C_surface + lambda*contourEmissionGain*c_palette
C_mapped = (exposure*C_linear)/(1+exposure*C_linear)
```

Here W is the nominal full-coverage contour width; the formula adds a one-framebuffer-pixel antialias feather on each side. Record both the nominal width and this feather policy.

Apply the standard piecewise linear-to-sRGB transfer exactly once. With x linear: `12.92x` for x<=.0031308; otherwise `1.055*x^(1/2.4)-.055`. Source sRGB conversion is `s/12.92` for s<=.04045, otherwise `((s+.055)/1.055)^2.4`.

Preferred candidate: one opaque surface pass, depth test/write on, blending off, back-face culling on after winding verification. Compute contours before tone mapping; use an opaque default framebuffer and a defined dark background. This avoids inconsistent color blending and extra line/point passes. It is a proposal to profile, not a proved speed improvement. If line geometry wins visual/performance review, retain it as a distinct versioned renderer with an explicitly linear compositing strategy. Do not silently switch implementations in deterministic captures.

Reference quality: 192 × 48 segments, DPR 1, antialias false. Balanced requests 192 × 48, DPR cap 1.5 and antialias true; record actual context attributes. Low uses 128 × 32, DPR 1, antialias false. Use one sculpture and bounded GPU resources; reuse buffers, pause redraw when unchanged, and dispose/recreate on context loss. Quality changes are explicit commands. No hidden adaptive quality during comparison/capture.

Context creation requests depth, an opaque framebuffer, profile-specific antialiasing, no stencil and no preserved drawing buffer. Capture therefore uses an explicit render/copy path. Record actual context attributes. If a quality change requires different creation attributes, dispose and recreate the renderer/canvas through a controlled lifecycle while preserving canonical state and the scene rectangle; never claim that calling getContext again changes existing attributes. Only one renderer owns the focal scene at a time.

Expose readiness for the requested scene revision: shaders linked, buffers available, fonts settled for UI captures, target framebuffer drawn, and no active gesture or transition for a deterministic capture. Tests await a readiness promise/event rather than sleeping an arbitrary duration. On context loss, suspend drawing and retain state; on restoration, rebuild resources and redraw. Show a clearly labeled fallback only when the primary renderer cannot render, never behind an active WebGL scene.

## 10. Commands, functions and interaction protocol

Proposed public functions:

```ts
normalizeScene(input: unknown): ValidationResult<SceneV3>;
surfacePoint(u: number, v: number, geometry: Geometry, phase: number): Vec3;
surfaceDerivatives(u: number, v: number, geometry: Geometry, phase: number): Derivatives;
rotationMatrix(pose: Pose): Mat3;
projectPoint(point: Vec3, camera: Camera, receipt: RenderReceipt): Vec4;
reduce(session: Session, command: Command): Session;
evaluatePhase(origin: PhaseOrigin, timeMs: number): number;
evaluateBookmark(start: Pose, target: Pose, progress: number): Pose;
encodeView(scene: SceneV3): string;
decodeView(payload: string): ValidationResult<ViewEnvelope>;
render(scene: SceneV3, receipt: RenderReceipt): RenderResult;
whenRenderReady(revision: number): Promise<RenderReceipt>;
measureInvariants(scene: SceneV3, samples: FixedSampleSet): InvariantResult;
exportFrame(scene: SceneV3, outputProfile: OutputProfile): Promise<ExportReceipt>;
```

Commands are a closed discriminated union: `SetGeometry`, `SetAppearance`, `SetPose`, `SetCamera`, `SetPhase`, `BeginGesture`, `PreviewGesture`, `CommitGesture`, `CancelGesture`, `Undo`, `Redo`, `SetReference`, `AlignForShapeCompare`, `BeginCompare`, `EndCompare`, `ApplyBookmark`, `CancelBookmark`, `ResetShape`, `ResetView`, `ResetScene`, `Play`, `Pause`, `SetQuality`, `LoadScene`.

Interaction rules:

- Capture baseline and phase once on gesture start. Activate drag after 4 CSS px. Drag X/Y maps to .4 degrees per CSS px; roll is a visible separate mode. Compute previews from the captured baseline rather than accumulating deltas. A changed gesture creates one history record; a tap/no-op creates none. Keep at most 100 records.
- Pointer cancellation, unexpected capture loss and Escape restore the baseline without history. Normal pointerup commits before releasing capture. Ignore unrelated pointer IDs. Provide keyboard and numeric alternatives while preserving standard text-input behavior.
- Every scene edit pauses phase. Undo/Redo restores the complete canonical snapshot paused. Reference A remains independent unless an explicit reference command changes it.
- Presets are clearly named **whole-scene presets** in this iteration. Reset shape, Reset view and Reset scene have distinct scopes.
- SetReference deep-clones and freezes the complete normalized scene. Comparison changes only the displayed snapshot. EndCompare runs on release, cancellation, Escape, blur, tab hiding and toggle-off. Returning to B must reproduce its pixels in the same render environment.
- AlignForShapeCompare copies A's pose, camera, phase, appearance and render settings to B as one undoable edit, preserving B's geometry. A remains unchanged. Incompatible model/renderer versions cannot align silently. Both snapshots share one resolved render receipt and viewport during comparison.
- CompareView holds geometry, phase and appearance fixed while intentionally varying pose/camera. Name the comparison task so unrelated differences cannot masquerade as a single-variable experiment.
- Announce committed changes, not every drag sample. Closing a panel restores focus to its initiating control. Essential controls use explicit SVG icons and accessible names.
- Export pauses and captures explicit dimensions. Default export uses the visible framebuffer. The optional 960 × 640 reference export has its own declared aspect/fit. A high-resolution profile is limited to 2048 px on the long side. Export does not alter canonical state; its receipt explains any output-aspect difference. Capture uses an owned render buffer or copy rather than continuous uncontrolled readback.

## 11. Inquiry and worker protocol

Each inquiry contains: question → prediction → locked variables → bounded intervention → measurement → tolerance → possible falsifier → restore/save action.

Rotation inquiry checks fixed landmark **pairwise distances** and matrix orthogonality. Origin radii alone are insufficient. True-torsion inquiry checks ellipse support or cross-section orientation. Appearance inquiry compares model coordinates before/after a hue or exposure edit. Reproducibility inquiry checks complete canonical equality, then fixed-environment pixels.

A 512-point analysis may stay on the main thread if it does not block input. Introduce a Web Worker only after profiling shows substantial CPU work, for example a task exceeding 8 ms, or a finite parameter search warrants it. The request contract is:

```text
{protocol:1, requestId, revision, modelVersion, kind, immutableScene,
 sampleSetId:'grid-32x16-v1', iterationBudget, tieBreakRule}
```

A reply echoes IDs and versions and returns method, metrics, tolerances and status. Accept only the current revision; discard stale replies. Cancellation cannot mutate B. Sample order, candidate order, iteration count and tie-breaking are fixed. Wall-clock termination must not determine the answer. Workers do not automatically reduce GPU raster/readback cost. OffscreenCanvas is deferred until a separate ownership and compatibility decision.

## 12. Benchmarks and acceptance protocol

These are **unverified v3 targets**. Hardware models, devices and browser versions must be named before performance sign-off. Software CI supplies functional coverage, not a substitute for physical GPUs.

| Category | Method | Target |
|---|---|---|
| Surface closure and regularity | Fixtures and bounds; analytic derivatives versus central differences | Seams ≤1e-10 CPU model units; analytic derivative error ≤1e-7 with a recorded finite-difference step; nonzero Jacobian |
| CPU rigid rotation | Orthogonality and fixed pairwise distances | Matrix error ≤1e-12; distance error ≤1e-10 |
| GPU model coordinates | Selected float32 shader positions versus CPU reference | Absolute error ≤1e-5 model units |
| True torsion | Analytic radial support at nontrivial u | Predicted nonzero difference; vertex movement alone is insufficient |
| Replay and readback | Same graphics stack, 960 × 640, DPR 1, reference quality, paused fixtures | Zero differing bytes on redraw and restore |
| Viewport stability | Open results, help, panels and comparison | Zero-pixel canvas rectangle delta |
| Responsive usability | 1440 × 1000, 1280 × 720, 390 × 844, 844 × 390; keyboard-open and 200% text/zoom checks | No overlap or horizontal overflow; sculpture and active control remain visible |
| Normal animation | Three runs; five-second warm-up then 30 seconds measured; fixed 960 × 640 fixture plus real UI profiles | p95 frame interval ≤33.34 ms on named reference hardware; report p50/p95/p99 and missed frames |
| Input responsiveness | Browser trace from input to visible update, not just handler duration | p95 ≤100 ms on reference hardware |
| GPU execution | Timer queries where supported; discard disjoint results | Report distribution or unsupported; never substitute CPU submission time |
| Completed render/capture | Fixed 10-phase sequence with readback; warm-up; repeat three times | Report separately from normal animation FPS |
| Idle | Paused scene after initial layout settles | Zero unrequested redraws |
| Interaction | Touch/keyboard Explore → Reference → Edit → Compare → Save, including cancellation and version errors | All required functional checks pass |
| Accessibility | Labels, focus, reading order, contrast, hit areas, reduced motion and screen-reader check | Normal text ≥4.5:1; large text/essential UI graphics ≥3:1 where applicable; 44 px hit-area goal; no full compliance claim without an audit |
| Formative study | Five first-time participants; counterbalanced visual-treatment order; fixed tasks | At least 4/5 rotate and restore within 30 seconds without assistance, and 4/5 distinguish shape from view; directional evidence only |

Use nearest-rank percentiles: sort samples, then index `ceil(p*N)-1`. Retain stalls; never discard slow frames to improve a result. Record resize, context-loss and background events. Restart an invalid trial while preserving its failure reason. Receipts include OS, GPU, browser, power mode, viewport/framebuffer, pixel ratio, antialiasing, quality and available thermal/power conditions.

An integrated-GPU desktop and a physical mid-range mobile device are intended reference classes. Their actual models are an open prerequisite. No device result is invented. A controlled material/contour comparison holds geometry, pose, phase, camera, lights, exposure, framebuffer and quality fixed. Review aperture, silhouette, front/back separation, grazing-angle aliasing and rotation stability at DPR 1 and 1.5 before accepting extra effects. Preference, recognition accuracy and timing remain separate outcomes.

Required E2E coverage: every axis; full turns; pointer cancellation/capture loss/blur; one-gesture undo; compare hold/release/toggle; immutable A; explicit alignment; fresh-tab URL and Back/Forward replay; legacy migration/replay; clipboard fallback; PNG/JSON export; reduced motion; hidden-tab pause; missing/lost WebGL; errors and focus traps; larger text; mobile portrait/landscape; keyboard-open layout.

## 13. Verification receipts and change protocol

Each receipt includes requirement IDs, source SHA, spec/model/renderer versions, full fixtures, resolved render environment, method, actual measurements, thresholds, pass/fail/unsupported status, screenshots and limitations. Mathematical checks, software-browser checks, physical-hardware measurements and participant findings have separate result tables.

Change protocol: small branch → targeted checks → reviewed captures → updated spec/fixtures when needed → draft PR → review → merge when authorized → deploy the tested artifact. Use least-privilege access. Never commit credentials, temporary tokens, browser profiles or private content. Preserve existing repository work and Site audience. One owner integrates each layer. Reviewers may challenge art, interaction or mathematics; none may mark an untested gate as passed. Copy source, publication and rollback identifiers from actual responses.

## 14. Inspiration and original transformation

- [Samsung Sero Light Ring / onformative / Behance](https://www.behance.net/gallery/201330591/Samsung-Sero-Light-Ring): a coherent material/light identity. Adapt into saved profiles, rather than copied assets or an added audio-input dependency.
- [TORUS / Behance](https://www.behance.net/gallery/190199641/TORUS): separate procedural form, material and motion studies. The exact creator was not confirmed from the retrieved description.
- [Luminous colors / Stuart Fingerhut / Behance](https://www.behance.net/gallery/171354195/Luminous-colors-revealed-through-shape-and-light): light and angle reveal concentric structure. Adapt into depth-reading tests.
- [Jimmy Nelson / Lama Lama / Awwwards](https://www.awwwards.com/case-study-jimmy-nelson.html): orientation compass and clear drag mode. Adapt into labeled object axes without mandatory device sensors.
- [David Whyte / Immersive Garden / Awwwards](https://www.awwwards.com/case-study-david-whyte-experience-by-immersive-garden.html): an intentional hold reveals another representation. Adapt into reversible A/B comparison.
- [Unseen Studio / Awwwards](https://www.awwwards.com/unseen-studio-by-unseen-studio-wins-sotm-february-2023.html): calm staging and authored spatial travel. Adapt into fixed view bookmarks and bounded transitions.

Research evidence consists of project/case-study descriptions and accessible Awwwards imagery, not live interaction tests. Behance imagery was not directly accessible. Awards and references do not establish usability or performance for this build.

## 15. Open decisions before implementation/release

1. Review B as the working art-direction baseline and record locked/flexible choices.
2. Confirm the elliptic v3 model and true-torsion semantics, with separate legacy replay.
3. Name actual desktop/mobile hardware for the performance gate.
4. Choose analytic or geometric contours from a controlled prototype.
5. Verify font licenses, self-hosted assets, essential icons and fallbacks.
6. Keep unmet gates visible. A complete specification is not a completed implementation or release.

## 16. Specification-only check receipt

The companion [formula-checks.json](formula-checks.json) records a numerical check of the formulas using [check-formulas.py](check-formulas.py), runnable with `python check-formulas.py` and no third-party dependencies. This verifies this draft's equations and registry consistency, not a browser implementation or visual outcome.

Across 11 fixed states and 5,632 sampled points: maximum closure error 4.33e-15 model units; maximum analytic-versus-central derivative error 7.64e-10 with step 1e-6; maximum pairwise-distance rotation error 3.33e-16; minimum sampled Jacobian norm 0.0713. The radial support change at the tested section is 0.0385 model units. All stated formula-check assertions passed. Sampling is evidence alongside the analytic reasoning, not a proof over every real-valued parameter.
