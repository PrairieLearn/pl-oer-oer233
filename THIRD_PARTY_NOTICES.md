# Third-party notices

The files listed here were not written by the OER 233 authors. They are **not**
covered by the CC BY-NC 4.0 or MIT licenses in [LICENSE](LICENSE). Each one keeps
its own license, summarized below. Where a license requires its full text to
accompany the files, that text is included in this document or in
[LICENSES/](LICENSES/).

## Open items (to be resolved by the maintainers)

- **JsSpim** (see below): the upstream project does not declare a license.
- **CMU `mips_defines.v`** (see below): copies that have been modified need the
  modification notice that license requires.
- **MIPS Reference Data card**: publisher copyright; needs permission or removal.

---

## Course content from third parties

### MIPS Reference Data ("green sheet")

- File: `clientFilesCourse/MIPS_green_sheet.pdf`
- Source: Patterson & Hennessy, *Computer Organization and Design* (Morgan Kaufmann / Elsevier).
- License: © the publisher, all rights reserved. Not licensed for redistribution
  by this repository.

### C operator precedence table

- Files: `clientFilesCourse/C_precedence_table.html`,
  `clientFilesCourse/C Operator Precedence.pdf`
- Source: adapted from <https://en.cppreference.com/w/c/language/operator_precedence>
- License: cppreference.com content is available under the Creative Commons
  Attribution-ShareAlike 3.0 Unported License (CC BY-SA 3.0,
  <https://creativecommons.org/licenses/by-sa/3.0/>). Adaptations of it in this
  repository are also licensed CC BY-SA 3.0, not CC BY-NC 4.0.

---

## Software

| Component | Location in this repository | License |
|---|---|---|
| SPIM / QtSpim (James R. Larus) | `clientFilesCourse/QtSpim.zip`; `serverFilesCourse/*spimbot_autograder/QtSpimbot` (modified SPIM builds); `elements/pl-mips-debugger/clientFilesElement/wasm.*` | BSD 3-Clause (text below) |
| JsSpim (Shawn Zhong) | `elements/pl-mips-debugger/jsspim/`, parts of `elements/pl-mips-debugger/` | **No license declared upstream** — see below |
| CMU 18-447 `mips_defines.v` | `mips_defines.v` in `questions/lab04`, `lab05`, `lab08`, `lab10`, `verilogDatapathExamVSCode`, `verilogDatapathWorkspace` | CMU license (text below) |
| google-code-prettify | `clientFilesCourse/prettify.js` | Apache 2.0 ([LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt)) |
| Google Test 1.8.0 | `questions/lab11/part2/*/gtest-1.8.0/` | BSD 3-Clause (`LICENSE` in that folder) |
| Python packages (numpy, matplotlib, Pillow, schemdraw, kiwisolver, pyparsing, python-dateutil, six, and their bundled components) | `serverFilesCourse/digital_logic/lib/` | Various permissive licenses (each package's `*.dist-info/LICENSE*`) |
| jQuery UI 1.12.1 | `clientFilesCourse/jquery-ui.min.js` | MIT (header in file) |
| jQuery UI Touch Punch (Dave Furfero) | `clientFilesCourse/jquery.ui.touch-punch.min.js` | Dual MIT / GPL-2.0; used here under MIT (header in file) |
| finite state machine designer (Evan Wallace) | `clientFilesCourse/fsm.js` | MIT (header in file) |
| PEG.js-generated parsers | `clientFilesCourse/eparser.js`, `clientFilesCourse/shiftexp.js` | Generated output; grammars are course code (MIT) |
| WaveDrom, CodeMirror, Lo-Dash 2.4.1 | `clientFilesCourse/wavedrom/` | MIT |
| mustache.js | `serverFilesCourse/mustache.js` | MIT |
| D3 v5 (Mike Bostock) | `elements/pl-cache-visualizer/d3.v5.min.js` | BSD 3-Clause (<https://github.com/d3/d3/blob/v5.14.2/LICENSE>) |
| tinycc.py (Joerg Breitbart) | `elements/pl-cache-visualizer/tinycc.py` | MIT (header in file) |
| highlight.js 9.15.6 | `elements/pl-mips-debugger/clientFilesElement/highlight.min.js` | BSD 3-Clause |
| Parsing.py / eparser.py (Jason Evans) | `questions/verilogCombiWorkspace/blackbox*/` | MIT (header in file) |
| @zojize/fsm-builder 0.3.5 | `elements/pl-fsm-builder-new/node_modules/` | MIT |
| Datapath simulator bundle | `serverFilesCourse/datapath_simulator_autograder/dp_sim_dist/bundle.js` | Bundled npm dependencies; licenses not yet itemized |

---

## SPIM — BSD 3-Clause License

```
Copyright (c) 1990-2010, James R. Larus.
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

Redistributions of source code must retain the above copyright notice,
this list of conditions and the following disclaimer.

Redistributions in binary form must reproduce the above copyright notice,
this list of conditions and the following disclaimer in the documentation and/or
other materials provided with the distribution.

Neither the name of the James R. Larus nor the names of its contributors may be
used to endorse or promote products derived from this software without specific
prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE
GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## JsSpim

`pl-mips-debugger` is derived from JsSpim (<https://github.com/ShawnZhong/JsSpim>),
an online MIPS32 simulator by Shawn Zhong built on SPIM. The SPIM portions are
covered by the BSD license above. The JsSpim repository does not declare a
license for its own code. **Open item:** obtain a license or written permission
from the JsSpim author before treating these files as redistributable.

## Carnegie Mellon University — `mips_defines.v`

```
Redistributions of any form whatsoever must retain and/or include the
following acknowledgment, notices and disclaimer:

This product includes software developed by Carnegie Mellon University.

Copyright (c) 2004 by Babak Falsafi and James Hoe,
Computer Architecture Lab at Carnegie Mellon (CALCM),
Carnegie Mellon University.

This source file was written and maintained by Jared Smolens
as part of the Two-Way In-Order Superscalar project for Carnegie Mellon's
Introduction to Computer Architecture course, 18-447. The source file
is in part derived from code originally written by Herman Schmit and
Diana Marculescu.

You may not use the name "Carnegie Mellon University" or derivations
thereof to endorse or promote products derived from this software.

If you modify the software you must place a notice on or within any
modified version provided or made available to any third party stating
that you have modified the software.  The notice shall include at least
your name, address, phone number, email address and the date and purpose
of the modification.

THE SOFTWARE IS PROVIDED "AS-IS" WITHOUT ANY WARRANTY OF ANY KIND, EITHER
EXPRESS, IMPLIED OR STATUTORY, INCLUDING BUT NOT LIMITED TO ANYWARRANTY
THAT THE SOFTWARE WILL CONFORM TO SPECIFICATIONS OR BE ERROR-FREE AND ANY
IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE,
TITLE, OR NON-INFRINGEMENT.  IN NO EVENT SHALL CARNEGIE MELLON UNIVERSITY
BE LIABLE FOR ANY DAMAGES, INCLUDING BUT NOT LIMITED TO DIRECT, INDIRECT,
SPECIAL OR CONSEQUENTIAL DAMAGES, ARISING OUT OF, RESULTING FROM, OR IN
ANY WAY CONNECTED WITH THIS SOFTWARE (WHETHER OR NOT BASED UPON WARRANTY,
CONTRACT, TORT OR OTHERWISE).
```

The copies in this repository are not all identical. **Open item:** any copy
modified from the CMU original needs the modification notice described above.

## MIT License (for MIT-licensed components without a header in the file)

The following components are distributed under the MIT License, with these
copyright notices:

- mustache.js — Copyright (c) 2009 Chris Wanstrath (Ruby); Copyright (c) 2010-2014 Jan Lehnardt (JavaScript); Copyright (c) 2010-2015 The mustache.js community
- WaveDrom — Copyright (c) 2011-2014 Aliaksei Chapyzhenka
- CodeMirror — Copyright (C) Marijn Haverbeke and others

```
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
