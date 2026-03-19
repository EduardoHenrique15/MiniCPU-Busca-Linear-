class MiniCPU:
    def __init__(self):
        self.mem = [0] * 256
        self.reg = [0, 0, 0, 0]
        self.pc = 0
        self.zf = 0
        self.running = True
        self.ciclo = 0

    def carregar_desafio_11(self):
        self.mem[0x08] = 56 
        array_dados = [12, 34, 56, 78, 90, 11, 22, 33]
        for i, valor in enumerate(array_dados):
            self.mem[0x10 + i] = valor 

        self.mem[0], self.mem[1], self.mem[2] = 0x05, 1, 0
        self.mem[3], self.mem[4], self.mem[5] = 0x05, 3, 8
        
        self.mem[6], self.mem[7], self.mem[8] = 0x01, 2, 0x12 
        self.mem[9], self.mem[10], self.mem[11] = 0x05, 0, 0x08 
        self.mem[12], self.mem[13], self.mem[14] = 0x01, 3, 0x08 
        self.mem[15], self.mem[16], self.mem[17] = 0x06, 2, 3    
        self.mem[18], self.mem[19], self.mem[20] = 0x08, 24, 0   
        
        self.mem[24], self.mem[25], self.mem[26] = 0x05, 1, 2    
        self.mem[27], self.mem[28], self.mem[29] = 0x02, 1, 0x20 
        self.mem[30], self.mem[31], self.mem[32] = 0x0A, 0, 0    

    def fetch(self):
        op = self.mem[self.pc]
        a = self.mem[self.pc + 1]
        b = self.mem[self.pc + 2]
        self.pc += 3
        return op, a, b

    def decode_execute(self, op, a, b):
        if op == 0x01:
            self.reg[a] = self.mem[b]
        elif op == 0x02:
            self.mem[b] = self.reg[a]
        elif op == 0x03:
            self.reg[a] = (self.reg[a] + self.reg[b]) & 0xFF
        elif op == 0x05:
            self.reg[a] = b
        elif op == 0x06:
            self.zf = 1 if self.reg[a] == self.reg[b] else 0
        elif op == 0x07:
            self.pc = a
        elif op == 0x08:
            if self.zf: self.pc = a
        elif op == 0x0A:
            self.running = False

    def trace(self, op, a, b):
        nomes = {1:'LOAD', 2:'STORE', 3:'ADD', 5:'MOV', 6:'CMP', 7:'JMP', 8:'JZ', 10:'HALT'}
        nome = nomes.get(op, '???')
        print(f"Ciclo {self.ciclo}: {nome:<5} {a},{b} | R0={self.reg[0]:3} R1={self.reg[1]:3} R2={self.reg[2]:3} R3={self.reg[3]:3} | PC={self.pc:3} ZF={self.zf}")

    def run(self):
        self.carregar_desafio_11()
        while self.running and self.pc < 256:
            self.ciclo += 1
            op, a, b = self.fetch()
            self.decode_execute(op, a, b)
            self.trace(op, a, b)
        print(f"\nResultado final em 0x20: {self.mem[0x20]}")

cpu = MiniCPU()
cpu.run()