class AccumulatorCPU:
    def __init__(self):
        self.memory = [0] * 32
        self.ac = 0
        self.pc = 0
        self.zf = 0
        self.running = True

    def update_flags(self):
        self.zf = 1 if self.ac == 0 else 0

    def execute(self, program):
        while self.running and self.pc < len(program):
            instruction = program[self.pc].strip().split()
            if not instruction:
                self.pc += 1
                continue

            opcode = instruction[0].upper()
            arg = int(instruction[1]) if len(instruction) > 1 else None

            if opcode == "LOAD":
                self.ac = self.memory[arg]
                self.update_flags()
                self.pc += 1

            elif opcode == "SET":
                self.ac = arg
                self.update_flags()
                self.pc += 1

            elif opcode == "ADD":
                self.ac += self.memory[arg]
                self.update_flags()
                self.pc += 1

            elif opcode == "SUB":
                self.ac -= self.memory[arg]
                self.update_flags()
                self.pc += 1

            elif opcode == "STORE":
                self.memory[arg] = self.ac
                self.pc += 1

            elif opcode == "JMP":
                self.pc = arg

            elif opcode == "JZ":
                if self.zf == 1:
                    self.pc = arg
                else:
                    self.pc += 1

            elif opcode == "PRINT_ACC":
                print(f"ACC: {self.ac} (PC: {self.pc}, ZF: {self.zf})")
                self.pc += 1

            elif opcode == "HALT":
                print("Program sonlandırıldı.")
                self.running = False

            else:
                print(f"Bilinmeyen komut: {opcode}")
                self.running = False


if __name__ == "__main__":
    cpu = AccumulatorCPU()

    sample_program = [
        "SET 10",
        "STORE 0",
        "SET 5",
        "ADD 0",
        "STORE 1",
        "PRINT_ACC",
        "SUB 1",
        "JZ 9",
        "PRINT_ACC",
        "HALT"
    ]

    cpu.execute(sample_program)
