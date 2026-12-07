import copy
import html
import json
import re
from collections import Counter
from typing import Any, Literal, TypedDict, cast

import chevron
import lxml.html
import prairielearn as pl
from itertools import product
import csv
from io import StringIO
import random
from boolean_parser import eval_ast
from boolean_parser import create_ast

from fsm_types import Fsm, FsmNode, FsmTransition, InputEnv, NodeId, ValidatedFsm

INPUTS_DEFAULT = "i"
OUTPUTS_DEFAULT = "o"
WEIGHT_DEFAULT = 1
ALLOWED_INPUT_COMB = None
START_DEFAULT = "0"
SIM_LENGTH_DEFAULT = 10
NUM_SIMULATIONS_DEFAULT = 10
HEIGHT_DEFAULT = 400
DEFAULT_RADIUS = 30

FSM_BUILDER_MUSTACHE_TEMPLATE_NAME = "pl-fsm-builder.mustache"


def prepare(element_html: str, data: pl.QuestionData) -> None:
    element = lxml.html.fragment_fromstring(element_html)
    required_attribs = ["answers-name"]
    optional_attribs = [
        "initial-fsm",
        "readonly",
        "debug",
        "validate",
        "auto-validate",
        "sidebar",
        "scale",
        "default-radius",
        "edge-font-size",
        "inner-node-font-size",
        "outer-node-font-size",
        "edge-font-size-breakpoints",
        "inner-node-font-size-breakpoints",
        "outer-node-font-size-breakpoints",
        "weight",
        "height",
        "inputs",
        "outputs",
        "start",
        "allowed-input-comb",
        "sim-length",
        "num-simulations",
        "simulation",
        "semantic-validation",
        "verify-equivalence",
        "highlight-on-hover",
        "make-lower",
        "exclude-transition-label",
    ]
    pl.check_attribs(element, required_attribs, optional_attribs)

    name = pl.get_string_attrib(element, "answers-name")

    inputs_list = list(pl.get_string_attrib(element, "inputs", INPUTS_DEFAULT))

    allowed_input_comb = pl.get_string_attrib(element, "allowed-input-comb", ALLOWED_INPUT_COMB)
    if allowed_input_comb is not None:
        allowed_input_comb = string_to_list(allowed_input_comb)
        len_input_comb = len(allowed_input_comb)
        if len_input_comb == 0:
            raise ValueError(
                f"allowed-input-comb must be at least 1, not {len_input_comb}."
            )
        elif len_input_comb > 2**len(inputs_list):
            raise ValueError(
                f"number of allowed-input-comb must not be greater than 2^{len(inputs_list)}."
            )
        for val in range(len_input_comb):
            number = int(allowed_input_comb[val])
            if number >= 2**len(inputs_list):
                raise ValueError(
                    f"value of any allowed-input-comb must not be greater than 2^{len(inputs_list)}."
                )
            allowed_input_comb[val] = number # type: ignore
    else:
        allowed_input_comb = []
        for val in range(2**len(inputs_list)):
            allowed_input_comb.append(val)

    if any(inputs_element.isspace() for inputs_element in inputs_list):
        raise ValueError("Inputs string should not contain whitespace.")

    outputs_list = list(pl.get_string_attrib(element, "outputs", OUTPUTS_DEFAULT))

    if any(outputs_element.isspace() for outputs_element in outputs_list):
        raise ValueError("Outputs string should not contain whitespace.")

    make_lower = get_boolean_attrib(element, "make-lower", False)
    exclude_transition_label = parse_transition_label_exclusion(
        pl.get_string_attrib(element, "exclude-transition-label", None)
    )

    # Initialize dictionary
    data["params"][name] = {}

    # make sure that everything is in
    # ans_fsm = data['correct_answers'][name]
    # for key in ans_fsm:
    #     for ii in range(len(ans_fsm[key]['transitions'])):
    #         if isinstance(ans_fsm[key]['transitions'][ii]['exp'], int):
    #             ans_fsm[key]['transitions'][ii]['exp'] = str(ans_fsm[key]['transitions'][ii]['exp'])
    #         if isinstance(ans_fsm[key]['transitions'][ii]['next'], int):
    #             ans_fsm[key]['transitions'][ii]['next'] = str(ans_fsm[key]['transitions'][ii]['next'])
    #     for out_key in ans_fsm[key]['outputs']:
    #         if isinstance(ans_fsm[key]['outputs'][out_key], int):
    #             ans_fsm[key]['outputs'][out_key] = str(ans_fsm[key]['outputs'][out_key])

    edge_font_size = pl.get_string_attrib(element, "edge-font-size", None)
    node_inner_font_size = pl.get_string_attrib(element, "inner-node-font-size", None)
    node_outer_font_size = pl.get_string_attrib(element, "outer-node-font-size", None)

    edge_font_size_breakpoints = parseBreakpoints(pl.get_string_attrib(element, "edge-font-size-breakpoints", ""))
    node_inner_font_size_breakpoints = parseBreakpoints(pl.get_string_attrib(element, "inner-node-font-size-breakpoints", ""))
    node_outer_font_size_breakpoints = parseBreakpoints(pl.get_string_attrib(element, "outer-node-font-size-breakpoints", ""))

    font_size_breakpoints = {}
    if bp := edge_font_size_breakpoints or edge_font_size:
        font_size_breakpoints['edge'] = bp
    if bp := node_inner_font_size_breakpoints or node_inner_font_size:
        font_size_breakpoints['innerNode'] = bp
    if bp := node_outer_font_size_breakpoints or node_outer_font_size:
        font_size_breakpoints['outerNode'] = bp

    # Save parameters to data dict
    data["params"][name]["inputs_list"] = inputs_list
    data["params"][name]["allowed_input_comb"] = allowed_input_comb
    data["params"][name]["outputs_list"] = outputs_list
    data['params'][name]['font_size_breakpoints'] = font_size_breakpoints
    data["params"][name]["make_lower"] = make_lower
    data["params"][name]["exclude_transition_label"] = exclude_transition_label


