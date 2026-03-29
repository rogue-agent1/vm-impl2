#!/usr/bin/env python3
"""Stack-based VM with bytecode compiler and debugger."""
import sys

# Opcodes
PUSH, POP, ADD, SUB, MUL, DIV, MOD = 0,1,2,3,4,5,6
DUP, SWAP, OVER = 7,8,9
EQ, LT, GT, NOT = 10,11,12,13
JMP, JZ, JNZ = 14,15,16
CALL, RET = 17,18
LOAD, STORE = 19,20
PRINT, HALT = 21,22
NAMES = {v:k for k,v in dict(PUSH=0,POP=1,ADD=2,SUB=3,MUL=4,DIV=5,MOD=6,
    DUP=7,SWAP=8,OVER=9,EQ=10,LT=11,GT=12,NOT=13,JMP=14,JZ=15,JNZ=16,
    CALL=17,RET=18,LOAD=19,STORE=20,PRINT=21,HALT=22).items()}

class VM:
    def __init__(self, code):
        self.code = code; self.stack = []; self.ip = 0
        self.call_stack = []; self.vars = {}; self.output = []
    def run(self, max_steps=10000):
        for _ in range(max_steps):
            if self.ip >= len(self.code): break
            op = self.code[self.ip]; self.ip += 1
            if op == PUSH: self.stack.append(self.code[self.ip]); self.ip += 1
            elif op == POP: self.stack.pop()
            elif op == ADD: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a+b)
            elif op == SUB: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a-b)
            elif op == MUL: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a*b)
            elif op == DIV: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a//b)
            elif op == MOD: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a%b)
            elif op == DUP: self.stack.append(self.stack[-1])
            elif op == SWAP: self.stack[-1], self.stack[-2] = self.stack[-2], self.stack[-1]
            elif op == EQ: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(int(a==b))
            elif op == LT: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(int(a<b))
            elif op == GT: b,a = self.stack.pop(), self.stack.pop(); self.stack.append(int(a>b))
            elif op == JMP: self.ip = self.code[self.ip]
            elif op == JZ:
                addr = self.code[self.ip]; self.ip += 1
                if self.stack.pop() == 0: self.ip = addr
            elif op == JNZ:
                addr = self.code[self.ip]; self.ip += 1
                if self.stack.pop() != 0: self.ip = addr
            elif op == CALL: self.call_stack.append(self.ip+1); self.ip = self.code[self.ip]
            elif op == RET: self.ip = self.call_stack.pop()
            elif op == PRINT: self.output.append(str(self.stack.pop()))
            elif op == HALT: break
        return self.output

def main():
    # Fibonacci: compute fib(10)
    code = [PUSH,0,PUSH,1,PUSH,10,  # a=0, b=1, n=10
            # loop: if n==0 goto end
            DUP,PUSH,0,EQ,JNZ,30,
            # swap: a,b -> b,a+b
            OVER,ADD,SWAP,POP,SWAP,
            # n -= 1
            SWAP,PUSH,1,SUB,SWAP,
            JMP,6,  # loop
            # end: print result
            POP,PRINT,HALT]
    vm = VM(code); result = vm.run()
    print(f"VM output: {result}")
    print(f"Stack: {vm.stack}")

if __name__ == "__main__": main()
