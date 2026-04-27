## Very basic stack-based VM made in Python.

I wanted to try this project so I could get a better conceptual understanding of the process programs take to go all the way from electrical signals to fully funcitoning programs.

## What it does
- Defines a small instruction set (PUSH, ADD, JMP, etc.)
- Maintains a value stack and a program counter
- Dispatches each instruction through a handler table
- Runs a hardcoded program end-to-end

## Take-aways
- Stack-based VM's instruction sets take most operands implicity, often decided based on the instruction and the current vm object.
- Enumeration over dictionaries lets you index over key-value pairs. Ex: `index 0: key: JMP value:4`
- Within classes, as far as I can tell, `def __init__` is essentially just used as a constructor method in Python
- Arguments passed to `__init__` give each instance its own values — they are NOT shared across instances.

## Whats next?
A simple assembler so I no longer have to write raw bytecode by hand.
