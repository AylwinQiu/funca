from lark import Lark, Transformer, Token

with open("funca.ebnf", "r") as f:
    funca_syntax = f.read()
parser = Lark(funca_syntax, start="block")
with open("test.funca", "r") as f:
    funca_code = f.read()
tree = parser.parse(funca_code)
class Block:
    pass
class Comment:
    pass
class Define:
    pass
class ExprWithGuards:
    pass
class LeftArgs:
    pass
class RightArgs:
    pass
class Expr:
    pass
class Guard:
    pass
class Pref:
    pass
class Operator:
    pass
class UserOperator:
    pass

class FuncaTransformer(Transformer):
    def __init__(self):
        super().__init__()
        return
    def block(self, children):
        return
    def comment(self, children):
        return
    def define(self, children):
        return
    def expr_with_guards(self, children):
        return
    def left_args(self, children):
        return
    def right_args(self, children):
        return
    def expr(self, children):
        return
    def guard(self, children):
        return
    def pref(self, children):
        return
    def operator(self, children):
        return
    def useroperator(self, children):
        return
class Ins:
    LEFT = 0    # Value
    RIGHT = 1   # Value 
    CALL = 2    # addr
    JMP = 3
    JMPTO=4
    JMPBACK=5
    STOP_SIGN=6
class StackLRSign:
    pass
class StackFunctionLayer:
    pass
class FuncaVM():
    def __init__(self):
        self.stack = []
    def run_code(self, code, code_ptr=0):
        while code[code_ptr*2]!=Ins.STOP_SIGN:
            if code[code_ptr*2]==Ins.LEFT:
                value = code[code_ptr*2+1]
                self.stack[-1][0] = value
                pass
            if code[code_ptr*2]==Ins.RIGHT:
                value = code[code_ptr*2+1]
                self.stack[-1][1] = value
                pass
            if code[code_ptr*2]==Ins.CALL:
                function_addr = code[code_ptr*2+1]
                self.run_code(code, code_ptr=function_addr)
                # TODO: TOC here.
                pass
            if code[code_ptr*2]==Ins.JMP:
                pass
            if code[code_ptr*2]==Ins.JMPTO:
                pass
            if code[code_ptr*2]==Ins.JMPBACK:
                pass
            if code[code_ptr*2]==Ins.STOP_SIGN:
                pass
            pass
            code_ptr+=1