def render(element_html: str, data: pl.QuestionData) -> str:
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")
    readonly = get_boolean_attrib(element, "readonly", False)
    debug = bool2js(get_boolean_attrib(element, "debug", False))
    validate = get_boolean_attrib(element, "validate", True)
    auto_validate = bool2js(get_boolean_attrib(element, "auto-validate", False))
    sidebar = bool2js(get_boolean_attrib(element, "sidebar", True))
    simulation = get_boolean_attrib(element, "simulation", False)
    semantic_validation = get_boolean_attrib(element, "semantic-validation", False)
    verify_equivalence = get_boolean_attrib(element, "verify-equivalence", False)
    highlight_on_hover = get_boolean_attrib(element, "highlight-on-hover", False)
    scale = pl.get_float_attrib(element, "scale", 1)
    default_radius = pl.get_float_attrib(element, "default-radius", DEFAULT_RADIUS)
    height = pl.get_integer_attrib(element, "height", HEIGHT_DEFAULT)
    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    display_input_comb = decimal_to_boolean_functions(allowed_input_comb, inputs_list)
    outputs_list = data["params"][name]["outputs_list"]
    font_size_breakpoints = data["params"][name]["font_size_breakpoints"]
    make_lower = data["params"][name].get("make_lower", False)
    exclude_transition_label = data["params"][name].get(
        "exclude_transition_label"
    )

    display_dict_name = f"{name}-raw"
    display_json = copy.deepcopy(
        data["raw_submitted_answers"].get(display_dict_name, {"nodes": {}})
    )
    if isinstance(display_json, str):
        try:
            display_json = json.loads(display_json)
        except json.JSONDecodeError:
            display_json = {"nodes": {}}
    if data["raw_submitted_answers"].get(display_dict_name) is not None:
        initial_fsm = copy.deepcopy(display_json)
    else:
        initial_fsm = copy.deepcopy(
            data["params"][name].get("initial-fsm", display_json)
        )
    normalize_transition_labels(display_json, make_lower)
    normalize_transition_labels(initial_fsm, make_lower)
    feedback = None
    if name in data['partial_scores']:
        feedback = data['partial_scores'][name].get('feedback', None)

    if data["panel"] == "question":
        html_params = {
            "question": True,
            "answers_name": name,
            "initial_fsm": json.dumps(initial_fsm),
            "edge_pattern": rf"^[{''.join(inputs_list) if inputs_list else 'a-z'}01\\(\\)+\\-']*$",
            "display_json": json.dumps(display_json),
            "font_size_breakpoints": json.dumps(font_size_breakpoints),
            "inputs_list": json.dumps(inputs_list),
            "num_outputs": len(outputs_list),
            "inputs_chars": ", ".join(inputs_list),
            "display_input_comb": ", ".join(display_input_comb),
            "outputs_chars": "".join(outputs_list),
            "format_errors_json": json.dumps(data["format_errors"].get(name, None)),
            "readonly": readonly,
            "debug": debug,
            "validate": validate,
            "auto_validate": auto_validate,
            "sidebar": sidebar,
            "semantic_validation": semantic_validation,
            "verify_equivalence": verify_equivalence,
            "highlight_on_hover": highlight_on_hover,
            "allowed_input_comb": json.dumps(allowed_input_comb),
            "simulation": simulation,
            "scale": scale,
            "default_radius": default_radius,
            "height": height,
            "make_lower": make_lower,
            "exclude_transition_label": json.dumps(exclude_transition_label),
        }

        with open(FSM_BUILDER_MUSTACHE_TEMPLATE_NAME) as f:
            return chevron.render(f, html_params).strip()
    elif data["panel"] == "submission":
        html_params = {
            "submission": True,
            "uuid": pl.get_uuid(),
            "answers_name": name,
            "initial_fsm": json.dumps(initial_fsm),
            "display_json": json.dumps(display_json),
            "inputs_list": json.dumps(inputs_list),
            "font_size_breakpoints": json.dumps(font_size_breakpoints),
            "num_outputs": len(outputs_list),
            "inputs_chars": ", ".join(inputs_list),
            "outputs_chars": "".join(outputs_list),
            "format_errors_json": json.dumps(data["format_errors"].get(name, None)),
            "readonly": True,
            "debug": debug,
            "validate": False,
            "sidebar": False,
            "scale": scale,
            "height": height,
            "feedback": feedback,
        }

        if name in data["format_errors"]:
            html_params["parse_errors"] = data["format_errors"][name]

        with open(FSM_BUILDER_MUSTACHE_TEMPLATE_NAME) as f:
            return chevron.render(f, html_params).strip()
    elif data["panel"] == "answer":
        html_params = {
            "answer": True,
            "answers_name": name,
            "initial_fsm": json.dumps(initial_fsm),
            "display_json": json.dumps(display_json),
            "inputs_list": json.dumps(inputs_list),
            "font_size_breakpoints": json.dumps(font_size_breakpoints),
            "num_outputs": len(outputs_list),
            "inputs_chars": ", ".join(inputs_list),
            "outputs_chars": "".join(outputs_list),
            "format_errors_json": json.dumps(data["format_errors"].get(name, None)),
            "readonly": True,
            "debug": debug,
            "validate": False,
            "sidebar": False,
            "scale": scale,
            "height": height,
        }

        if name in data["format_errors"]:
            html_params["parse_errors"] = data["format_errors"][name]

        with open(FSM_BUILDER_MUSTACHE_TEMPLATE_NAME) as f:
            return chevron.render(f, html_params).strip()
    raise ValueError(f"Unknown panel type: {data['panel']}")


