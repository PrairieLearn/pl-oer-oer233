// @ts-check

/**
 * Client-side helpers for FSM validation and transition-label behavior.
 * Semantic checks mirror the Python `parse()` transition-coverage logic so
 * students get instant feedback through the builder's validation UI.
 *
 * @typedef {import('@zojize/fsm-builder').FSMState} FSMState
 * @typedef {import('@zojize/fsm-builder').FSMNode} FSMNode
 * @typedef {import('@zojize/fsm-builder').FSMTransition} FSMTransition
 * @typedef {import('@zojize/fsm-builder').BooleanExpression} BooleanExpression
 * @typedef {{ kind: 'exact', value: string } | { kind: 'regex', pattern: string, flags: string }} TransitionLabelExclusion
 */

import {
  evaluateBooleanExpression,
  parseBooleanExpression,
} from '@zojize/fsm-builder'

/**
 * Build all 2^n input combinations for the given variable list.
 * @param {string[]} inputsList
 * @returns {Record<string, boolean>[]}
 */
function buildCombinations(inputsList) {
  const n = inputsList.length
  /** @type {Record<string, boolean>[]} */
  const combos = []
  for (let i = 0; i < 2 ** n; i++) {
    /** @type {Record<string, boolean>} */
    const combo = {}
    const bits = i.toString(2).padStart(n, '0')
    for (let j = 0; j < n; j++) {
      combo[inputsList[j]] = bits[j] === '1'
    }
    combos.push(combo)
  }
  return combos
}

/**
 * Format an input combination as "a = 0 b = 1".
 * @param {string[]} inputsList
 * @param {Record<string, boolean>} combo
 * @returns {string}
 */
function fmtCombo(inputsList, combo) {
  return inputsList.map(v => `${v} = ${combo[v] ? 1 : 0} `).join('')
}

/**
 * Check transition coverage for a single node. Returns an error string
 * if there is a missing or duplicate input combination, or `null` if OK.
 *
 * @param {FSMNode} node
 * @param {string[]} inputsList
 * @param {number[]} allowedInputComb
 * @returns {string | null}
 */
export function checkNodeTransitionCoverage(node, inputsList, allowedInputComb) {
  const allCombinations = buildCombinations(inputsList)
  /** @type {boolean[]} */
  const covered = Array.from({ length: allCombinations.length }, () => false)
  const nodeLabel = node.label || '?'

  for (const transition of node.transitions ?? []) {
    if (!transition.label)
      continue

    /** @type {BooleanExpression} */
    let ast
    try {
      ast = parseBooleanExpression(transition.label)
    }
    catch {
      // Syntax errors are already caught by the edge syntax validator
      continue
    }

    for (const combIdx of allowedInputComb) {
      if (evaluateBooleanExpression(ast, allCombinations[combIdx])) {
        if (covered[combIdx]) {
          return `Multiple state transitions defined for ${fmtCombo(inputsList, allCombinations[combIdx])}`
        }
        covered[combIdx] = true
      }
    }
  }

  for (const combIdx of allowedInputComb) {
    if (!covered[combIdx]) {
      return `Missing transition for ${fmtCombo(inputsList, allCombinations[combIdx])} in state ${nodeLabel}`
    }
  }

  return null
}

/**
 * Find the parent node of a transition by object identity.
 *
 * @param {FSMState} fsmState
 * @param {FSMTransition} transition
 * @returns {FSMNode | null}
 */
export function findParentNode(fsmState, transition) {
  for (const node of Object.values(fsmState.nodes ?? {})) {
    if (node.transitions?.includes(transition)) {
      return node
    }
  }
  return null
}

/**
 * Return whether a transition label is rejected by the configured matcher.
 *
 * @param {string} label
 * @param {TransitionLabelExclusion | null} exclusion
 */
export function transitionLabelIsExcluded(label, exclusion) {
  if (exclusion === null)
    return false
  if (exclusion.kind === 'exact')
    return label === exclusion.value
  return new RegExp(exclusion.pattern, exclusion.flags).test(label)
}

/**
 * Normalize and reject excluded edits before the builder stores transition labels.
 *
 * @param {HTMLElement} container
 * @param {boolean} makeLower
 * @param {TransitionLabelExclusion | null} exclusion
 */
export function installTransitionLabelInputRules(container, makeLower, exclusion) {
  if (!makeLower && exclusion === null)
    return

  /** @type {WeakMap<HTMLInputElement, { value: string, start: number | null, end: number | null, direction: 'forward' | 'backward' | 'none' | null }>} */
  const previous = new WeakMap()

  // Capture the actual value/selection before typing, paste, deletion, or undo.
  container.addEventListener('focusin', remember, { capture: true })
  container.addEventListener('beforeinput', remember, { capture: true })
  // The builder may also reject edits via its input pattern; save its final value.
  container.addEventListener('input', remember)

  container.addEventListener('input', (event) => {
    const input = event.target
    if (!(input instanceof HTMLInputElement) || input.dataset.validateType !== 'edge')
      return

    const value = makeLower ? input.value.toLowerCase() : input.value
    // Clearing a label must remain possible, even when a regex matches empty text.
    if (value !== '' && transitionLabelIsExcluded(value, exclusion)) {
      const saved = previous.get(input)
      input.value = saved?.value ?? ''
      if (saved?.start != null && saved.end != null)
        input.setSelectionRange(saved.start, saved.end, saved.direction ?? 'none')
      // Do not let the rejected value reach the model or its change callback.
      event.stopImmediatePropagation()
      return
    }

    if (input.value !== value) {
      const { selectionStart, selectionEnd, selectionDirection } = input
      input.value = value
      if (selectionStart !== null && selectionEnd !== null)
        input.setSelectionRange(selectionStart, selectionEnd, selectionDirection ?? 'none')
    }
  }, { capture: true })

  /** @param {Event} event */
  function remember(event) {
    const input = event.target
    if (!(input instanceof HTMLInputElement) || input.dataset.validateType !== 'edge')
      return
    previous.set(input, {
      value: input.value,
      start: input.selectionStart,
      end: input.selectionEnd,
      direction: input.selectionDirection,
    })
  }
}
