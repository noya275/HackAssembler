import typing
A_COMMAND = "A_COMMAND"
L_COMMAND = "L_COMMAND"
C_COMMAND = "C_COMMAND"
COMMENT = "//"
AT = "@"
LEFT_PARENTHESIS = "("
RIGHT_PARENTHESIS = ")"
EQUALS = "="
SEMICOLON = ";"
NULL = "null"


class Parser:
    """Encapsulates access to the input code. Reads an assembly program
    by reading each command line-by-line, parses the current command,
    and provides convenient access to the commands components (fields
    and symbols). In addition, removes all white space and comments.
    """

    def __init__(self, input_file: typing.TextIO) -> None:
        """Opens the input file and gets ready to parse it.
        Args:
            input_file (typing.TextIO): input file.
        """
        self.__input_file = input_file
        self.__has_more_commands = True
        self.__cur_inst = None

    def has_more_commands(self) -> bool:
        """Are there more commands in the input?
        Returns:
            bool: True if there are more commands, False otherwise.
        """
        return self.__has_more_commands

    def advance(self) -> None:
        """Reads the next command from the input and makes it the current command.
        Should be called only if has_more_commands() is true.
        """
        self.__cur_inst = self.__input_file.readline()
        # while cur_inst is white space advance cur_inst
        while self.__cur_inst and (self.__cur_inst.partition(
                COMMENT)[0].isspace() or self.__cur_inst.startswith(COMMENT)):
            self.__cur_inst = self.__input_file.readline()
        # if reached EOF there are no more commands
        if not self.__cur_inst:
            self.__has_more_commands = False

    def command_type(self) -> str:
        """
        Returns:
            str: the type of the current command:
            "A_COMMAND" for @Xxx where Xxx is either a symbol or a decimal number
            "C_COMMAND" for dest=comp;jump
            "L_COMMAND" (actually, pseudo-command) for (Xxx) where Xxx is a symbol
        """
        if self.__cur_inst.startswith(AT) or \
                self.__cur_inst.partition(AT)[0].isspace():
            return A_COMMAND
        elif self.__cur_inst.startswith(LEFT_PARENTHESIS) or \
                self.__cur_inst.partition(LEFT_PARENTHESIS)[0].isspace():
            return L_COMMAND
        return C_COMMAND

    def symbol(self) -> str:
        """
        Returns:
            str: the symbol or decimal Xxx of the current command @Xxx or
            (Xxx). Should be called only when command_type() is "A_COMMAND" or 
            "L_COMMAND".
        """

        if self.command_type() == A_COMMAND:
            return self.__cur_inst.partition(COMMENT)[0].partition(AT)[
                2].strip()
        return self.__cur_inst.partition(COMMENT)[0].partition(
            LEFT_PARENTHESIS)[2].replace(" ", "").strip().strip(RIGHT_PARENTHESIS)

    def dest(self) -> str:
        """
        Returns:
            str: the dest mnemonic in the current C-command. Should be called 
            only when commandType() is "C_COMMAND".
        """
        command = self.__cur_inst.partition(COMMENT)[0].replace(" ", "")
        if EQUALS in command:
            return command.partition(EQUALS)[0].strip()
        return NULL

    def comp(self) -> str:
        """
        Returns:
            str: the comp mnemonic in the current C-command. Should be called 
            only when commandType() is "C_COMMAND".
        """
        command = self.__cur_inst.partition(COMMENT)[0].replace(" ", "")
        if EQUALS in command:
            return command.partition(EQUALS)[2].partition(SEMICOLON)[0].strip()
        return command.partition(SEMICOLON)[0].strip()

    def jump(self) -> str:
        """
        Returns:
            str: the jump mnemonic in the current C-command. Should be called 
            only when commandType() is "C_COMMAND".
        """
        command = self.__cur_inst.partition(COMMENT)[0].replace(" ", "")
        if SEMICOLON in command:
            return command.partition(SEMICOLON)[2].strip()
        return NULL