def normalize_fsm(fsm: dict, outputs_list: list[str]) -> Fsm:
    """Normalize an FSM to the frontend format (nodes/label/to/innerLabel).

    Accepts either:
    - Frontend format: {"nodes": {"node-0": {innerLabel, transitions: [{to, label}]}}, "start": ...}
    - Legacy format:   {"0": {outputs: {x: 0}, transitions: [{exp, next}]}, "start": ...}

    Returns a new dict in frontend format suitable for simulation.
    """
    if "nodes" in fsm:
        return cast(Fsm, fsm)

    # Legacy format: top-level keys (except "start") are state ids
    nodes: dict[NodeId, FsmNode] = {}
    start = fsm.get("start")
    for key, state_data in fsm.items():
        if key == "start":
            continue
        # Convert outputs dict -> innerLabel string
        outputs = state_data.get("outputs", {})
        inner_label = "".join(str(int(outputs.get(v, 0))) for v in outputs_list)

        # Convert transitions: exp->label, next->to
        transitions: list[FsmTransition] = [
            {"to": str(t["next"]), "label": str(t["exp"]), "offset": 0}
            for t in state_data.get("transitions", [])
        ]

        nodes[str(key)] = {
            "label": str(key),
            "innerLabel": inner_label,
            "x": 0, "y": 0, "radius": 30,
            "transitions": transitions,
        }

    result: Fsm = {"nodes": nodes}
    if start is not None:
        result["start"] = str(start)
    return result


