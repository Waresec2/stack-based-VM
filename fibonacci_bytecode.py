# Brain compile of Fibonacci sequence. (fibonacci.py)

# Using fibonacci.py what operations are needed for the program?
'''
LOAD - read value of n at memory address n -> push the value of n to the stack
PUSH - push n -> n, as a const or var, onto the stack
STORE - pop n -> store n in memory at chosen address for n
ADD - operand for top of stack computation
SUB - operand for top of stack computation
JZ - jump if zero
JMP - unconditional jump
HALT - stop program
PRINT - pop n -> print to stdout
'''


# Converting fibonacci to my bytecode operations for set n = 10, answer is 55
'''
PUSH 10
STORE n # n = 10
PUSH 0
STORE a # a = 0
PUSH 1
STORE b # b = 1
PUSH 0
STORE count # count = 0

# loop_start:
    LOAD count
    LOAD n
    SUB # count - n
    JZ end: # jump to end if count == n

    LOAD a
    LOAD b
    ADD # a + b
    STORE tmp # tmp = a + b
    LOAD b
    STORE a # a = b
    LOAD tmp
    STORE b # b = tmp
    LOAD count
    PUSH 1
    ADD # count + 1
    STORE count # count = count + 1
    JMP loop_start: # jump to the start of the loop

# end:
    LOAD a
    PRINT
    HALT
'''


# PROJECT STARTS HERE
bytecode = [
    ("PUSH", 10),
    ("STORE", "n"),
    ("PUSH", 0),
    ("STORE", "a"),
    ("PUSH", 1),
    ("STORE", "b"),
    ("PUSH", 0),
    ("STORE", "count"),
    ("LABEL", "loop_top"),
    ("LOAD", "count"),
    ("LOAD", "n"),
    ("SUB",),
    ("JZ", "end"),
    ("LOAD", "a"),
    ("LOAD", "b"),
    ("ADD",),
    ("STORE", "tmp"),
    ("LOAD", "b"),
    ("STORE", "a"),
    ("LOAD", "tmp"),
    ("STORE", "b"),
    ("LOAD", "count"),
    ("PUSH", 1),
    ("ADD",),
    ("STORE", "count"),
    ("JMP", "loop_top"),
    ("LABEL", "end"),
    ("LOAD", "a"),
    ("PRINT",),
    ("HALT",),
]


# Start of VM class
class VM:

    def __init__(self, bytecode):
        '''
        Consutrctor class for the VM
        # stack memory storage
        # variable memory storage
        # program counter (register/pointer)
        # program memory storage (text)
        '''
        self.stack = []
        self.var = {}
        self.pc = 0
        self.code = bytecode
        self.labels = {}

        # create labels dictionary
        # i is the INDEX of the LOOP, inst is the WHOLE tuple
        # inst[0] is the opcode, the 0th index of the tuple.
        for i, inst in enumerate(self.code):
            opcode = inst[0]  # key - opcode
            if opcode == "LABEL":
                name = inst[1]
                self.labels[name] = i

    def PUSH(self, value):
        # pushes value onto stack
        self.stack.append(value)
        return

    def POP(self):
        # pops value from stack
        self.stack.pop()
        return

    def LOAD(self, address):
        # loads value from memory at address
        self.stack.append(self.var[address])
        return

    def STORE(self, address):
        # stores value on stack at address
        self.var[address] = self.stack.pop()
        return

    def ADD(self):
        # adds two values from the top of the stack
        a = self.stack.pop()
        b = self.stack.pop()
        # appends result to the stack
        self.stack.append(a + b)
        return

    def SUB(self):
        # subtracts two values from the top of the stack
        b = self.stack.pop()
        a = self.stack.pop()
        # appends result to the stack
        self.stack.append(a - b)
        return

    def JZ(self, name):
        # jumps to label.name if the top of the stack is 0
        if self.stack.pop() == 0:
            self.pc = self.labels[name]
        return

    def JMP(self, name):
        # jumps to address, sets pc to the address index
        self.pc = self.labels.get(name)
        return

    def HALT(self):
        # halts the program
        self.running = False
        return

    def PRINT(self):
        # prints the top of the stack
        print(self.stack.pop())
        return

    # FETCH DECODE EXECUTE
    def run(self):
        self.running = True
        while self.running:
            instruction = self.code[self.pc]  # fetch instruction line
            self.pc += 1  # decode
            opcode, *args = instruction  # get instruction

            # Execute
            if opcode == "LABEL":
                continue
            elif opcode == "PUSH":
                self.PUSH(args[0])
            elif opcode == "STORE":
                self.STORE(args[0])
            elif opcode == "LOAD":
                self.LOAD(args[0])
            elif opcode == "ADD":
                self.ADD()
            elif opcode == "SUB":
                self.SUB()
            elif opcode == "JZ":
                self.JZ(args[0])
            elif opcode == "JMP":
                self.JMP(args[0])
            elif opcode == "HALT":
                self.HALT()
            elif opcode == "PRINT":
                self.PRINT()
            else:
                raise Exception(f"Unknown opcode: {opcode}")


if __name__ == "__main__":
    vm = VM(bytecode)  # initalize VM with bytecode instructions
    vm.run()  # run the program via def run in the VM class
