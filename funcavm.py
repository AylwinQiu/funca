from lark import Lark, Transformer, Token

with open("funca.ebnf", "r") as f:
    funca_syntax = f.read()
parser = Lark(funca_syntax, start="block")
with open("test.funca", "r") as f:
    funca_code = f.read()
tree = parser.parse(funca_code)
class Block:
    def __init__(self, value):
        self.value = value
    pass
class Comment:
    pass
class Define:
    def __init__(self, define_name:str, value):
        # value is the code.
        self.define_name = define_name,
        self.value = value
        return
    pass
class ExprWithGuards:
    def __init__(self, value):
        self.value = value
    pass
class LeftArgs:
    def __init__(self, value:list):
        self.value = value
    pass
class RightArgs:
    def __init(self, value:list):
        self.value = value
    pass
class Expr:
    def __init__(self, value):
        self.value = value
    pass
class Guard:
    def __init__(self, value):
        self.value = value
    pass
class Pref:
    def __init__(self, value):
        self.value = value
    pass
class Operator:
    def __init__(self, value):
        self.value = value
        return
    pass
class UserOperator:
    def __init__(self, value):
        self.value = value
    pass
class FuncaTransformer(Transformer):
    def __init__(self):
        super().__init__()
        return
    def block(self, children):
        ans = []
        for i in children:
            if type(i)==Define:
                ans += [[Ins.SET_ENV, i.define_name, i.value]]
        return Block(ans)
    def comment(self, children):
        # Nothing to do so far.
        return
    def define(self, children):
        ans = []
        define_name = children[0].value
        # set left args
        i=1
        for name in children[1].value:
            arg_name:str = name.value
            ans += [[Ins.SET_ARGS, arg_name, i]]
            i+=1
        # set right args
        i=1
        for name in children[2].value:
            arg_name:str = name.value
            ans += [[Ins.SET_ARGS, arg_name, -i]]
            i+=1
        # set where.
        ans += children[-2].value
        ans += children[-4]
        ans += [[Ins.STOP_SIGN]]
        return Define(define_name, ans)
    def expr_with_guards(self, children):
        # in each guard
        ans =[]
        for i in range(len(children)):
            if type(children[i])==Guard:
                ans += [[Ins.GUARD, children[i].value.value, children[i-1].value]]
        if len(children)!=1:
            ans += [[Ins.DEFAULT, children[-1].value]]
        else:
            ans += children[-1].value
        return ExprWithGuards(ans)
    def left_args(self, children):

        return
    def right_args(self, children):
        return
    def expr(self, children):
        ans = []
        for i in range(len(children)):
            if type(children[i])==Operator:    # Here we match a Operator.
                # load the left value
                if i>0:
                    if type(children[i-1]) == Pref:
                        if type(children[i-1].value)==Expr:
                            ans +=[[Ins.FUNC, children[i-1].value.value],
                                   [Ins.CALL, 0]]
                        else:
                            # TODO: NAME|NUMBER|STRING
                            ans += [[Ins.LEFT, children[i-1].value.value]]
                            pass
                # Load the right value
                if i<len(children):
                    if type(children[i+1]) == Pref:
                        if type(children[i+1].value)==Expr:
                            ans += [[Ins.FUNC, children[i+1].value.value],
                                    [Ins.CALL, 1]]
                        else:
                            ans += [[Ins.RIGHT, children[i+1].value.value]]
                # Load the operator.
                if type(children[i].value)==Token:
                    op:str = children[i].value.value
                    pass
                else:
                    userExpr = i.value.value
                    ans += [[Ins.FUNC, children[i].value.value],
                            [Ins.CALL, 2]]
                ans += [[Ins.CALL, 0]]
        return Expr(ans)
    def guard(self, children):
        return Guard(children[0])
    def pref(self, children):
        return Pref(children[0])
    def operator(self, children):
        return Operator(children[0])
    def useroperator(self, children):
        return UserOperator(children[0].value)
class Ins:
    LEFT = 0    # Value
    RIGHT = 1   # Value 
    FUNC = 2 # Value    Code or string
    CALL = 3 # return position. /This instruction will 
    SET_ARGS = 4 # key:str, value:int positive means left value, negative for right value.
    GUARD = 5 # guard_expr, then_expr. / if matched this will jump after default.
    DEFAULT = 6 # expr
    SET_ENV = 7 # key:str, value:any pref
    STOP_SIGN=8 # VM will stop while meet this sign

class StackLRSign:
    pass
class StackFunctionLayer:
    pass
class FuncaVM():
    def __init__(self):
        self.stack = [] #[<left_ans>, <right_ans>, <function>, <args:dict>]
        self.global_funcs = {}
    def run_code(self, code, code_ptr=0):
        while code[code_ptr][0]!=Ins.STOP_SIGN:
            # TODO
            pass
            code_ptr+=1