def parse(element_html: str, data: pl.QuestionData) -> None:
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")
    try:
        fsm_json = json.loads(data["raw_submitted_answers"][f"{name}-raw"])
    except json.JSONDecodeError:
        data["format_errors"][name] = {"message": "Could not parse submission."}
        return

    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    outputs_list = data["params"][name]["outputs_list"]
    make_lower = data["params"][name].get("make_lower", False)
    exclude_transition_label = data["params"][name].get(
        "exclude_transition_label"
    )

    normalize_transition_labels(fsm_json, make_lower)

    nodes: dict[NodeId, FsmNode] = fsm_json.get('nodes', {})

    ###################
    ### Parse Nodes ###
    ###################
    labels: list[str] = []
    for node_id, node_data in nodes.items():
        label = node_data.get('label', '')
        labels.append(label)
        output_val = node_data.get('innerLabel', '')
        if output_val == '':
            data['format_errors'][name] = {"message": f'Output value in state <code>{label}</code> left blank'}
            return
        if len(output_val) < len(outputs_list):
            data['format_errors'][name] = {"message": f'Output value in state <code>{label}</code> has insufficient bits'}
            return

    if any(count > 1 for count in Counter(labels).values()):
        data['format_errors'][name] = {"message": 'More than one state has the same name'}
        return

    ########################
    ### Parse Transitions ###
    ########################
    node_id_set = set(nodes.keys())
    for node_id, node_data in nodes.items():
        node_label = node_data.get('label', node_id)
        for transition in node_data.get('transitions', []):
            to_id = transition.get('to', '')
            expression = transition.get('label', '')
            if expression == '':
                data['format_errors'][name] = {"message": f'Boolean expression for state transition leaving <code>{node_label}</code> state was left blank'}
                return
            if isinstance(expression, str) and transition_label_is_excluded(
                expression, exclude_transition_label
            ):
                safe_expression = html.escape(expression)
                data['format_errors'][name] = {
                    "message": f"Transition label <code>{safe_expression}</code> is not allowed"
                }
                return
            if to_id not in node_id_set:
                data['format_errors'][name] = {"message": 'Transition references unknown state'}
                return

    ######################
    ### Validate Links ###
    ######################
    for node_id, node_data in nodes.items():
        num_vars = len(inputs_list)
        combinations = list(product([False, True], repeat=num_vars))
        state_eval = [dict(zip(inputs_list, comb)) for comb in combinations]
        for comb in state_eval:
            comb['eval'] = False

        for transition in node_data.get('transitions', []):
            expression = transition.get('label', '')
            try:
                sub_exp = create_ast(expression)
            except Exception:
                safe_exp = expression.replace("'", "&#39;")
                data["format_errors"][name] = {"message": f"Your Boolean expression <code>{safe_exp}</code> is malformed"}
                return
            trans_eval = parse_boolean_expression(inputs_list, sub_exp)

            for comb_idx in allowed_input_comb:
                if trans_eval[comb_idx]['eval']:
                    if state_eval[comb_idx]['eval']:
                        duplicate_transition = get_boolean_expression(inputs_list, state_eval[comb_idx])
                        data['format_errors'][name] = {"message": f"Multiple state transitions defined for {duplicate_transition}"}
                        return
                    else:
                        state_eval[comb_idx]['eval'] = True

        for comb_idx in allowed_input_comb:
            if not state_eval[comb_idx]['eval']:
                missing_transition = get_boolean_expression(inputs_list, state_eval[comb_idx])
                node_label = node_data.get('label', node_id)
                data['format_errors'][name] = {"message": f"Missing transition for {missing_transition} in state <code>{node_label}</code>"}
                return

    #############################
    ### Check for start state ###
    #############################
    start_node = fsm_json.get('start', None)
    if start_node is None:
        data["format_errors"][name] = {"message": "Start state is not specified"}
        return
    if start_node not in node_id_set:
        data["format_errors"][name] = {"message": "Start state does not exist"}
        return

    ####################################
    ### Save validated student FSM    ###
    ####################################
    data["submitted_answers"][name] = fsm_json


