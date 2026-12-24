# Digital Logic Design — Logisim

A finite-state-machine circuit from a Digital Logic Design course, built in Logisim 2.7.1. The design uses combinational next-state/output logic and sequential state elements to generate an assigned digit sequence.

## Circuit

Open [roll-number-generator.circ](roll-number-generator.circ) in Logisim. It includes two circuits:

- **Roll-No. Generator**: a four-bit decoder, minterm-driven OR gates, next-state outputs, and four output bits.
- **Block**: integrates the generator with three D flip-flops, clocks, splitters, and two hexadecimal displays.

Select the appropriate circuit in the project explorer and inspect the component connections. The clocked state circuit can be explored using the simulator's controls.

## Verification and scope

The circuit file was recovered from the author's original coursework archive. Its XML parses successfully, and structural comparison with the original confirms that every component, wire, circuit, and attribute is identical except for two non-operational text labels. The original assigned enrolled-student sequence is retained with the owner's explicit consent; the literal identifier and personal name labels are omitted from the public copy. No other students' circuits are included.

Logisim simulation was not available during repository preparation; this is structural verification rather than a claim of simulated correctness.

Original circuit design by Fahad Javaid; public documentation and label changes were added for this collection.
