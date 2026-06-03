# HackAssembler

Translates Hack Assembly (`.asm`) into 16-bit binary machine code for the Hack computer.

## How it works

| Module | Role |
|--------|------|
| `Parser.py` | Reads and classifies instructions (A-instruction, C-instruction, label) |
| `Code.py` | Translates mnemonics (`dest`, `comp`, `jump`) into binary |
| `SymbolTable.py` | Resolves labels and variables to memory addresses |
| `Main.py` | Entry point — drives the two-pass assembly process |

Two passes are used: the first maps labels to line numbers, the second translates instructions to binary.

## Usage

```bash
python3 Main.py <file.asm>
```

## Pipeline

This is the final stage of the nand2tetris compilation pipeline:

```
Jack source → [JackCompiler] → VM code → [VMtranslator] → Assembly → [HackAssembler] → Binary
```

Part of the [nand2tetris](https://www.nand2tetris.org/) course (Project 06).
