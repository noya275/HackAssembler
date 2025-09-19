import os
import sys
import typing
from SymbolTable import SymbolTable
from Parser import Parser, A_COMMAND, L_COMMAND, C_COMMAND
from Code import Code


def assemble_file(input_file: typing.TextIO, output_file: typing.TextIO) -> None:
    """Assembles a single file.
    Args:
        input_file (typing.TextIO): the file to assemble.
        output_file (typing.TextIO): writes all output to this file.
    """
    symbol_table = SymbolTable()
    code = Code()

    # first pass
    line_num = 0
    first_parser = Parser(input_file)
    while first_parser.has_more_commands():
        first_parser.advance()
        if first_parser.command_type() == L_COMMAND:
            symbol_table.add_entry(first_parser.symbol(), line_num)
            line_num -= 1
        line_num += 1

    # second pass
    input_file.seek(0)
    ram_address = 16
    second_parser = Parser(input_file)
    while second_parser.has_more_commands():
        second_parser.advance()
        if not second_parser.has_more_commands():
            break
        if second_parser.command_type() == A_COMMAND:
            if second_parser.symbol().isdigit():
                binary = "0" + format(int(second_parser.symbol()), "015b")
                output_file.write(binary + "\n")
            elif symbol_table.contains(second_parser.symbol()):
                address = symbol_table.get_address(second_parser.symbol())
                binary = "0" + format(address, "015b")
                output_file.write(binary + "\n")
            else:
                symbol_table.add_entry(second_parser.symbol(), ram_address)
                binary = "0" + format(ram_address, "015b")
                output_file.write(binary + "\n")
                ram_address += 1
        if second_parser.command_type() == C_COMMAND:
            comp_binary = code.comp(second_parser.comp())
            dest_binary = code.dest(second_parser.dest())
            jump_binary = code.jump(second_parser.jump())
            binary = comp_binary + dest_binary + jump_binary
            output_file.write(binary + "\n")


if "__main__" == __name__:
    # Parses the input path and calls assemble_file on each input file.
    # This opens both the input and the output files!
    # Both are closed automatically when the code finishes running.
    # If the output file does not exist, it is created automatically in the
    # correct path, using the correct filename.
    if not len(sys.argv) == 2:
        sys.exit("Invalid usage, please use: Assembler <input path>")
    argument_path = os.path.abspath(sys.argv[1])
    if os.path.isdir(argument_path):
        files_to_assemble = [
            os.path.join(argument_path, filename)
            for filename in os.listdir(argument_path)]
    else:
        files_to_assemble = [argument_path]
    for input_path in files_to_assemble:
        filename, extension = os.path.splitext(input_path)
        if extension.lower() != ".asm":
            continue
        output_path = filename + ".hack"
        with open(input_path, 'r') as input_file, \
                open(output_path, 'w') as output_file:
            assemble_file(input_file, output_file)