def grade(element_html: str, data: pl.QuestionData) -> None:
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")
    weight = pl.get_integer_attrib(element, "weight", WEIGHT_DEFAULT)

    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    outputs_list = data["params"][name]["outputs_list"]

    # Normalize both FSMs to frontend format
    sub_fsm = normalize_fsm(data["submitted_answers"][name], outputs_list)
    if name not in data["correct_answers"]:
        data['partial_scores'][name] = {"score": 0, "weight": weight, "feedback": "<p>No correct answer defined for this question.</p>"}
        return
    ans_fsm = normalize_fsm(data["correct_answers"][name], outputs_list)
    ans_start = ans_fsm.get(
        "start",
        pl.get_string_attrib(element, "start", START_DEFAULT),
    )
    if ans_start not in ans_fsm["nodes"]:
        raise ValueError(f"Reference FSM start state {ans_start!r} does not exist")
    ans_fsm = cast(ValidatedFsm, {**ans_fsm, "start": ans_start})

    verify = get_boolean_attrib(element, "verify-equivalence", False)

    if verify:
        # parse() guarantees sub_fsm has a start.
        assert "start" in sub_fsm, "submitted FSM missing start state (parse should have caught)"
        _grade_verify_equivalence(
            name, weight,
            cast(ValidatedFsm, sub_fsm), ans_fsm,
            inputs_list, outputs_list, allowed_input_comb, data,
        )
    else:
        _grade_simulation(element, name, weight, sub_fsm, ans_fsm,
                          inputs_list, outputs_list, allowed_input_comb, data)


def _grade_verify_equivalence(
    name: str, weight: int,
    sub_fsm: ValidatedFsm, ans_fsm: ValidatedFsm,
    inputs_list: list[str], outputs_list: list[str],
    allowed_input_comb: list[int], data: pl.QuestionData,
) -> None:
    """Grade by product-machine BFS equivalence verification — provably correct."""
    from fsm_equivalence import check_equivalence

    result = check_equivalence(sub_fsm, ans_fsm, inputs_list, outputs_list, allowed_input_comb)

    if result["equivalent"]:
        feedback = "<p>Your FSM is provably equivalent to the reference on all inputs.</p>"
        data['partial_scores'][name] = {"score": 1, "weight": weight, "feedback": feedback}
    else:
        feedback = result.get("feedback_html", "<p>FSM differs from the reference.</p>")
        data['partial_scores'][name] = {"score": 0, "weight": weight, "feedback": feedback}


def _grade_simulation(
    element, name: str, weight: int,
    sub_fsm: Fsm, ans_fsm: Fsm,
    inputs_list: list[str], outputs_list: list[str],
    allowed_input_comb: list[int], data: pl.QuestionData,
) -> None:
    """Grade by random simulation (legacy mode)."""
    sim_length = pl.get_integer_attrib(element, "sim-length", SIM_LENGTH_DEFAULT)
    num_simulations = pl.get_integer_attrib(element, "num-simulations", NUM_SIMULATIONS_DEFAULT)

    # parse() guarantees sub_fsm has a start state.
    sub_start = sub_fsm.get('start')
    assert sub_start is not None, "submitted FSM missing start state (parse should have caught)"
    ans_start = ans_fsm.get('start', pl.get_string_attrib(element, "start", START_DEFAULT))

    feedback = ''
    num_correct = 0

    for case in range(num_simulations):
        if data['params'].get('in_seq') is None:
            input_sequence = []
            for ii in range(sim_length):
                input_comb = {}
                input_choice = random.choice(allowed_input_comb)
                in_bin = f"{input_choice:0{len(inputs_list)}b}"
                for jj in range(len(inputs_list)):
                    input_comb.update({inputs_list[jj]: int(in_bin[jj])})
                input_sequence.append(input_comb)
        else:
            input_sequence = data['params']['in_seq'][case]

        sub_sequence = fsm_simulator(sub_fsm, input_sequence, sub_start, outputs_list)
        ans_sequence = fsm_simulator(ans_fsm, input_sequence, ans_start, outputs_list)

        if sub_sequence == ans_sequence:
            num_correct += 1
        else:
            feedback = "<p>An example failing test case:<br>"
            for in_bit in range(len(inputs_list)):
                bit = inputs_list[in_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(input_sequence)):
                    feedback += str(input_sequence[ii][bit])
                feedback += "</pl-code></p>"
            feedback += "<p>Desired output:<br>"
            for out_bit in range(len(outputs_list)):
                bit = outputs_list[out_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(ans_sequence)):
                    feedback += str(ans_sequence[ii][bit])
                feedback += "</pl-code></p>"
            feedback += "<p>Your output:<br>"
            for out_bit in range(len(outputs_list)):
                bit = outputs_list[out_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(sub_sequence)):
                    feedback += str(sub_sequence[ii][bit])
                feedback += "</pl-code></p>"

    feedback = f'<p>Your FSM passed {num_correct} out of {num_simulations} test cases</p>' + feedback
    score = num_correct / num_simulations
    data['partial_scores'][name] = {"score": score, "weight": weight, "feedback": feedback}


