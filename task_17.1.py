from pprint import pprint
class CPU:
    def __init__(self, a: int, b: int, c: int):
        self.instruction_pointer = 0
        self.OPTS = {
            0: self._adv,
            1: self._bxl,
            2: self._bst,
            3: self._jnz,
            4: self._bxc,
            5: self._out,
            6: self._bdv,
            7: self._cdv,
                }
        self.a = a
        self.b = b
        self.c = c
        self._output = []
        self._iterations = []

    def process(self, instructions: list[int], debug: bool = False) -> str:
        while self.instruction_pointer < len(instructions):
            self._iterations.append({"a": self.a, "b": self.b, "c":self.c})
            operation, operand = instructions[self.instruction_pointer:self.instruction_pointer+2]
            if debug:
                print(self._draw(instructions))
                print(f"\nOperation {operation} ({self.OPTS[operation].__name__}) with {operand}")
                input()
            self.OPTS[operation](operand)
            if debug and operation == 5: 
                print(f"Output: {self._output[-1]}")
                input()
        return ','.join(self._output)

    def _draw(self, instructions: list[int]) -> str:
        pre ="\033[?1049l\033[23;0;0t\033[?1049h\033[22;0;0t\033[0;0HRegister A: {a}\nRegister B: {b}\nRegister C: {c}\nProgram: {','.join([str(c) for c in instructions])} {self.instruction_pointer*2*' '}^"
        """
        """
        return pre

    def _get_combo_value(self, operand: int) -> int:
        if 0 <= operand < 4:
            return operand
        if operand == 4:
            return self.a
        if operand == 5:
            return self.b
        if operand == 6:
            return self.c
        raise ValueError

    def _bxl(self, operand) -> None:
        self.instruction_pointer += 2
        self.b = self.b ^ operand

    def _bst(self, operand) -> None:
        self.instruction_pointer += 2
        self.b = self._get_combo_value(operand) % 8

    def _jnz(self, operand) -> None:
        if not self.a:
            self.instruction_pointer += 2
            return
        if operand == 0:
            #pprint(self._iterations)
            #input()
            self._iterations = []
        self.instruction_pointer = operand

    def _bxc(self, operand) -> None:
        self.instruction_pointer += 2
        self.b = self.b ^ self.c

    def _out(self, operand) -> None:
        self.instruction_pointer += 2
        self._output.append(str(self._get_combo_value(operand) % 8))

    def _adv(self, operand) -> None:
        self.instruction_pointer += 2
        self.a = self.a // 2 ** self._get_combo_value(operand)

    def _bdv(self, operand) -> None:
        self.instruction_pointer += 2
        self.b = self.a // 2 ** self._get_combo_value(operand)

    def _cdv(self, operand) -> None:
        self.instruction_pointer += 2
        self.c = self.a // 2 ** self._get_combo_value(operand)



#init_registers = [
#        (0, 0, 9),
#        (10, 0, 0),
#        (2024, 0, 0),
#        (0, 29, 0),
#        (0, 2024, 43690),
#        ]
#commands = [
#        (2, 6),
#        (5, 0 , 5, 1, 5, 4),
#        (0,1,5,4,3,0),
#        (1,7),
#        (4, 0),
#        ]
#results = {
#        (0, 1, 9): '',
#        (10, 0, 0): '0,1,2',
#        (0, 0, 0): '4,2,5,6,7,7,7,7,3,1,0',
#        (0, 26, 0): '',
#        (0, 44354, 43690): '',
#        }
#
#
#for init_regs, c, res in zip(init_registers, commands, results):
#    cpu = CPU(*init_regs)
#    processed = cpu.process(c)
#    a, b, c = res
#    output = results[res]
#    print(f"{init_regs}")
#    assert a == cpu.a, cpu.a
#    assert b == cpu.b, cpu.b
#    assert c == cpu.c, cpu.c
#    assert output == processed

start = 281474976710656
for i in range(2**48, 2**49):
    c = CPU(i, 0, 0)
    commands = [2,4,1,1,7,5,1,5,0,3,4,3,5,5,3,0]
    str_commands = ','.join(str(c) for c in commands)
    res = c.process(commands)
    if i % 10_000 == 0:
        print(i / (2**48), "processed")
    if res == str_commands:
        print(f"\n\nIT IS {i}\n\n!")
if False:
    print("Commands", str_commands)
    print("Output: ", res)
    if len(res) < len(commands) * 2 - 1:
        print("To small")
    elif len(res) > len(commands) * 2 - 1:
        print("To big")
    else:
        print("Enough")


# (x ^ 1) ^ 5 == x % x ^ 1   
# x < 8


#3,0: A = 0 B = 0 C = x
#5,5: A = 0 B = 0 C = x
#4,3: A = 0 B = x C = 1
#0,3: A = 0 B = 1 C = 1      
#1,5: A = 5 B = 1 C = 1       
#7,5: A = 5 B = 4 C = 1
#1,1: A = 5 B = 4 C = 1
#2,4: A = 5 B = 5 C = ?

#3,0: A = x B = 3 C = ?
#5,5: A = 5 B = 3 C = ?


#4,3: A = 0 B = 6 C = 6
#0,3: A = 6 B = 6 C = 6
#1,5: A = 6 B = 6 C = 6
#7,5: A = 6 B = 3 C = 6
#1,1: A = 7 B = 3 C = 6
#2,4: A = 7 B = 7 C = 6


def find(a0, b0, b1):
    a_start = a0 * 8
    a_end = (a0 + 1) * 8
    for a in range(a_start, a_end):
        for c in range(0, a_end):
            b = a % 8
            b = b ^ 1
            c0 = a // (2 ** b)
            b = b ^ 5
            b = b ^ c
            if b == b0:
                for idk in range(1000):
                print(f"{a = } {b = } {c = }")


