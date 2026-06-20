"""Python types mirroring the TypeScript FSM types in
``@zojize/fsm-builder/dist/fsm/types.d.ts``.

Kept in sync with the frontend format so that parse/grade/equivalence
code on the Python side gets static type checking.
"""
from __future__ import annotations

from typing import NotRequired, TypedDict


NodeId = str


class FsmTransition(TypedDict):
    to: NodeId
    label: str
    offset: NotRequired[float]
    rotation: NotRequired[float]


class FsmNode(TypedDict):
    label: str
    innerLabel: str
    transitions: list[FsmTransition]
    x: NotRequired[float]
    y: NotRequired[float]
    radius: NotRequired[float]


class Fsm(TypedDict):
    """Raw FSM shape from the frontend. ``start`` may be absent."""
    nodes: dict[NodeId, FsmNode]
    start: NotRequired[NodeId]


class ValidatedFsm(TypedDict):
    """FSM after server-side ``parse()`` — ``start`` is guaranteed present."""
    nodes: dict[NodeId, FsmNode]
    start: NodeId


InputEnv = dict[str, int]
"""Maps input variable name to 0 or 1, e.g. {"a": 0, "b": 1}."""
