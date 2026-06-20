## `pl-cache-visualizer` element

A `pl-cache-visualizer` generates a step-by-step cache visualization for a given code under a specific cache configuration. It can be embedded in the question or answer panel(s).

#### Sample Element

```html
<pl-cache-visualizer
  name="cache-input" 
  size=64
  bsize=8
  asso=2
  addrbits=32
  addrs='{"A": "0x00000000"}'>

#define M 16
int foobar[M];
for (int i = 0; i < M; i += step) {
  foobar[i] = foobar[i] + foobar[i+1];
}

</pl-cache-visualizer>
```

#### Customizations

Attribute | Type | Default | Description
--- | --- | --- | ---
`weight` | integer | 1 | Weight to use when computing a weighted average score over elements.
`size` | integer | 0 | Size of the given cache configuration.
`bsize` | integer | 0 | Block size of the given cache configuration.
`asso` | integer | 0 | Associativity of the given cache configuration.
`addrbits` | 32 | special | Bits of addresses of the given cache configuration.
`addrs` | string (json) | - | Size of the given cache configuration.
`safe-mode` | boolean | false | Enables the safe mode of cache simulator.

A C code snippet should be given in the inner HTML of this element.