def parse_boolean_expression(inputs_list: list[str], sub_exp) -> list[dict[str, bool]]:
    '''
    inputs_list is list of input variables
    sub_exp is the string of the Boolean expression to evaluate
    comb_list returns a list of dictionary entries evaluating the Boolean function
    '''
    num_vars = len(inputs_list)
    combinations = list(product([False, True], repeat=num_vars))
    comb_list = [dict(zip(inputs_list, comb)) for comb in combinations]
    for comb in comb_list:
        comb.update({"eval": eval_ast(sub_exp, comb)})

    return comb_list


def get_boolean_expression(inputs_list: list[str], comb_dict: dict[str, bool]) -> str:
    expression = ''
    for var in inputs_list:
        expression += var
        if comb_dict[var]:
            expression += " = 1 "
        else:
            expression += " = 0 "
    return expression


def _get_node_output(node: FsmNode, outputs_list: list[str]) -> dict[str, int]:
    """Extract per-output-variable dict from a frontend-format node."""
    inner_label = node.get('innerLabel', '')
    return {
        var: (int(inner_label[jj]) if jj < len(inner_label) else 0)
        for jj, var in enumerate(outputs_list)
    }


def fsm_simulator(
    fsm: Fsm,
    input_sequence: list[InputEnv],
    start_state: NodeId,
    outputs_list: list[str],
) -> list[dict[str, int]]:
    """Simulate a frontend-format FSM over an input sequence.

    Returns a list of output dicts (one per step plus the final state output).
    """
    nodes = fsm['nodes']
    output_sequence = []
    current: NodeId | None = start_state
    for input_data in input_sequence:
        assert current is not None
        output_sequence.append(_get_node_output(nodes[current], outputs_list))
        current = get_next_state(fsm, input_data, current)

    assert current is not None
    output_sequence.append(_get_node_output(nodes[current], outputs_list))
    return output_sequence


def get_next_state(fsm: Fsm, input_orig: InputEnv, current: NodeId) -> NodeId | None:
    """Determine next state from a frontend-format FSM node's transitions."""
    input_data = {k: bool(v) for k, v in input_orig.items()}

    for transition in fsm['nodes'][current]['transitions']:
        exp = create_ast(transition['label'])
        if eval_ast(exp, input_data):
            return transition['to']
    return None


def decimal_to_boolean_functions(decimal_list: list[int], variables: list[str]) -> list[str]:
    n_vars = len(variables)
    max_value = 2 ** n_vars

    if any(d >= max_value for d in decimal_list):
        raise ValueError(f"Decimal values must be less than {max_value} for {n_vars} variables.")

    result = []
    for number in decimal_list:
        binary = f"{number:0{n_vars}b}"  # Convert to binary with leading zeros
        terms = []
        for bit, var in zip(binary, variables):
            if bit == '0':
                terms.append(f"{var}'")
            else:
                terms.append(var)
        result.append(''.join(terms))
    return result


def string_to_list(raw_string: str | None) -> list[str]:
    """Convert a comma-separated list of column names into an array"""
    if not raw_string:
        return []

    raw_string = "".join(raw_string.splitlines()).strip()
    if raw_string.startswith("[") and raw_string.endswith("]"):
        raw_string = raw_string[1:-1].strip()

    reader = csv.reader(
        StringIO(raw_string),
        delimiter=",",
        escapechar="\\",
        quoting=csv.QUOTE_NONE,
        skipinitialspace=True,
        strict=True,
    )
    return [item.strip() for item in next(reader)]


