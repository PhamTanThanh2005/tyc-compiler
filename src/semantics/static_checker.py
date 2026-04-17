"""
Static Semantic Checker for TyC Programming Language

This module implements a comprehensive static semantic checker using visitor pattern
for the TyC procedural programming language. It performs type checking,
scope management, type inference, and detects all semantic errors as
specified in the TyC language specification.
"""

from functools import reduce
from typing import (
    Dict,
    List,
    Set,
    Optional,
    Any,
    Tuple,
    NamedTuple,
    Union,
    TYPE_CHECKING,
)
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode,
    Program,
    StructDecl,
    MemberDecl,
    FuncDecl,
    Param,
    VarDecl,
    IfStmt,
    WhileStmt,
    ForStmt,
    BreakStmt,
    ContinueStmt,
    ReturnStmt,
    BlockStmt,
    SwitchStmt,
    CaseStmt,
    DefaultStmt,
    Type,
    IntType,
    FloatType,
    StringType,
    VoidType,
    StructType,
    BinaryOp,
    PrefixOp,
    PostfixOp,
    AssignExpr,
    MemberAccess,
    FuncCall,
    Identifier,
    StructLiteral,
    IntLiteral,
    FloatLiteral,
    StringLiteral,
    ExprStmt,
    Expr,
    Stmt,
    Decl,
)

# Type aliases for better type hints
TyCType = Union[IntType, FloatType, StringType, VoidType, StructType]
from .static_error import (
    StaticError,
    Redeclared,
    UndeclaredIdentifier,
    UndeclaredFunction,
    UndeclaredStruct,
    TypeCannotBeInferred,
    TypeMismatchInStatement,
    TypeMismatchInExpression,
    MustInLoop,
)

# class ASTNode(ABC): pass

# # --- Program & Declarations ---
# class Program(ASTNode): #decls:List[Decl]
# class Decl(ASTNode): pass
# class StructDecl(Decl): #name:str, members:List[MemberDecl]
# class MemberDecl(ASTNode): #member_type:Type, name:str
# class FuncDecl(Decl): #return_type:Optional[Type], name:str, params:List[Param], body:BlockStmt
# class Param(ASTNode): #param_type:Type, name:str


# # --- Types ---
# class Type(ASTNode): pass
# class IntType(Type): pass
# class FloatType(Type): pass
# class StringType(Type): pass
# class VoidType(Type): pass
# class StructType(Type): #struct_name:str

# # --- Statements ---
# class Stmt(ASTNode): pass
# class BlockStmt(Stmt): #statements:List[Stmt]
# class VarDecl(Stmt): #var_type:Optional[Type], name:str, init_value:Optional[Expr]
# class IfStmt(Stmt): #condition:Expr, then_stmt:Stmt, else_stmt:Optional[Stmt]
# class WhileStmt(Stmt): #condition:Expr, body:Stmt
# class ForStmt(Stmt): #init:Optional[Union[VarDecl, ExprStmt]], condition:Optional[Expr], update:Optional[Expr], body:Stmt
# class SwitchStmt(Stmt): #expr:Expr, cases:List[CaseStmt], default_case:Optional[DefaultStmt]
# class CaseStmt(ASTNode): #expr:Expr, statements:List[Stmt]
# class DefaultStmt(ASTNode): #statements:List[Stmt]
# class BreakStmt(Stmt): pass
# class ContinueStmt(Stmt): pass
# class ReturnStmt(Stmt): #expr:Optional[Expr]
# class ExprStmt(Stmt): #expr:Expr

# # --- Expressions ---
# class Expr(ASTNode): pass
# class BinaryOp(Expr): #left:Expr, operator:str, right:Expr
# class PrefixOp(Expr): #operator:str, operand:Expr
# class PostfixOp(Expr): #operator:str, operand:Expr
# class AssignExpr(Expr): #lhs:Expr, rhs:Expr
# class MemberAccess(Expr): #obj:Expr, member:str
# class FuncCall(Expr): #name:str, args:List[Expr]
# class Identifier(Expr): #name:str
# class StructLiteral(Expr): #values:List[Expr]

# # --- Literals ---
# class Literal(Expr): #value:Any
# class IntLiteral(Literal): #value:int
# class FloatLiteral(Literal): #value:float
# class StringLiteral(Literal): #value:str
class AutoType(Type):
    def accept(self, visitor, param):
        pass

