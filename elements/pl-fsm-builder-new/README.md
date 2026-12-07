# `pl-fsm-builder` element

The FSM Builder element provides an interactive interface for constructing finite state machines (FSMs)—specifically Moore-style DFAs/NFAs with per-state outputs. It supports grading based on randomized simulation against the instructor’s reference FSM and provides clear, inline validation and submission feedback.

The original FSM Builder element was adapted from work by [Eliot Robson][eliotwrobson] and [Sam Ruggerio][Surg-Dev], with help from the [TheorieLearn][TheorieLearn] team. This new version is a complete rewrite in TypeScript, with a redesigned UI and improved grading capabilities authored by [zojize].

## Vendored dependency

The frontend canvas, validation, and simulation UI live in a separate npm package, [`@zojize/fsm-builder`][fsm-builder-pkg]. It is vendored into `node_modules/` and included as a static asset in the element.

To update the package in case of bug fixes or new features, run:

```bash
cd elements/pl-fsm-builder-new
# bump the version in package.json
npm install
```

`npm install` refreshes `node_modules/@zojize/fsm-builder/` with the new dist bundle and updates `package-lock.json`. Commit both `package.json`, `package-lock.json`, and the updated `node_modules/@zojize/fsm-builder/` directory — the vendored files are intentionally tracked so the element ships ready-to-run.

## Quick start

Add the element to your `question.html`:

```html
<pl-fsm-builder-new answers-name="q" inputs="ab" outputs="xy"></pl-fsm-builder-new>
```

In `server.py`, provide the correct FSM and (optionally) an initial diagram for the UI to load:

```python
from typing import TypedDict, NotRequired

NodeId = str  # Node identifier as a string

class FSMTransition(TypedDict):
    to: NodeId                    # Target state id
    label: str                    # Boolean expression on inputs
    offset: float                 # Curvature offset (non-self edges)
    rotation: NotRequired[float]  # Label rotation for self-loops (degrees)

class FSMNode(TypedDict):
    label: str                        # State label shown below the node
    x: float                          # X-coordinate
    y: float                          # Y-coordinate
    radius: float                     # Node radius
    transitions: list[FSMTransition]  # Outgoing transitions
    innerLabel: str                   # Inner label (binary outputs)

class FSMState(TypedDict):
    nodes: dict[NodeId, FSMNode]  # FSM nodes keyed by node id
    start: NotRequired[NodeId]    # Start state id

def prepare(data):
    initial_state: FSMState = {
        "nodes": {
            "node-0": {
                "label": "A",
                "innerLabel": "0",
                "x": 100, "y": 285, "radius": 30,
                "radius": 30,
                "transitions": [
                    {"to": "node-1", "label": "a'", "offset": -50},
                    {"to": "node-0", "label": "a", "offset": 0, "rotation": -90},
                ],
            },
            "node-1": {
                "label": "B",
                "innerLabel": "1",
                "x": 300, "y": 285, "radius": 30,
                "transitions": [
                    {"to": "node-0", "label": "1", "offset": -50},
                ],
            },
        },
        "start": "node-0",
    }
    data['params']['q']['initial-fsm'] = initial_state
```

