### `pl-fsm-builder` element

The FSM Builder element provides an interactive interface for constructing finite state machines (FSMs) specifically Deterministic Finite Automata (DFAs) and Nondeterministic Finite Automata (NFAs). It supports grading based on FSM correctness and provides interactive feedback on user submissions.

The FSM Builder element was adapted from an element made  by [Eliot Robson][eliotwrobson] and [Sam Ruggerio][Surg-Dev],
along with help from the rest of the [TheorieLearn][TheorieLearn] team. 

#### Sample element

Example of what to include in `question.html`
```html
<pl-fsm-builder answers-name="q" inputs="ab" outputs="xy"></pl-fsm-builder>
```

Example of what to include in `server.py`
```python
def generate(data):
  data['correct_answers']['q'] = {"0":{"transitions":[{"exp":"ab'+ab", "next": "0"},{"exp": "a'b", "next": "1"},{"exp": "a'b'", "next": "3"}],"outputs":{"x":0, "y":0}},
                    "1":{"transitions":[{"exp":"a'b+ab", "next": "1"},{"exp": "a'b'", "next": "4"},{"exp": "ab'", "next": "0"}],"outputs":{"x":0, "y":0}},
                    "2":{"transitions":[{"exp":"ab'+ab", "next": "2"},{"exp": "a'b'", "next": "3"},{"exp": "a'b", "next": "1"}],"outputs":{"x":0, "y":1}},
                    "3":{"transitions":[{"exp":"a'b'+ab", "next": "3"},{"exp": "a'b", "next": "5"},{"exp": "ab'", "next": "2"}],"outputs":{"x":0, "y":1}},
                    "4":{"transitions":[{"exp":"a'b'+ab", "next": "4"},{"exp": "a'b", "next": "5"},{"exp": "ab'", "next": "2"}],"outputs":{"x":1, "y":0}},
                    "5":{"transitions":[{"exp":"a'b+ab", "next": "5"},{"exp": "a'b'", "next": "4"},{"exp": "ab'", "next": "0"}],"outputs":{"x":1, "y":0}}
        }

```

#### Customizations

| Attribute                 | Type    | Default | Description                                                                                                                                                                                |
| ------------------------- | ------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `answers-name`            | string  | --      | The name of the answer field. This is used to reference the FSM in the grading and submission logic.                                                                                       |
| `weight`                  | integer | 1       | The weight or point value for the question. This is used when calculating the overall score for the question.                                                                              |
| `inputs`                  | string  | `"i"`  | A string of letters defining the input alphabet for the FSM. Each letter in the string is treated as a separate symbol.                                                              |
| `outputs`                 | string  | `"o"`   | A string of letters defining the output alphabet for the FSM. Each letter in the string is trated as a separate symbol.                                |
| `start`                   | integer | `0`    | Indicate the number of the start state.                                                               |

#### Details

The correct answer must be supplied in `server.py` as a dictionary.

The name of each state is the key in the dictionary. Each state name should be an integer. Default expectation is that states start at 0 and increase by 1 from there. Within each state dictionary entry is a list of transitions leaving the state and the output values. Each transition entry is a dictionary with two entries `exp` and `next`. `exp` should be a Boolean expression indicating when the transition should be taken. `next` should be an integer indicating the target next state of the transition. `outputs` is a dictionary where the keys should match the output variables.

[eliotwrobson]: https://github.com/eliotwrobson
[Surg-Dev]: https://github.com/Surg-Dev
[TheorieLearn]: https://theorielearn.github.io/