class SymbolTable:
    def __init__(self, name, mtype, params=None, is_defined=False, is_void=False, node=None):
        self.name = name
        self.mtype = mtype
        self.params = params if params is not None else []
        self.is_defined = is_defined
        self.is_void = is_void
        self.node = node

    def __str__(self):
        if self.params is not None:
            return "Symbol("+self.name+","+str(self.mtype)+","+str(self.params)+","+str(self.is_defined)+")"
        else:
            return "Symbol("+self.name+","+str(self.mtype)+")"
class Utils:
    @staticmethod
    def infer_type(env, name, mtype, for_function=False):
        for symbol_list in env:
            for symbol in symbol_list:
                if symbol.name == name:       
                    if type(symbol.mtype) is AutoType:
                        symbol.mtype = mtype
                    return symbol.mtype

class StaticChecker(ASTVisitor):
    def __init__(self):
        self.global_env = [
            SymbolTable("printInt", IntType(), [SymbolTable("value", IntType())], is_defined=True),
            SymbolTable("printFloat", VoidType(), [SymbolTable("value", FloatType())], is_defined=True),
            SymbolTable("printString", VoidType(), [SymbolTable("value", StringType())], is_defined=True),
            SymbolTable("readInt", IntType(), [], is_defined=True),
            SymbolTable("readFloat", FloatType(), [], is_defined=True),
            SymbolTable("readString", StringType(), [], is_defined=True),
        ]

    def is_constant_integer_expression(self, expr_node):
        """Kiểm tra xem một AST Node có phải là biểu thức hằng số nguyên hợp lệ cho nhãn case không"""
        if isinstance(expr_node, IntLiteral):
            return True

        if isinstance(expr_node, PrefixOp) and expr_node.operator in ["+", "-"]:
            return self.is_constant_integer_expression(expr_node.operand)

        if isinstance(expr_node, BinaryOp) and expr_node.operator in ["+", "-", "*", "/", "%"]:
            return self.is_constant_integer_expression(expr_node.left) and self.is_constant_integer_expression(expr_node.right)
            
        return False
    
    def get_struct_def(self, struct_name: str, o : Any):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == struct_name and isinstance(symbol.mtype, StructType):
                    return symbol
        return None
    

    def check_program(self, node: "Program"):
        self.visit_program(node, None)

    #decls:List[Decl]
    def visit_program(self, node: "Program", o: Any = None):
        o = [self.global_env]
        for decl in node.decls:
            o = self.visit(decl, o)

        for symbol in o[0]:
            if type(symbol.mtype) is AutoType and symbol.name not in ["printInt", "readInt", "printFloat", "printString", "readFloat", "readString"]:
                raise TypeCannotBeInferred(node)

    #name:str, members:List[MemberDecl]
    def visit_struct_decl(self, node: "StructDecl", o: Any = None):
        if any(sym.name == node.name and isinstance(sym.mtype, StructType) for sym in o[0]):
            raise Redeclared("Struct", node.name)

        # Thân struct
        env = [[]] + o

        for member in node.members:
            env = self.visit(member, env)

        member_symbols = env[0][::-1]

        return [[SymbolTable(node.name, StructType(node.name), params=member_symbols)] + o[0]] + o[1:]

    #member_type:Type, name:str
    def visit_member_decl(self, node: "MemberDecl", o: Any = None):
        if any(sym.name == node.name for sym in o[0]):
            raise Redeclared("Member", node.name)
        
        if isinstance(node.member_type, StructType):
            found = False
            for symbol_list in o:
                for symbol in symbol_list:
                    if isinstance(symbol.mtype, StructType) and  symbol.name == node.member_type.struct_name:
                        found = True
                        break
                if found: break
            if not found:
                raise UndeclaredStruct(node.member_type.struct_name)
        
        return [[SymbolTable(node.name, node.member_type)] + o[0]] + o[1:]

    #return_type:Optional[Type], name:str, params:List[Param], body:BlockStmt
    def visit_func_decl(self, node: "FuncDecl", o: Any = None):
        if any(sym.name == node.name and not isinstance(sym.mtype, StructType) for sym in o[0]):
            raise Redeclared("Function", node.name)
        
        # Thân hàm
        env = [[]] + o
        param_symbols = []

        for param in node.params:
            env = self.visit(param, env)

        param_symbols = env[0][::-1]

        return_type = node.return_type if node.return_type else AutoType()
        func_symbol = SymbolTable(node.name, return_type, params=param_symbols)
        
        o = [[func_symbol] + o[0]] + o[1:]
        env = [[SymbolTable("FunctionContext", func_symbol)] + param_symbols] + o

        self.visit(node.body, env)
    
        # return [[SymbolTable(node.name, return_type, params=param_symbols)] + o[0]] +o[1:]
        # for stmt in node.body.statements:
        #     if isinstance(stmt, (VarDecl, ForStmt)):
        #         env = self.visit(stmt, env)
        #     else:
        #         self.visit(stmt, env)
        if type(func_symbol.mtype) is AutoType:
            func_symbol.mtype = VoidType()
        
        return o

    #param_type:Type, name:str
    def visit_param(self, node: "Param", o: Any = None):
        if any(sym.name == node.name for sym in o[0]):
            raise Redeclared("Parameter", node.name)
        
        ## Check lỗi undeclared
        if isinstance(node.param_type, StructType):
            struct_name = node.param_type.struct_name
            found = False
            for symbol_list in o:
                for symbol in symbol_list:
                    if  symbol.name == struct_name and isinstance(symbol.mtype, StructType):
                        found = True
                        break
                if found: break
            
            if not found: raise UndeclaredStruct(struct_name)

        return [[SymbolTable(node.name, node.param_type)] + o[0]] + o[1:]


    # ====== Type system  =======
    def visit_int_type(self, node: "IntType", o: Any = None):
        pass

    def visit_float_type(self, node: "FloatType", o: Any = None):
        pass

    def visit_string_type(self, node: "StringType", o: Any = None):
        pass

    def visit_void_type(self, node: "VoidType", o: Any = None):
        pass

    #struct_name:str
    def visit_struct_type(self, node: "StructType", o: Any = None):
        return node

    # ===== Statements =====
    # def visit_assign_stmt(self, node: "AssignStmt", o: Any = None):
    #     pass

    #statements:List[Stmt]
    def visit_block_stmt(self, node: "BlockStmt", o: Any = None):
        block_env = [[]] + o

        for stmt in node.statements:
            if isinstance(stmt, (VarDecl, ForStmt)):
                block_env = self.visit(stmt, block_env)
            else:
                self.visit(stmt, block_env)

        # Kiểm tra sau khi các biến có được sử dụng hay không
        for symbol in block_env[0]:
            if type(symbol.mtype) is AutoType and symbol.name not in ["Context", "FunctionContext"]:
                raise TypeCannotBeInferred(node)

    #var_type:Optional[Type], name:str, init_value:Optional[Expr]
    def visit_var_decl(self, node: "VarDecl", o: Any = None):
        if any(sym.name == node.name for sym in o[0]):
            raise Redeclared("Variable", node.name)
        
        func_symbol = None
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == "FunctionContext":
                    func_symbol = symbol.mtype
                    break
            if func_symbol: break
        
        if func_symbol:
            for param in func_symbol.params:
                if param.name == node.name:
                    raise Redeclared("Variable", node.name)
        
        var_type = node.var_type if node.var_type else AutoType()

        if type(node.var_type) is StructType:
            struct_symbol = None
            for symbol_list in o:
                for symbol in symbol_list:
                    if symbol.name == node.var_type.struct_name and isinstance(symbol.mtype, StructType):
                        struct_symbol = symbol
                        break
                if struct_symbol: break
            if not struct_symbol:
                raise UndeclaredStruct(node.var_type.struct_name)
            
            var_type = struct_symbol.mtype

        if node.init_value:
            init_type = self.visit(node.init_value, o)

            # if type(var_type) is AutoType:
            #     if type(init_type) is AutoType:
            #         raise TypeCannotBeInferred(node)
            #     var_type = init_type

            if isinstance(init_type, list):
                if type(var_type) is AutoType:
                    raise TypeCannotBeInferred(node) # auto p = {1, 2}
                
                if not isinstance(var_type, StructType):
                    raise TypeMismatchInStatement(node) # int x = {1, 2}
                
                struct_def = self.get_struct_def(var_type.struct_name, o)

                if len(init_type) != len(struct_def.params):
                    raise TypeMismatchInExpression(node.init_value)
                
                for i in range(len(init_type)):
                    if type(init_type[i]) is AutoType:
                        if isinstance(node.init_value.values[i], Identifier):
                            expected_type = struct_def.params[i].mtype
                            Utils.infer_type(o, node.init_value.values[i].name, expected_type)
                            init_type[i] = expected_type

                    if type(init_type[i]) is not type(struct_def.params[i].mtype):
                        raise TypeMismatchInExpression(node.init_value)
                
                init_type = var_type
                    
            else:
                # if type(var_type) is not type(init_type) and not(type(init_type) is AutoType):
                #     raise TypeMismatchInStatement(node)

                # if type(init_type) is AutoType and isinstance(node.init_value, Identifier):
                #     Utils.infer_type(o, node.init_value.name, var_type)
                if type(var_type) is AutoType and type(init_type) is AutoType:
                    raise TypeCannotBeInferred(node)
                
                if type(var_type) is AutoType:
                    var_type = init_type
                
                if type(init_type) is AutoType:
                    if isinstance(node.init_value, Identifier):
                        Utils.infer_type(o, node.init_value.name, var_type)
                        init_type = var_type
                    else:
                        raise TypeCannotBeInferred(node)

                if type(var_type) is not type(init_type):
                    raise TypeMismatchInStatement(node)
                
                if isinstance(var_type, StructType) and isinstance(init_type, StructType):
                    if var_type.struct_name != init_type.struct_name:
                        raise TypeMismatchInStatement(node)

        return [[SymbolTable(node.name, var_type, node=node)] + o[0]] + o[1:]

    #condition:Expr, then_stmt:Stmt, else_stmt:Optional[Stmt]
    def visit_if_stmt(self, node: "IfStmt", o: Any = None):
        cond_type = self.visit(node.condition, o)

        # --------------------------------------------------------
        if type(cond_type) is AutoType:
            if isinstance(node.condition, Identifier):
                Utils.infer_type(o, node.condition.name, IntType())
            cond_type = IntType()
        # --------------------------------------------------------

        if not isinstance(cond_type, IntType):
            raise TypeMismatchInStatement(node)   

        self.visit(node.then_stmt, o)

        if node.else_stmt:
            self.visit(node.else_stmt, o)            

    #condition:Expr, body:Stmt
    def visit_while_stmt(self, node: "WhileStmt", o: Any = None):
        cond_type = self.visit(node.condition, o)

        # --------------------------------------------------------
        if type(cond_type) is AutoType:
            if isinstance(node.condition, Identifier):
                Utils.infer_type(o, node.condition.name, IntType())
            cond_type = IntType()
        # --------------------------------------------------------

        if not isinstance(cond_type, IntType):
            raise TypeMismatchInStatement(node)
        
        loop_env = [[SymbolTable("Context", node)]] + o
        
        self.visit(node.body, loop_env)

    # init:Optional[Union[VarDecl, ExprStmt]] : # VarDecl, ExprStmt, or None
    # condition:Optional[Expr]
    # update:Optional[Expr]  # Expr or None (PrefixOp, PostfixOp, or AssignExpr)
    # body:Stmt
    def visit_for_stmt(self, node: "ForStmt", o: Any = None):

        if node.init:
            if isinstance(node.init, VarDecl):
                o = self.visit(node.init, o)
            elif isinstance(node.init, ExprStmt):
                self.visit(node.init, o)
            else:
                raise TypeMismatchInStatement(node)

        if node.condition:
            cond_type = self.visit(node.condition, o)
            if type(cond_type) is AutoType:
                if isinstance(node.condition, Identifier):
                    Utils.infer_type(o, node.condition.name, IntType())
                cond_type = IntType()

            if not isinstance(cond_type, IntType):
                raise TypeMismatchInStatement(node)
        
        if node.update:
            if isinstance(node.update, (PrefixOp, PostfixOp, AssignExpr)):
                self.visit(node.update, o)
            else:
                raise TypeMismatchInStatement(node)
        
        loop_env = [[SymbolTable("Context", node)]] + o

        self.visit(node.body, loop_env)

        return o
        
    #expr:Expr, cases:List[CaseStmt], default_case:Optional[DefaultStmt]
    def visit_switch_stmt(self, node: "SwitchStmt", o: Any = None):
        exp_type = self.visit(node.expr, o)

        if type(exp_type) is AutoType:
            if isinstance(node.expr, Identifier):
                Utils.infer_type(o, node.expr.name, IntType())
            exp_type = IntType()

        if not isinstance(exp_type, IntType):
            raise TypeMismatchInStatement(node)
        
        switch_env = [[SymbolTable("Context", node)]] + o
        
        for case in node.cases:
            self.visit(case, switch_env)

        if node.default_case:
            self.visit(node.default_case, switch_env)

    #expr:Expr, statements:List[Stmt]
    def visit_case_stmt(self, node: "CaseStmt", o: Any = None):
        case_type = self.visit(node.expr, o)

        if type(case_type) is AutoType:
            if isinstance(node.expr, Identifier):
                Utils.infer_type(o, node.expr.name, IntType())
            case_type = IntType()

        if not isinstance(case_type, IntType):
            raise TypeMismatchInStatement(node)
    
        if not self.is_constant_integer_expression(node.expr):
            raise TypeMismatchInStatement(node)
        
        case_env = [[]] + o
        for stmt in node.statements:
            if isinstance(stmt, (VarDecl, ForStmt)):
                case_env = self.visit(stmt, case_env)
            else:
                self.visit(stmt, case_env)

    #statements:List[Stmt]
    def visit_default_stmt(self, node: "DefaultStmt", o: Any = None):
        def_env = [[]] + o

        for stmt in node.statements:
            if isinstance(stmt, (VarDecl, ForStmt)):
                def_env = self.visit(stmt, def_env)
            else:
                self.visit(stmt, def_env)

    def visit_break_stmt(self, node: "BreakStmt", o: Any = None):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == "Context" and isinstance(symbol.mtype, (WhileStmt, ForStmt, SwitchStmt)):
                    return
        raise MustInLoop(node)

    def visit_continue_stmt(self, node: "ContinueStmt", o: Any = None):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == "Context" and isinstance(symbol.mtype, (WhileStmt, ForStmt)):
                    return
        
        raise MustInLoop(node)
    
    #expr:Optional[Expr]
    def visit_return_stmt(self, node: "ReturnStmt", o: Any = None):
        
        if node.expr:
            return_type = self.visit(node.expr, o)
        else:
            return_type = VoidType()

        func_symbol = None
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == "FunctionContext":
                    func_symbol = symbol.mtype
                    break
            if func_symbol: break
        
        if not func_symbol: return

        decl_type = func_symbol.mtype

        if type(decl_type) is AutoType and type(return_type) is AutoType:
            raise TypeCannotBeInferred(node)
        
        if type(decl_type) is AutoType:
            func_symbol.mtype = return_type
            decl_type = return_type

        elif type(return_type) is AutoType:
            if isinstance(node.expr, Identifier):
                Utils.infer_type(o, node.expr.name, decl_type)
            return_type = decl_type
        
        if type(decl_type) is type(return_type):
            return
        
        raise TypeMismatchInStatement(node)

    #expr:Expr
    def visit_expr_stmt(self, node: "ExprStmt", o: Any = None):
        # self.visit(node.expr, o)
        try:
            self.visit(node.expr, o)
        except TypeMismatchInExpression as e:
            if str(e).startswith("TypeMismatchInExpression(AssignExpr"):
                raise TypeMismatchInStatement(node)
            else:
                raise e

    # ===== Expressions =====
    #left:Expr, operator:str, right:Expr : EXP -> return type
    def visit_binary_op(self, node: "BinaryOp", o: Any = None):
        left_type = self.visit(node.left, o)
        right_type = self.visit(node.right, o)

        if node.operator in ["+", "-", "*", "/"]:
            if type(left_type) is AutoType and type(right_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            if type(left_type) is AutoType:
                if type(right_type) not in [IntType, FloatType]:
                    raise TypeCannotBeInferred(node)
                
                if isinstance(node.left, Identifier):
                    Utils.infer_type(o, node.left.name, right_type)
                    left_type = right_type

            if type(right_type) is AutoType:
                if type(left_type) not in [IntType, FloatType]:
                    raise TypeCannotBeInferred(node)
                
                if isinstance(node.right, Identifier):
                    Utils.infer_type(o, node.right.name, left_type)
                    right_type = left_type

            if type(left_type) is AutoType or type(right_type) is AutoType:
                return AutoType()

            if type(left_type) is type(right_type) and type(left_type) is IntType:
                return left_type
            if type(left_type) is FloatType or type(right_type) is FloatType:
                return FloatType()
            raise TypeMismatchInExpression(node)
            
        if node.operator in ['%', '&&', '||']:
            if type(left_type) is AutoType and type(node.left) is Identifier:
                Utils.infer_type(o, node.left.name, IntType())
                left_type = IntType()
            if type(right_type) is AutoType and type(node.right) is Identifier:
                Utils.infer_type(o, node.right.name, IntType())
                right_type = IntType()
                
            if type(left_type) is IntType and type(right_type) is IntType:
                return IntType()
            raise TypeMismatchInExpression(node)
        
        if node.operator in ["==", "!=", "<", "<=", ">", ">="]:
            if type(left_type) is AutoType and type(right_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            if type(left_type) is AutoType:
                if isinstance(node.left, Identifier):
                    Utils.infer_type(o, node.left.name, right_type)
                return IntType()
            if type(right_type) is AutoType:
                if isinstance(node.right, Identifier):
                    Utils.infer_type(o, node.right.name, left_type)
                return IntType()
            if type(left_type) is type(right_type) and isinstance(left_type, (IntType, FloatType)):
                return IntType()
            raise TypeMismatchInExpression(node)
        

    #operator:str, operand:Expr  : EXP -> return type
    def visit_prefix_op(self, node: "PrefixOp", o: Any = None):
        operand_type = self.visit(node.operand, o)

        if node.operator in ["+", "-"]:
            if type(operand_type) is AutoType:
                raise TypeCannotBeInferred(node)
            if type(operand_type) in [IntType, FloatType]:
                return operand_type
            raise TypeMismatchInExpression(node)
        
        if node.operator in ["++", "--"]:
            if not isinstance(node.operand, (Identifier, MemberAccess)):
                raise TypeMismatchInExpression(node)
            if type(operand_type) is AutoType:
                if isinstance(node.operand, Identifier):
                    Utils.infer_type(o, node.operand.name, IntType())
                return IntType()
            if type(operand_type) is IntType:
                return operand_type
            raise TypeMismatchInExpression(node)
        
        if node.operator == "!":
            if type(operand_type) is AutoType:
                if isinstance(node.operand, Identifier):
                    Utils.infer_type(o, node.operand.name, IntType())
                return IntType()
            if isinstance(operand_type, IntType):
                return operand_type
            raise TypeMismatchInExpression(node)

    #operator:str, operand:Expr  : EXP -> return type
    def visit_postfix_op(self, node: "PostfixOp", o: Any = None):
        operand_type = self.visit(node.operand, o)

        if node.operator in ["++", "--"]:
            if not isinstance(node.operand, (Identifier, MemberAccess)):
                raise TypeMismatchInExpression(node)
            if type(operand_type) is AutoType:
                if isinstance(node.operand, Identifier):
                    Utils.infer_type(o, node.operand.name, IntType())
                return IntType()
            if isinstance(operand_type, IntType):
                return operand_type
            raise TypeMismatchInExpression(node)

    #lhs:Expr, rhs:Expr : EXP -> return type
    def visit_assign_expr(self, node: "AssignExpr", o: Any = None):
        if not isinstance(node.lhs, (Identifier, MemberAccess)):
            raise TypeMismatchInExpression(node)
        
        ltype = self.visit(node.lhs, o)
        rtype = self.visit(node.rhs, o)

        ########################################
        if isinstance(rtype, list):
            if not isinstance(ltype, StructType):
                raise TypeMismatchInExpression(node)
            
            struct_def = self.get_struct_def(ltype.struct_name, o)

            if len(rtype) != len(struct_def.params):
                raise TypeMismatchInExpression(node.rhs)
            
            for i in range(len(rtype)):
                if type(rtype[i]) is AutoType:
                    if isinstance(node.init_value.values[i], Identifier):
                        expected_type = struct_def.params[i].mtype
                        Utils.infer_type(o, node.init_value.values[i].name, expected_type)
                        rtype[i] = expected_type

                if type(rtype[i]) is not type(struct_def.params[i].mtype):
                    raise TypeMismatchInExpression(node.rhs)
                
            rtype = ltype
        ########################################

        if type(ltype) is AutoType and type(rtype) is AutoType:
            raise TypeCannotBeInferred(node)
        if type(ltype) is AutoType:
            if isinstance(node.lhs, Identifier):
                Utils.infer_type(o, node.lhs.name, rtype)
                ltype = rtype

        if type(rtype) is AutoType:
            if isinstance(node.rhs, Identifier):
                Utils.infer_type(o, node.rhs.name, ltype)
                rtype = ltype

        if type(ltype) is AutoType or type(rtype) is AutoType:
            return AutoType()
        
        if type(ltype) is type(rtype):
            if isinstance(ltype, StructType):
                if ltype.struct_name != rtype.struct_name:
                    raise TypeMismatchInExpression(node)
            return ltype
        # if isinstance(ltype, FloatType) and isinstance(rtype, IntType):
        #     return FloatType()
        raise TypeMismatchInExpression(node)
    
    #obj:Expr, member:str  : EXP -> return type
    def visit_member_access(self, node: "MemberAccess", o: Any = None):
        obj_type = self.visit(node.obj, o)

        if type(obj_type) is AutoType:
            raise TypeCannotBeInferred(node)
        
        if not isinstance(obj_type, StructType):
            raise TypeMismatchInExpression(node)
        
        struct_name = obj_type.struct_name
        struct_symbol = None

        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == struct_name and isinstance(symbol.mtype, StructType):
                    struct_symbol = symbol
                    break
            if struct_symbol: break

        if struct_symbol:
            for mem_symbol in struct_symbol.params:
                if mem_symbol.name == node.member:
                    return mem_symbol.mtype
            
        raise TypeMismatchInExpression(node)

    #name:str, args:List[Expr]  : EXP -> return type
    def visit_func_call(self, node: "FuncCall", o: Any = None):
        func_symbol = None

        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == node.name and not isinstance(symbol.mtype, StructType):
                        func_symbol = symbol
                        break
            if func_symbol: break

        if not func_symbol: 
            raise UndeclaredFunction(node.name)
        
        if len(func_symbol.params) != len(node.args):
            raise TypeMismatchInExpression(node)
        
        for i in range(len(node.args)):
            arg_type = self.visit(node.args[i], o)
            param_type = func_symbol.params[i].mtype

            # ----------------------------------------------------------------
            if isinstance(arg_type, list):
                if not isinstance(param_type, StructType):
                    raise TypeMismatchInExpression(node)
                
                struct_def = self.get_struct_def(param_type.struct_name, o)
                
                if len(arg_type) != len(struct_def.params):
                    raise TypeMismatchInExpression(node.args[i]) # Ném lỗi ngay tại StructLiteral
                    
                for j in range(len(arg_type)):
                    if type(arg_type[j]) is AutoType:
                        if isinstance(node.init_value.values[j], Identifier):
                            expected_type = struct_def.params[j].mtype
                            Utils.infer_type(o, node.init_value.values[j].name, expected_type)
                            arg_type[j] = expected_type

                    if type(arg_type[j]) is not type(struct_def.params[j].mtype):
                        raise TypeMismatchInExpression(node.args[i]) # Ném lỗi ngay tại StructLiteral

                arg_type = param_type
            # ----------------------------------------------------------------

            if type(arg_type) is AutoType:
                if isinstance(node.args[i], Identifier):
                    Utils.infer_type(o, node.args[i].name, param_type)
                arg_type = param_type

            if type(arg_type) is not type(param_type):
                raise TypeMismatchInExpression(node)
            
        return func_symbol.mtype

    #name:str : EXP -> return type
    def visit_identifier(self, node: "Identifier", o: Any = None):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == node.name:
                    return symbol.mtype
        raise UndeclaredIdentifier(node.name)
            
    #values:List[Expr] : EXP -> return type
    def visit_struct_literal(self, node: "StructLiteral", o: Any = None):
        fields = []
        for value in node.values:
            t = self.visit(value, o)
            fields.append(t)
        return fields

    # ===== Literals =====
    def visit_int_literal(self, node: "IntLiteral", o: Any = None):
        return IntType()

    def visit_float_literal(self, node: "FloatLiteral", o: Any = None):
        return FloatType()

    def visit_string_literal(self, node: "StringLiteral", o: Any = None):
        return StringType()
