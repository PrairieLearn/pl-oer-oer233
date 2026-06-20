// @ts-check

/**
 * Semantic validation helpers for FSM submissions — mirrors the Python
 * `parse()` transition-coverage logic so students get instant feedback
 * through the builder's built-in validation UI.
 *
 * @typedef {import('@zojize/fsm-builder').FSMState} FSMState
 * @typedef {import('@zojize/fsm-builder').FSMNode} FSMNode
 * @typedef {import('@zojize/fsm-builder').FSMTransition} FSMTransition
 * @typedef {import('@zojize/fsm-builder').BooleanExpression} BooleanExpression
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
    if (!transition.label) continue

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
