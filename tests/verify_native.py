#!/usr/bin/env python3
"""Compare browser truth-table fixture with native Logisim 2.7.1.

Usage: python tests/verify_native.py 'path/to/logisim.jar:path/to/dependency/*'
Only temporary circuit copies are created, never the original .circ.
"""
import concurrent.futures
import json
import pathlib
import selectors
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE.parent / "roll-number-generator.circ"
EXPECTED = json.loads((HERE / "native-logisim-table.json").read_text())
PIN_BITS = {(80,350):0, (80,380):1, (80,410):2, (80,440):3}
# Native Analyze.getPinLabels orders output pins top-down then left-right:
# F3, A+, F2, B+, F1, C+, F0.
OUTPUT_PINS = {(1110,100):'F3',(790,150):'Aplus',(1110,230):'F2',
               (780,380):'Bplus',(1130,410):'F1',(780,600):'Cplus',(1130,720):'F0'}

def native_row(index, classpath, root_dir):
    circuit = ET.parse(SOURCE)
    root = circuit.getroot()
    generator, block = root.findall("circuit")
    assert generator.get("name") == "Roll-No. Generator"
    assert block.get("name") == "Block"
    # The Block and custom appearance reference input pins which are replaced
    # with constants for this truth-table harness. Remove them only in the
    # temporary copy; all decoder/gate/tunnel components and wires stay intact.
    root.remove(block)
    for appearance in generator.findall("appear"):
        generator.remove(appearance)
    for component in generator.findall("comp"):
        xy = tuple(map(int,component.get("loc").strip("()").split(",")))
        if component.get("name") == "Pin" and xy in PIN_BITS:
            component.set("name","Constant")
            for attr in component.findall("a"):
                component.remove(attr)
            ET.SubElement(component,"a",name="value",val="0x"+str((index>>PIN_BITS[xy])&1))
        elif component.get("name") == "Pin" and xy in OUTPUT_PINS:
            ET.SubElement(component,"a",name="label",val=OUTPUT_PINS[xy])
    path = root_dir / f"row{index}.circ"
    circuit.write(path, encoding="utf-8", xml_declaration=True)
    # TTY simulation keeps running after the first stable row in a clockless
    # generator; read that settled row then terminate the private process.
    with (root_dir / f"row{index}.stderr").open("w+") as errors:
        process = subprocess.Popen(["java","-Djava.awt.headless=true",
            "-Djava.util.prefs.userRoot="+str(root_dir / f"prefs{index}"),
            "-cp",classpath,"com.cburch.logisim.Main","-tty","table",str(path)],
            stdout=subprocess.PIPE,stderr=errors,text=True)
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(process.stdout,selectors.EVENT_READ)
                if not selector.select(timeout=45):
                    raise RuntimeError(f"Native row {index} timed out")
                row = process.stdout.readline().strip().split()
            if len(row)!=7 or any(bit not in ("0","1") for bit in row):
                errors.seek(0)
                raise RuntimeError(f"Invalid native row {index}: {row}; {errors.read()}")
            return list(map(int,row))
        finally:
            process.terminate()
            try: process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()

def main():
    if len(sys.argv)!=2: raise SystemExit(__doc__)
    with tempfile.TemporaryDirectory(prefix="native-logisim-") as path:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            rows=list(executor.map(lambda i:native_row(i,sys.argv[1],pathlib.Path(path)),range(16)))
    assert rows==EXPECTED, (rows,EXPECTED)
    print("16/16 native Logisim input combinations match the fixture.")

if __name__ == "__main__": main()
