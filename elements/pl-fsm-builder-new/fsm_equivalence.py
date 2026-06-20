"""Exhaustive equivalence check for two Moore FSMs via product-machine BFS.

Given a student FSM and a reference FSM (both in frontend format), we
construct the product graph and BFS for the shortest input sequence that
drives the two machines into a state where their outputs disagree.

The state space is |S_student| * |S_ref|, so this always terminates and
the counterexample (if any) is minimum-length.

Precondition: both FSMs have a ``start`` field (guaranteed by ``parse()``).
"""
from __future__ import annotations

from collections import deque
from typing import TypedDict

from boolean_parser import create_ast, eval_ast
from fsm_types import FsmNode, InputEnv, NodeId, ValidatedFsm


class TraceStep(TypedDict):
    inputs: InputEnv
    s_nid: NodeId
    r_nid: NodeId
    s_label: str
    r_label: str
    s_output: str
    r_output: str


class EquivalenceResult(TypedDict):
    equivalent: bool
    trace: list[TraceStep]
    mismatch_step: int | None
    feedback_html: str


def _next_state(nodes: dict[NodeId, FsmNode], cur: NodeId, env: InputEnv) -> NodeId:
    """Follow the matching transition from `cur` under `env`.

    Precondition (enforced by ``parse()``): exactly one transition's label
    evaluates true for every allowed input combination.
    """
    bool_env = {k: bool(v) for k, v in env.items()}
    for t in nodes[cur]["transitions"]:
        if eval_ast(create_ast(t["label"]), bool_env):
            return t["to"]
    raise AssertionError(
        f"No transition from state {cur!r} matches {env!r} — "
        "parse() should have caught this"
    )


def _get_output(nodes: dict[NodeId, FsmNode], nid: NodeId) -> str:
    return nodes[nid].get("innerLabel", "")


def check_equivalence(
    student: ValidatedFsm,
    reference: ValidatedFsm,
    inputs_list: list[str],
    outputs_list: list[str],
    allowed_input_comb: list[int],
) -> EquivalenceResult:
    """BFS the product graph for an output-diverging reachable state.

    Both ``student`` and ``reference`` must have a ``start`` field (enforced
    by the element's ``parse()``).
    """
    s_nodes = student["nodes"]
    r_nodes = reference["nodes"]
    s_start = student["start"]
    r_start = reference["start"]

    # Build input dicts for each allowed combination
    n = len(inputs_list)
    combos: list[InputEnv] = []
    for idx in allowed_input_comb:
        bits = format(idx, f"0{n}b")
        combos.append({var: int(b) for var, b in zip(inputs_list, bits)})

    # Length-0 counterexample: start states already disagree
    if _get_output(s_nodes, s_start) != _get_output(r_nodes, r_start):
        return _build_result(student, reference, [],
                             inputs_list, outputs_list, s_start, r_start)

    # Raw BFS on the product graph. `parent[(s, r)] = ((ps, pr), env)` is
    # the back-edge used to get here. We reconstruct the path at the end.
    start_state = (s_start, r_start)
    parent: dict[tuple[NodeId, NodeId], tuple[tuple[NodeId, NodeId], InputEnv]] = {}
    visited = {start_state}
    queue: deque[tuple[NodeId, NodeId]] = deque([start_state])

    mismatch_state: tuple[NodeId, NodeId] | None = None
    while queue:
        s, r = queue.popleft()
        for env in combos:
            ns = _next_state(s_nodes, s, env)
            nr = _next_state(r_nodes, r, env)
            key = (ns, nr)
            if key in visited:
                continue
            visited.add(key)
            parent[key] = ((s, r), env)
            if _get_output(s_nodes, ns) != _get_output(r_nodes, nr):
                mismatch_state = key
                queue.clear()
                break
            queue.append(key)

    if mismatch_state is None:
        return EquivalenceResult(
            equivalent=True, trace=[], mismatch_step=None, feedback_html=""
        )

    # Backtrack from mismatch_state to start_state to reconstruct the trace.
    trace_keys: list[tuple[tuple[NodeId, NodeId], InputEnv]] = []
    cur = mismatch_state
    while cur in parent:
        (prev, env) = parent[cur]
        trace_keys.append((prev, env))
        cur = prev
    trace_keys.reverse()  # now in order from start → last step

    trace: list[TraceStep] = []
    for (s_nid, r_nid), env in trace_keys:
        trace.append({
            "inputs": env,
            "s_nid": s_nid,
            "r_nid": r_nid,
            "s_label": s_nodes[s_nid].get("label", s_nid),
            "r_label": r_nodes[r_nid].get("label", r_nid),
            "s_output": _get_output(s_nodes, s_nid),
            "r_output": _get_output(r_nodes, r_nid),
        })

    s_mis, r_mis = mismatch_state
    return _build_result(student, reference, trace,
                         inputs_list, outputs_list, s_mis, r_mis)


def _build_result(
    student: ValidatedFsm, reference: ValidatedFsm,
    trace: list[TraceStep],
    inputs_list: list[str], outputs_list: list[str],
    s_mismatch_nid: NodeId, r_mismatch_nid: NodeId,
) -> EquivalenceResult:
    s_nodes = student["nodes"]
    r_nodes = reference["nodes"]
    mismatch_step = len(trace)

    # Collect per-step outputs for the full trace + mismatch state
    s_outputs = [step["s_output"] for step in trace]
    r_outputs = [step["r_output"] for step in trace]
    s_outputs.append(_get_output(s_nodes, s_mismatch_nid))
    r_outputs.append(_get_output(r_nodes, r_mismatch_nid))

    parts: list[str] = []
    parts.append(
        "<p>Your FSM diverges from the reference. "
        "The counterexample below is the <em>shortest</em> "
        "input sequence that exposes the difference.</p>"
    )

    input_dicts = [step["inputs"] for step in trace]
    if input_dicts:
        parts.append("<p><b>Input sequence:</b></p>")
        for var in inputs_list:
            bits = " ".join(str(d[var]) for d in input_dicts)
            parts.append(f"<pl-code>{var}: {bits}</pl-code>")

    parts.append("<p><b>Desired output</b> (from the reference FSM):</p>")
    for var_idx, var in enumerate(outputs_list):
        bits = " ".join(
            str(int(o[var_idx]) if var_idx < len(o) else 0) for o in r_outputs
        )
        parts.append(f"<pl-code>{var}: {bits}</pl-code>")

    parts.append("<p><b>Your output:</b></p>")
    for var_idx, var in enumerate(outputs_list):
        bits = " ".join(
            str(int(o[var_idx]) if var_idx < len(o) else 0) for o in s_outputs
        )
        parts.append(f"<pl-code>{var}: {bits}</pl-code>")

    s_label = s_nodes[s_mismatch_nid].get("label", s_mismatch_nid)
    s_out = _get_output(s_nodes, s_mismatch_nid)
    r_out = _get_output(r_nodes, r_mismatch_nid)
    parts.append(
        f"<p><b>First mismatch at step {mismatch_step}:</b> "
        f"your FSM is in state <code>{s_label}</code> "
        f"(output <code>{s_out}</code>) "
        f"but the reference expects output <code>{r_out}</code>.</p>"
    )

    return EquivalenceResult(
        equivalent=False,
        trace=trace,
        mismatch_step=mismatch_step,
        feedback_html="\n".join(parts),
    )