We also made the [FSM builder website](https://zojize.github.io/fsm-builder/?state=N4Igdg9gJgpgziAXKSsC0AGJoA2BDAIxhyRAEEQAaEASzDBgCcAZQ40ragDyQEYMM1AJ5IATAA4ArNUZ4oNAK4JEAZkEgALrLBwaGmhB1IA2qA0RSqGGl5UQ%2BIiUQg8AcjsQAZp7gwNSNEkMAF9KMwtnK0w7B3ZnPA9vX39EdUYIDTx9QwCAThCAXVDwaGtbZHs2JxAAITs6BhYq0ltuJDV1EUQJaRBZeSV29S08HT0DI0RTTQiS9E5KxxbEnz8AoOCi4rhMxhS56yxgoA&vars=a&inputs=N4IghiBcIgvkA) to help create and test FSMs visually and export them as JSON.

## Attributes

The element supports the following attributes. Only `answers-name` is required.

| Attribute                          | Type             | Default          | Description                                                                                                                                                                              |
| ---------------------------------- | ---------------- | ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `answers-name`                     | string           | —                | Name of the answer field. Used as the key in `data['correct_answers']`, `data['submitted_answers']`, etc.                                                                                |
| `weight`                           | integer          | `1`              | Point value for this question.                                                                                                                                                           |
| `inputs`                           | string           | `"i"`            | Letters defining the input alphabet. No whitespace allowed. Example: `"ab"` defines inputs `a` and `b`.                                                                                  |
| `outputs`                          | string           | `"o"`            | Letters defining the output alphabet (Moore outputs stored in states). The inner label’s bitstring order must match this string. Example: `"xy"` means inner label has 2 bits: x then y. |
| `start`                            | string           | `"0"`            | Start state of the instructor/reference FSM during grading (key in the correct-answer FSM, see “Correct answer format”).                                                                 |
| `initial-fsm`                      | JSON             | —                | Initial diagram state to preload in the UI. Schema shown in Quick start; keys are arbitrary node ids like `node-0`.                                                                      |
| `readonly`                         | boolean          | `false`          | If `true`, disables editing (useful for submission and review panels).                                                                                                                   |
| `debug`                            | boolean          | `false`          | Enables debug tooling (e.g., “copy JSON” button) and forces the sidebar to render.                                                                                                       |
| `validate`                         | boolean          | `true`           | Enables inline input validation for labels. Edge labels are validated against the input alphabet and basic boolean syntax.                                                               |
| `sidebar`                          | boolean          | `true`           | Shows a toolbar with Select, Transition, Add Node, Start State, Remove, Move Canvas, Undo, Redo, Validate, and Clear All tools.                                                         |
| `auto-validate`                    | boolean          | `false`          | When `true`, validation runs automatically after each change. When `false`, a manual Validate button appears in the sidebar.                                                             |
| `scale`                            | number           | `1`              | Zoom factor for the SVG viewBox. Values < 1 zoom out (show more area), values > 1 zoom in.                                                                                               |
| `default-radius`                   | number           | `30`             | Radius of newly created state circles in SVG units.                                                                                                                                     |
| `edge-font-size`                   | string or number | —                | Fixed font size for edge labels, e.g., `"16px"` or `16`. Overridden by breakpoints if both are provided.                                                                                 |
| `inner-node-font-size`             | string or number | —                | Fixed font size for the inner label (inside the node circle).                                                                                                                            |
| `outer-node-font-size`             | string or number | —                | Fixed font size for the outer label (state name under the node).                                                                                                                         |
| `edge-font-size-breakpoints`       | string           | —                | Responsive font sizing for edge labels based on text length. See “Font-size breakpoints” below.                                                                                          |
| `inner-node-font-size-breakpoints` | string           | —                | Responsive sizing for inner labels.                                                                                                                                                      |
| `outer-node-font-size-breakpoints` | string           | —                | Responsive sizing for outer labels.                                                                                                                                                      |
| `allowed-input-comb`               | list             | all combinations | Comma-separated list (or JSON-like list) of decimal indices of allowed input combinations used for simulation and transition coverage checks. See examples below.                        |
| `sim-length`                       | integer          | `10`             | Number of input steps in each randomized simulation.                                                                                                                                     |
| `num-simulations`                  | integer          | `10`             | Number of randomized simulations to run for grading.                                                                                                                                     |
| `height`                           | integer          | `400`            | Container height in pixels.                                                                                                                                                              |
| `simulation`                       | boolean          | `false`          | Enables the built-in FSM simulation UI. When enabled, the input variables from `inputs` are passed to the simulator.                                                                     |
| `semantic-validation`              | boolean          | `false`          | Enables live semantic validation in the browser, mirroring the server-side `parse()` checks. Reports missing/duplicate transitions, invalid expressions, missing start state, etc.        |
| `verify-equivalence`               | boolean          | `false`          | Enables exhaustive equivalence checking instead of randomized simulation. Uses a product-machine BFS to provably verify the student FSM against the reference on all inputs. When a mismatch is found, feedback includes the shortest counterexample input sequence with per-bit output comparison. |
| `highlight-on-hover`               | boolean          | `false`          | When enabled (with `validate`), invalid inputs are only highlighted when hovering over the corresponding error message in the validation panel. Keeps the diagram clean until the student focuses on a specific error.                                                                             |
| `make-lower`                       | boolean          | `false`          | Normalizes transition labels to lowercase while editing and when loading or parsing an FSM. State names and state-output labels are unchanged.                                                                                         |
| `exclude-transition-label`         | string or regex  | —                | Rejects edits producing an exact transition label, or one matched by a slash-delimited regex. Applies to typing and paste, even with `validate="false"`. Preloaded or submitted excluded labels still fail validation. Regex flags: `i`, `m`, `s`. |

### Attribute examples

Minimal:

```html
<pl-fsm-builder-new answers-name="q" inputs="ab" outputs="x"></pl-fsm-builder-new>
```

With validation UI, custom fonts, and grading controls:

```html
<pl-fsm-builder
  answers-name="q"
  inputs="abc"
  outputs="xy"
  validate
  sidebar
  edge-font-size-breakpoints="<=5: 16px, >5: 13px"
  inner-node-font-size="20px"
  outer-node-font-size-breakpoints=">=12: 16px, <12: 19px"
  allowed-input-comb="[0, 1, 3, 5]"
  sim-length="12"
  num-simulations="20"
></pl-fsm-builder-new>
```

`allowed-input-comb` is specified in decimal over all possible input bits (in lexicographic order of `inputs`). For example, with `inputs="ab"` there are 4 combinations `00, 01, 10, 11` which correspond to decimal `[0,1,2,3]`. If you set `allowed-input-comb="[1,3]"`, simulations only use `01` and `11`, and transition coverage checks only require those.

To prevent students from entering any `0` in transition labels while also making Caps Lock harmless:

```html
<pl-fsm-builder-new
  answers-name="q"
  inputs="ab"
  outputs="x"
  make-lower
  exclude-transition-label="/0/"
></pl-fsm-builder-new>
```

A plain value uses exact matching: `exclude-transition-label="0"` rejects only `0`, not `00`, `a+0`, or ` 0 `. Use `exclude-transition-label="/0/"` to reject every label containing a zero, as in the example above. `exclude-transition-label="/^\s+$/"` rejects whitespace-only labels. Regex matching uses search semantics and supports the `i`, `m`, and `s` flags.

Rejected edits restore the previous value and selection without changing the saved FSM. Clearing a label remains possible. Existing invalid labels are not silently rewritten; the frontend validator reports them and the backend rejects them as format errors before grading. Seeing a diagram in a submission preview does not mean it passed validation. Exclusions only apply when the attribute is configured, and only to transition labels, not state-output bits.

When both attributes are present, lowercase normalization happens before exclusion matching. For example, `make-lower exclude-transition-label="a"` rejects either `a` or an entered `A`.

## Initial FSM schema (UI preload)

When you provide `initial-fsm`, it should match this structure (also shown above):

- `nodes`: a dictionary keyed by node ids (`"node-0"`, `"node-1"`, …), each with:
  - `label`: state name shown under the node
  - `innerLabel`: a bitstring whose length equals `len(outputs)` (e.g., `"01"` for `outputs="xy"`)
  - `x`, `y`, `radius`: layout
  - `transitions`: list of edges with `{ to, label, offset, rotation? }`
- `start` (optional): node id of the start state

Notes:

- For self-loops, `rotation` controls the loop orientation (degrees). For non-self edges, `offset` controls curvature.
- Users can interact via keyboard/mouse shortcuts or the sidebar toolbar:
  - **Add states**: double-click the background, or use the **Add Node** tool.
  - **Create transitions**: Shift+drag from a node, or use the **Transition** tool (crosshair cursor).
  - **Set start state**: double-click a node, or use the **Start State** tool (click a node).
  - **Remove**: right-click a state or transition, or use the **Remove** tool (trash cursor).
  - **Clear all**: the red trash button removes all states and transitions after a confirmation prompt.
  - **Move states**: click and drag states or transitions in Select mode.
  - **Multi-select**: Cmd/Ctrl+click nodes to toggle them in/out of the selection. Drag on an empty area to draw a selection box; hold Cmd/Ctrl while dragging to add to the existing selection. Dragging any selected node moves all selected nodes together.
  - **Pan canvas**: use the **Move Canvas** tool, or Cmd/Ctrl+Shift+drag anywhere on the canvas.
  - **Undo/Redo**: Cmd/Ctrl+Z to undo, Cmd/Ctrl+Shift+Z (or Cmd/Ctrl+Y) to redo. Undo and Redo buttons are also available in the sidebar.
  - **Validate**: when auto-validate is off, click the **Validate** button in the sidebar to check for errors.

## Correct answer format (grading)

The reference FSM uses the same JSON schema as the UI’s `initial-fsm`. That is, you provide `nodes`, labels, and transitions (with edge `label` boolean expressions), plus an optional `start` NodeId.

During grading, the system uses the inner label (`innerLabel`) as the per‑state output bitstring in the order of `outputs`. Edge labels (`label`) are parsed as boolean expressions over `inputs`. Positional and styling fields (`x`, `y`, `radius`, `offset`, `rotation`) are ignored and not required for grading.

Example (for `inputs="ab"`, `outputs="x"`):

```python
data['correct_answers']['q'] = {
  "nodes": {
    "node-0": {
      "label": "S0",
      "innerLabel": "0",  # x = 0 in this state
      "transitions": [
        {"to": "node-0", "label": "a' b'"},
        {"to": "node-1", "label": "a + b"},
      ],
    },
    "node-1": {
      "label": "S1",
      "innerLabel": "1",  # x = 1 in this state
      "transitions": [
        {"to": "node-1", "label": "1"},
      ],
    },
  },
  "start": "node-0",
}
```

Notes:

- The element also accepts a `start` attribute. In the migration period, either the attribute or the `start` field in the FSM may be used; the goal is to rely on the FSM’s `start` field going forward.
- Boolean expression syntax: variables from `inputs`, constants `0`/`1`, `+` for OR, adjacency or `*` for AND, `'` (apostrophe) for NOT, and parentheses.

## Grading behavior

The element supports two grading modes:

### Equivalence verification (`verify-equivalence`)

When `verify-equivalence` is enabled, grading constructs the product graph of the student and reference FSMs and performs a BFS to exhaustively check that their outputs agree on all reachable input sequences. This is a provably correct equivalence check — no randomization, no false positives or negatives.

- **Score**: 1.0 if equivalent, 0.0 otherwise.
- **Feedback on mismatch**: the shortest counterexample input sequence, with per-bit desired vs. actual outputs and the exact step where they diverge.
- **Complexity**: O(|S_student| × |S_ref| × |inputs|), which is instant for typical FSM sizes (< 100 states).

```html
<pl-fsm-builder-new answers-name="q" inputs="ab" outputs="x" verify-equivalence></pl-fsm-builder-new>
```

### Randomized simulation (default)

Without `verify-equivalence`, grading runs `num-simulations` randomized test cases of length `sim-length` using only combinations in `allowed-input-comb`. Score is the fraction passing; feedback includes one failing test case with per-bit inputs and outputs.

- Deterministic sequences: provide sequences in `generate()` via `data[‘params’][‘in_seq’]` as a list of test cases. Each test case is a list of input dictionaries (e.g., `{ ‘a’: 0, ‘b’: 1 }`). When provided, grading uses these instead of randomized ones.
- Randomized tests: if no sequences are provided, grading uses `num-simulations` cases of length `sim-length`, sampling only from `allowed-input-comb`.

## Validation and feedback

- With `validate`, the UI enforces a simple pattern for edge labels based on your `inputs` and shows inline error messages near invalid fields.
- Parse/formatting errors (e.g., missing transitions, duplicate coverage of an input combination, no start state, malformed boolean) are surfaced in the submission view with clear lists of problematic states or transitions.

## Font-size breakpoints

You can make label font sizes responsive to text length using breakpoint attributes. The syntax is a comma-separated list of comparisons mapped to CSS sizes. Examples:

- `edge-font-size-breakpoints="<=5: 15px, <=8: 13px"`
- `outer-node-font-size-breakpoints=">=12: 16px, <12: 19px"`

Rules:

- Comparators: `<=N`, `<N`, `>=N`, `>N` are supported.
- The number refers to minimum text length at which the size applies (internally normalized). The last matching rule is used.
- You may also set a fixed size with `edge-font-size="16px"`. Breakpoints take precedence if both are provided for the same target.

## Notes

- The diagram container renders at 100% width and `height` pixels tall (default 400). Use `scale` to zoom the SVG content.
- Debug mode (`debug`) always shows the sidebar and adds a `copy‑to‑clipboard` button for the current FSM JSON.
- Each toolbar button has a Bootstrap tooltip (shown on hover, positioned to the right).
- Mode-specific cursors: crosshair in Transition mode, trash in Remove mode (red on targets), pointer on nodes in Start State mode, move cursor in Move Canvas mode.
- Undo/redo history tracks node and edge additions, removals, moves, label edits, and start state changes.

## Implementation

The element is authored in **TypeScript** and compiled to plain `.js` modules. The Python side (`pl_fsm_builder.py`) handles attribute parsing and grading; the JS/TS side manages the interactive SVG canvas.

The public entry point is `createFSMBuilder(options)` in `fsm.ts`, which builds a shared `FSMContext` object and delegates to nine sub-modules in `fsm/`. Context is shared cross-module via a `ctx` object, see `context.ts`.

### `fsm/` sub-modules

| File | Responsibility |
| --- | --- |
| `types.ts` | Public TypeScript interfaces and branded aliases: `FSMNode`, `FSMState`, `FSMTransition`, `FSMOptions`, `NodeId`, `EdgeId`, `ValidateOptions`. |
| `events.ts` | Typed event system. Defines `FSMEventMap` (all event name → payload pairs, including per-node `fsm:${id}-update-pos` / `fsm:${id}-remove` entries), `FSMEventEmitter` (with `AbortSignal` support on `on()`), and `createEventEmitter`. Also exports `FSMBuilderAPI` and `FSMEventHandler`. |
| `context.ts` | The `FSMContext` interface — the shared bag of live state and helpers passed into every sub-module (DOM refs, id generators, emitter, abort controllers, etc.). |
| `math.ts` | Pure geometry: unit/perpendicular vectors, rotation, cubic Bézier evaluation and tangent, self-loop arc parameters, arrowhead polygon string, circle–Bézier intersection solver, arc-center-from-endpoints. |
| `dom.ts` | SVG/HTML DOM helpers: namespace-aware element creation, client-to-SVG coordinate conversion, canvas text measurement, responsive font-size selection, `<foreignObject>` bounds helper, input state snapshot/restore, clipboard copy. |
| `nodes.ts` | Node creation with inner/outer `<foreignObject>` label editors, drag interaction, link-preview drawing, `selectNode`/`clearSelection`, `findNodeAtPt`, `removeNode`, and `createStartMarker`. |
| `edges.ts` | Edge geometry (cubic Bézier and self-loop arc), edge creation with label `<foreignObject>`, drag-to-curve interaction, SVG `<mask>` for node occlusion, `selectEdge`/`clearEdgeSelection`, and `computeLabelLayout`. |
| `sidebar.ts` | Toolbar UI: mode buttons (Select, Transition, Add, Start, Remove, Move Canvas), action buttons (Undo, Redo, Validate, Clear All), Bootstrap tooltips, and debug copy-to-clipboard. |
| `validation.ts` | Input validation runner — reads all `.fsm-input` fields, evaluates each against its `validateConfig`, and updates the validation result panel. |

[eliotwrobson]: https://github.com/eliotwrobson
[Surg-Dev]: https://github.com/Surg-Dev
[TheorieLearn]: https://theorielearn.github.io/
[zojize]: https://github.com/zojize
[fsm-builder-pkg]: https://github.com/zojize/fsm-builder
