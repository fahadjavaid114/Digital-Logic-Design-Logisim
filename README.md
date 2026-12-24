# Digital Logic Design — Logisim

**Live demo:** [https://fahadjavaid114.github.io/Digital-Logic-Design-Logisim/](https://fahadjavaid114.github.io/Digital-Logic-Design-Logisim/)

A finite-state-machine circuit from a Digital Logic Design course, built in Logisim 2.7.1. The design uses combinational next-state/output logic and sequential state elements to generate an assigned digit sequence.

## Local run setup

Clone the repository (or download its ZIP and open the extracted folder):

```sh
git clone https://github.com/fahadjavaid114/Digital-Logic-Design-Logisim.git
cd Digital-Logic-Design-Logisim
```

Install Logisim 2.7.1, then open [roll-number-generator.circ](roll-number-generator.circ) in Logisim. It includes two circuits:

- **Roll-No. Generator**: a four-bit decoder, minterm-driven OR gates, next-state outputs, and four output bits.
- **Block**: integrates the generator with three D flip-flops, clocks, splitters, and two hexadecimal displays.

Select the appropriate circuit in the project explorer and inspect the component connections. The clocked state circuit can be explored using the simulator's controls.

## Verification and scope

The circuit file was recovered from the author's original coursework archive. Its XML parses successfully, and structural comparison with the original confirms that every component, wire, circuit, and attribute is identical except for two non-operational text labels. The original assigned enrolled-student sequence is retained with the owner's explicit consent; the literal identifier and personal name labels are omitted from the public copy. No other students' circuits are included.

The combinational generator has now been evaluated for all 16 possible A/B/C/x inputs using native Logisim 2.7.1. Its exact results are recorded in `tests/native-logisim-table.json`; the browser equations were independently tested against every row. The original circuit file remains byte-for-byte unchanged (SHA-256 `def50ce82c084fdd3989fe431a02b8df1d53d994c38397c0c198376443795b7d`). The native clocked Block's timing behavior was not evaluated.

Original circuit design by Fahad Javaid; public documentation and label changes were added for this collection.

## Browser FSM explorer

[Open the interactive browser demo](https://fahadjavaid114.github.io/Digital-Logic-Design-Logisim/). Choose the current 3-bit state and input x, observe the selected decoder minterm, the seven OR-gate outputs, the hexadecimal output and next-state bits. The clock-step button models simultaneous D flip-flop updates using the native-verified combinational truth table; it is not a native Logisim emulator and does not claim propagation-delay or separate-clock timing fidelity.

Serve the dependency-free `web/` directory locally, for example `python -m http.server --directory web 8000`. Run `node --test tests/logic.test.mjs` to check all sixteen input combinations and the original circuit checksum. To regenerate the native comparison, install Logisim 2.7.1 and run:

```bash
python tests/verify_native.py '/path/to/logisim.jar:/path/to/dependencies/*'
```

The native verification harness uses only temporary copies, replacing the four input pins with one-bit constants for each combination and removing the unused Block and custom appearance from those copies. Decoder, splitter, tunnels, OR gates, outputs, and their wiring remain unchanged. The native table orders pins top-down; the corresponding output order is F3, A+, F2, B+, F1, C+, F0. The browser reproduces all values, including the original behavior for state 7.