def bool2js(b: bool) -> Literal['true', 'false']:
    return 'true' if b else 'false'

# parses this format
# "<=5: 15px, <=8: 12px, <=12: 10px, >12: 8px"
# to this
# { "5": "15px", "8": "12px", "12": "10px", "13": "8px" }
def parseBreakpoints(raw: str):
    breakpoints = {}
    for part in filter(bool, raw.split(",")):
        key, value = part.split(":")
        key = key.strip()
        if key.startswith("<="):
            num = int(key[2:])
        elif key.startswith("<"):
            num = int(key[1:]) - 1
        elif key.startswith(">="):
            num = int(key[2:])
        elif key.startswith(">"):
            num = int(key[1:]) + 1
        else:
            raise ValueError("Invalid breakpoint format")
        breakpoints[num] = value.strip()
    return breakpoints

# similar to prairielearn.get_boolean_attrib but treats boolean attributes as True
def get_boolean_attrib(element, attrib: str, default: bool) -> bool:
    b = element.attrib.get(attrib, None)
    if b is None:
        return default
    if b == '':
        return True
    return pl.get_boolean_attrib(element, attrib, default)


class ExactTransitionLabelExclusion(TypedDict):
    kind: Literal["exact"]
    value: str


class RegexTransitionLabelExclusion(TypedDict):
    kind: Literal["regex"]
    pattern: str
    flags: str


TransitionLabelExclusion = ExactTransitionLabelExclusion | RegexTransitionLabelExclusion

_REGEX_FLAGS = {
    "i": re.IGNORECASE,
    "m": re.MULTILINE,
    "s": re.DOTALL,
}


def _python_regex_flags(flags: str) -> int:
    result = 0
    seen: set[str] = set()
    for flag in flags:
        if flag not in _REGEX_FLAGS:
            raise ValueError(
                f"Unsupported exclude-transition-label regex flag '{flag}'; "
                "only i, m, and s are supported."
            )
        if flag in seen:
            raise ValueError(
                f"Duplicate exclude-transition-label regex flag '{flag}'."
            )
        seen.add(flag)
        result |= _REGEX_FLAGS[flag]
    return result


def parse_transition_label_exclusion(
    raw: str | None,
) -> TransitionLabelExclusion | None:
    """Parse a plain exact value or a slash-delimited regular expression."""
    if raw is None:
        return None

    if not raw.startswith("/"):
        return {"kind": "exact", "value": raw}

    closing_slash = raw.rfind("/")
    if closing_slash == 0:
        raise ValueError(
            "Regex exclude-transition-label values must end with a closing slash."
        )

    pattern = raw[1:closing_slash]
    flags = raw[closing_slash + 1 :]
    python_flags = _python_regex_flags(flags)
    try:
        re.compile(pattern, python_flags)
    except re.error as exc:
        raise ValueError(
            f"Invalid exclude-transition-label regex: {exc}"
        ) from exc

    return {"kind": "regex", "pattern": pattern, "flags": flags}


def transition_label_is_excluded(
    label: str,
    exclusion: TransitionLabelExclusion | None,
) -> bool:
    """Return whether ``label`` is rejected by ``exclusion``."""
    if exclusion is None:
        return False
    if exclusion["kind"] == "exact":
        return label == exclusion["value"]
    return re.search(
        exclusion["pattern"],
        label,
        _python_regex_flags(exclusion["flags"]),
    ) is not None


def normalize_transition_labels(
    fsm: dict[str, Any],
    make_lower: bool,
) -> dict[str, Any]:
    """Lowercase transition labels in ``fsm`` in place when requested."""
    if not make_lower:
        return fsm

    nodes = fsm.get("nodes", {})
    if not isinstance(nodes, dict):
        return fsm

    for node in nodes.values():
        if not isinstance(node, dict):
            continue
        transitions = node.get("transitions", [])
        if not isinstance(transitions, list):
            continue
        for transition in transitions:
            if not isinstance(transition, dict):
                continue
            label = transition.get("label")
            if isinstance(label, str):
                transition["label"] = label.lower()

    return fsm
