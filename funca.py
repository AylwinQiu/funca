from lark import Lark, Transformer, Token
from lupa import LuaRuntime
import sys
funca_syntax = """
block : (define|comment)+
comment : NAME ":-" /.+?/ ";"
define : NAME [left_args "," right_args] "=" expr_with_guards [WHERE block END]
expr_with_guards : (expr guard)* expr
left_args : NAME*
right_args : NAME*
expr : (pref | operator)+
guard : "," expr ";"
pref : NAME | "(" expr ")" | NUMBER | STRING 
operator: OP | useroperator
useroperator: "{" expr "}"

WHERE.2: "where"
END.2: "end"
NAME: /[a-zA-Z_]\\w*/
OP: "+" | "-" | "*" | "/" | "==" | ">" | "<" | "<=" | ">=" | "!=" | "neg" | "#" | "&&" | "||" | "!" 
%import common.NUMBER
%import common.ESCAPED_STRING -> STRING
%import common.WS
%ignore WS
"""
with open("funca.ebnf", "r") as f:
    funca_syntax = f.read()

parser = Lark(funca_syntax, start="block")
with open("test.funca", "r") as f:
    funca_code = f.read()
tree = parser.parse(funca_code)
#print(tree.pretty())
class Guard:
    def __init__(self, expr):
        self.expr = expr
class MyTransformer(Transformer):
    def __init__(self):
        super().__init__()
        return
    def operator(self, children)->list[list[str|Token]|str]:
        #print("<operator>", children)
        if type(children[0])==str:
            return [' '+children[0]+' ', "operator"]
        match children[0].value:
            case '+': return ["__FUNCA_ADD_OP", "operator"]
            case '-': return ["__FUNCA_SUB_OP", "operator"]
            case '*': return ["__FUNCA_MUL_OP", "operator"]
            case '/': return ["__FUNCA_DIV_OP", "operator"]
            case '==':return ["__FUNCA_EQ_OP", "operator"]
            case '>': return ["__FUNCA_LRG_OP", "operator"]
            case "<": return ["__FUNCA_LES_OP", "operator"]
            case ">=": return ["__FUNCA_LRGE_OP", "operator"]
            case "<=": return ["__FUNCA_LESE_OP", "operator"]
            case "!=": return ["__FUNCA_NE_OP", "operator"]
            case "neg": return ["__FUNCA_NEG_OP", "operator"]
            case "#": return ["__FUNCA_LIST_OP", "operator"]
            case "&&": return ["__FUNCA_AND_OP", "operator"]
            case "||": return ["__FUNCA_OR_OP", "operator"]
            case "!": return ["__FUNCA_NOT_OP", "operator"]
        raise Exception("Unexpected operator in compile time")# unreachable
        # unreachable
    def useroperator(self, children)->list[str|Token]: # return same as expr
        return children[0]
    def pref(self, children)->list[list[str|Token]]:
        #print(children)
        token = children[0]
        if type(token) == str:
            return ['(' + token +')', 'pref']
        if token.type == "NAME":
            return [token.value, "pref"]
        if token.type == "NUMBER":
            return [token.value, "pref"]
        if token.type == "STRING":
            return [token.value, "pref"]
        raise Exception("Unexpected input")
    def guard(self, children)-> str: 
        return children[0]
    def expr(self, children)->list[str|Token]:    # This will return the list of js_code_string and toke with NAME type waiting for complete.
        left_value = "nil" if children[0][1]=="operator" else children[0][0]
        for idx in range(len(children)):
            if children[idx][1] == "operator":
                #print(left_value)
                left_value = "" + children[idx][0] + "(" +\
                             left_value + ',' + \
                             ((children[idx+1][0] if children[idx+1][1]=='pref' else ' nil ') if idx<len(children)-1 else (' nil ')) + ')'
        ans = '' + left_value + ""
        return ans
    def define(self, children)->list[str]:
        ans = ""
        function_name = children[0].value
        left_value = children[1]
        right_value = children[2]
        left_value_assign = ""
        right_value_assign = ""
        if left_value!=None:
            for i in range(len(left_value)):
                left_value_assign += f"local {left_value[i]} = __FUNCA_INDEX(__FUNCA_LEFT, {i});\n"
        if right_value!=None:
            for i in range(len(right_value)):
                right_value_assign += f"local {right_value[i]} = __FUNCA_INDEX(__FUNCA_RIGHT, {i});\n"
        #print(">>>>>>>-", children[-1])
        ans = \
            "local " + " function " + function_name + "" + "(__FUNCA_LEFT, __FUNCA_RIGHT) " + \
            left_value_assign+right_value_assign + (children[-1] if children[-1]!=None else  " ")+ "local __FUNCA_ANS = 0;" + children[-2] + "return __FUNCA_ANS end \n"
        return ans
    def comment(self, children)->list[str]:
        return [""] # Nothing todo for comment so far.
    def block(self, children):
        ans = ""
        for i in children:
            ans += i
        return ans
    def left_args(self, children)->list[str]:
        return [i.value for i in children]
    def right_args(self, children)->list[str]:
        return [i.value for i in children]
    def expr_with_guards(self, children)->str:
        ans = ""
        i = 1
        #print("<expr with guard>", children, len(children))
        if len(children)==1:
            ans += "__FUNCA_ANS=" + children[0] + ";"
            return ans
        else:
            for expr in children[::2]:
                if i<len(children):
                    guard = children[i]
                    ans += "if __FUNCA_ISTRUE(" + guard + ") then return " + expr +"; else"
                else:
                    ans +=  "  return " + expr + " end \n"
                i+=2
            return ans
        
result = MyTransformer().transform(tree)
#print(result)

def compiler(src_code:str):
    parser = Lark(funca_syntax, start="block")
    tree = parser.parse(src_code)
    lua_code = MyTransformer().transform(tree)
    with open("./runtime.lua", 'r') as f:
        runtime = f.read()
    lua_code = runtime + ' ' + lua_code + "\n\n\nmain(nil, nil)"
    return lua_code
def main(src_path:str):
    lua = LuaRuntime(unpack_returned_tuples=True)
    with open(src_path, 'r') as f:
        funca_src = f.read()
    lua_code = compiler(funca_src)
    with open("out.lua", "w") as f:
        f.write(lua_code)
    print("Lua starting....................>")
    lua.execute(lua_code)
    return

if __name__=="__main__":
    args = sys.argv
    main(args[1])
