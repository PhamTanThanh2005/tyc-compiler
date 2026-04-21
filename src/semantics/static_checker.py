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

    def is_constant_integer_expression(self, expr_node, o=None):
        """Kiểm tra cấu trúc AST có CHÍNH XÁC là biểu thức hằng số nguyên lúc compile time hay không"""
        if isinstance(expr_node, IntLiteral):
            return True
    
        if isinstance(expr_node, PrefixOp) and expr_node.operator in ["+", "-", "!"]:
            return self.is_constant_integer_expression(expr_node.operand, o)
        
        binary_ops = [
            "+", "-", "*", "/", "%",
            "==", "!=", "<", "<=", ">", ">=",
            "&&", "||"
        ]
        if isinstance(expr_node, BinaryOp) and expr_node.operator in binary_ops:
            return (self.is_constant_integer_expression(expr_node.left, o) and 
                    self.is_constant_integer_expression(expr_node.right, o))
                
        return False
    
    def get_struct_def(self, struct_name: str, o : Any):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == struct_name and isinstance(getattr(symbol, "node", None), StructDecl):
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
            
        # has_valid_main = False
        # for symbol in o[0]:
        #     if symbol.name == "main" and isinstance(getattr(symbol, "node", None), FuncDecl):
        #         if len(symbol.params) == 0 and isinstance(symbol.mtype, VoidType):
        #             has_valid_main = True
        #             break
            
        # if not has_valid_main:
        #     raise UndeclaredFunction("main")

    #name:str, members:List[MemberDecl]
    def visit_struct_decl(self, node: "StructDecl", o: Any = None):
        if any(sym.name == node.name and isinstance(sym.mtype, StructType) for sym in o[0]):
            raise Redeclared("Struct", node.name)

        # Thân struct
        env = [[]] + o

        for member in node.members:
            env = self.visit(member, env)

        member_symbols = env[0][::-1]

        return [[SymbolTable(node.name, StructType(node.name), params=member_symbols, node=node)] + o[0]] + o[1:]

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
        if isinstance(node.return_type, StructType):
            struct_exists = False
            for symbol_list in o:
                for sym in symbol_list:
                    if sym.name == node.return_type.struct_name and isinstance(getattr(sym, "node", None), StructDecl):
                        struct_exists = True
                        break
                if struct_exists: break
            
            if not struct_exists:
                raise UndeclaredStruct(node.return_type.struct_name)
            
        built_ins = ["readInt", "readFloat", "readString", "printInt", "printFloat", "printString"]

        if any(sym.name == node.name and (isinstance(getattr(sym, "node", None), FuncDecl) or sym.name in built_ins) for sym in o[0]):
            raise Redeclared("Function", node.name)
        
        # Thân hàm
        env = [[]] + o
        param_symbols = []

        for param in node.params:
            env = self.visit(param, env)

        param_symbols = env[0][::-1]

        return_type = node.return_type if node.return_type else AutoType()
        func_symbol = SymbolTable(node.name, return_type, params=param_symbols, node=node)
        
        o = [[func_symbol] + o[0]] + o[1:]
        env = [[SymbolTable("FunctionContext", func_symbol)] + param_symbols] + o

        self.visit(node.body, env)
    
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

            # if isinstance(node.init_value, StructLiteral):
            #     raise TypeCannotBeInferred(node)

            # if isinstance(init_type, VoidType):
            #     raise TypeCannotBeInferred(node)

            if isinstance(init_type, list):
                if type(var_type) is AutoType:
                    raise TypeCannotBeInferred(node)
                if not isinstance(var_type, StructType):
                    raise TypeMismatchInStatement(node)

                # Gọi helper đệ quy
                self.validate_struct_literal(init_type, var_type, o, node.init_value)
                init_type = var_type
                                
            else:
                if type(var_type) is AutoType and type(init_type) is AutoType:
                    raise TypeCannotBeInferred(node)
                
                if type(var_type) is AutoType:
                    var_type = init_type
                else:
                    if type(init_type) is AutoType:
                        if not isinstance(node.init_value, Identifier):
                            raise TypeCannotBeInferred(node.init_value)
                        
                        # -------------------------------------------------
                        Utils.infer_type(o, node.init_value.name, var_type)
                        init_type = var_type
                        # -------------------------------------------------

                if type(var_type) is not type(init_type) or isinstance(var_type, VoidType):
                    raise TypeMismatchInStatement(node)
                
                if isinstance(var_type, StructType) and isinstance(init_type, StructType):
                    if var_type.struct_name != init_type.struct_name:
                        raise TypeMismatchInStatement(node)

        if isinstance(var_type, VoidType):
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
            elif isinstance(node.condition, FuncCall):
                Utils.infer_type(o, node.condition.name, IntType()) # Infer cho hàm
                cond_type = IntType()
            else:
                raise TypeCannotBeInferred(node)
        # --------------------------------------------------------

        if not isinstance(cond_type, IntType):
            raise TypeMismatchInStatement(node)  

        self.visit(node.then_stmt, [[]] + o)

        if node.else_stmt:
            self.visit(node.else_stmt, [[]] + o)          

    #condition:Expr, body:Stmt
    def visit_while_stmt(self, node: "WhileStmt", o: Any = None):
        cond_type = self.visit(node.condition, o)

        # --------------------------------------------------------
        if type(cond_type) is AutoType:
            if isinstance(node.condition, Identifier):
                Utils.infer_type(o, node.condition.name, IntType())
                cond_type = IntType()
            elif isinstance(node.condition, FuncCall):
                Utils.infer_type(o, node.condition.name, IntType()) # Infer cho hàm
                cond_type = IntType()
            else:
                raise TypeCannotBeInferred(node)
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
                elif isinstance(node.condition, FuncCall):
                    Utils.infer_type(o, node.condition.name, IntType()) # Infer cho hàm
                    cond_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)

            if not isinstance(cond_type, IntType):
                raise TypeMismatchInStatement(node)
        
        if node.update:
            if isinstance(node.update, (PrefixOp, PostfixOp, AssignExpr)):
                try:
                    self.visit(node.update, o)
                except TypeMismatchInExpression as e:
                    if isinstance(node.update, AssignExpr) and getattr(e, "mismatch_node", None) is node.update:
                        raise TypeMismatchInStatement(node)
                    raise e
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
            elif isinstance(node.expr, FuncCall):
                Utils.infer_type(o, node.expr.name, IntType()) # Infer cho hàm
                exp_type = IntType()
            else:
                raise TypeCannotBeInferred(node)

        if not isinstance(exp_type, IntType):
            raise TypeMismatchInStatement(node)
        
        switch_env = [[SymbolTable("Context", node)]] + o
        
        for case in node.cases:
            try:
                self.visit(case.expr, o)
            except (TypeCannotBeInferred, TypeMismatchInExpression):
                pass
            if not self.is_constant_integer_expression(case.expr, o):
                raise TypeMismatchInStatement(node)
            
        for case in node.cases:
            switch_env = self.visit(case, switch_env)

        if node.default_case:
            self.visit(node.default_case, switch_env)

        for symbol in switch_env[0]:
            if type(symbol.mtype) is AutoType and symbol.name not in ["Context", "FunctionContext"]:
                raise TypeCannotBeInferred(node)



    #expr:Expr, statements:List[Stmt]
    def visit_case_stmt(self, node: "CaseStmt", o: Any = None):
        case_type = self.visit(node.expr, o)

        # if type(case_type) is AutoType:
        #     raise TypeCannotBeInferred(node)

        if not isinstance(case_type, IntType):
            raise TypeMismatchInStatement(node)
    
        # if not self.is_constant_integer_expression(node.expr, o):
        #     raise TypeMismatchInStatement(o if isinstance(o, SwitchStmt) else node)
        
        # case_env = [[]] + o
        # for stmt in node.statements:
        #     if isinstance(stmt, (VarDecl, ForStmt)):
        #         case_env = self.visit(stmt, case_env)
        #     else:
        #         self.visit(stmt, case_env)

        for stmt in node.statements:
            if isinstance(stmt, (VarDecl, ForStmt)):
                o = self.visit(stmt, o)
            else:
                self.visit(stmt, o)
            
        return o

    #statements:List[Stmt]
    def visit_default_stmt(self, node: "DefaultStmt", o: Any = None):
        # def_env = [[]] + o

        # for stmt in node.statements:
        #     if isinstance(stmt, (VarDecl, ForStmt)):
        #         def_env = self.visit(stmt, def_env)
        #     else:
        #         self.visit(stmt, def_env)
        for stmt in node.statements:
            if isinstance(stmt, (VarDecl, ForStmt)):
                o = self.visit(stmt, o)
            else:
                self.visit(stmt, o)
        return o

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

        if isinstance(return_type, list):
            if type(decl_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            if not isinstance(decl_type, StructType):
                raise TypeMismatchInStatement(node)
            
            struct_def = self.get_struct_def(decl_type.struct_name, o)
            if len(return_type) != len(struct_def.params):
                raise TypeMismatchInExpression(node.expr)
            
            for i in range(len(return_type)):
                if type(return_type[i]) is AutoType:
                    if isinstance(node.expr.values[i], Identifier):
                        expected_member_type = struct_def.params[i].mtype
                        Utils.infer_type(o, node.expr.values[i].name, expected_member_type)
                        return_type[i] = expected_member_type

                if type(return_type[i]) is not type(struct_def.params[i].mtype):
                    raise TypeMismatchInExpression(node.expr)
            
            return_type = decl_type

        if type(decl_type) is AutoType:
            if type(return_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            func_symbol.mtype = return_type
            decl_type = return_type
            
        elif type(return_type) is AutoType:
            raise TypeCannotBeInferred(node)
        
        if type(decl_type) is not type(return_type):
             raise TypeMismatchInStatement(node)

        if isinstance(decl_type, StructType):
            if decl_type.struct_name != return_type.struct_name:
                raise TypeMismatchInStatement(node)
    
    #expr:Expr
    def visit_expr_stmt(self, node: "ExprStmt", o: Any = None):
        try:
            self.visit(node.expr, o)
        except TypeMismatchInExpression as e:
            if isinstance(node.expr, AssignExpr) and getattr(e, "mismatch_node", None) is node.expr:
                raise TypeMismatchInStatement(node)
            raise e

    # ===== Expressions =====
    #left:Expr, operator:str, right:Expr : EXP -> return type
    def visit_binary_op(self, node: "BinaryOp", o: Any = None):
        left_type = self.visit(node.left, o)
        right_type = self.visit(node.right, o)

        if isinstance(node.left, StructLiteral) or isinstance(node.right, StructLiteral):
            raise TypeMismatchInExpression(node)


        if node.operator in ["+", "-", "*", "/"]:
            if type(left_type) is AutoType and type(right_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            if type(left_type) is AutoType:
                # CHỈ suy diễn nếu vế kia là IntLiteral!
                if isinstance(node.right, IntLiteral):
                    if isinstance(node.left, Identifier):
                        Utils.infer_type(o, node.left.name, IntType())
                        left_type = IntType()
                    else:
                        raise TypeCannotBeInferred(node)
                else:
                    raise TypeCannotBeInferred(node)

            if type(right_type) is AutoType:
                # CHỈ suy diễn nếu vế kia là IntLiteral!
                if isinstance(node.left, IntLiteral):
                    if isinstance(node.right, Identifier):
                        Utils.infer_type(o, node.right.name, IntType())
                        right_type = IntType()
                    else:
                        raise TypeCannotBeInferred(node)
                else:
                    raise TypeCannotBeInferred(node)

            if type(left_type) is AutoType or type(right_type) is AutoType:
                return AutoType()

            if type(left_type) is type(right_type) and isinstance(left_type, IntType):
                return IntType()
            if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
                return FloatType()
            raise TypeMismatchInExpression(node)
            
        if node.operator in ['%', '&&', '||']:
            if type(left_type) is AutoType:
                if isinstance(node.left, Identifier):
                    Utils.infer_type(o, node.left.name, IntType())
                    left_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)
            if type(right_type) is AutoType:
                if isinstance(node.right, Identifier):
                    Utils.infer_type(o, node.right.name, IntType())
                    right_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)
                
            if isinstance(left_type, IntType) and isinstance(right_type, IntType):
                return IntType()
            raise TypeMismatchInExpression(node)
        
        if node.operator in ["==", "!=", "<", "<=", ">", ">="]:
            if type(left_type) is AutoType or type(right_type) is AutoType:
                raise TypeCannotBeInferred(node)
            
            if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
                return IntType()
                
            raise TypeMismatchInExpression(node)
        

    #operator:str, operand:Expr  : EXP -> return type
    def visit_prefix_op(self, node: "PrefixOp", o: Any = None):
        operand_type = self.visit(node.operand, o)

        if isinstance(node.operand, StructLiteral):
            raise TypeMismatchInExpression(node)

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
                    operand_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)
            
            if type(operand_type) is IntType:
                return operand_type
            raise TypeMismatchInExpression(node)
        
        if node.operator == "!":
            if type(operand_type) is AutoType:
                if isinstance(node.operand, Identifier):
                    Utils.infer_type(o, node.operand.name, IntType())
                    operand_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)
            
            if isinstance(operand_type, IntType):
                return operand_type
            raise TypeMismatchInExpression(node)

    #operator:str, operand:Expr  : EXP -> return type
    def visit_postfix_op(self, node: "PostfixOp", o: Any = None):
        operand_type = self.visit(node.operand, o)

        if isinstance(node.operand, StructLiteral):
            raise TypeMismatchInExpression(node)

        if node.operator in ["++", "--"]:
            if not isinstance(node.operand, (Identifier, MemberAccess)):
                raise TypeMismatchInExpression(node)
            
            if type(operand_type) is AutoType:
                if isinstance(node.operand, Identifier):
                    Utils.infer_type(o, node.operand.name, IntType())
                    operand_type = IntType()
                else:
                    raise TypeCannotBeInferred(node)
                
            if isinstance(operand_type, IntType):
                return operand_type
            raise TypeMismatchInExpression(node)

    # #lhs:Expr, rhs:Expr
    def visit_assign_expr(self, node: "AssignExpr", o: Any = None):
        if not isinstance(node.lhs, (Identifier, MemberAccess)):
            e = TypeMismatchInExpression(node)
            e.mismatch_node = node
            raise e
        
        ltype = self.visit(node.lhs, o)
        rtype = self.visit(node.rhs, o)

        if isinstance(rtype, list):
            if not isinstance(ltype, StructType):
                e = TypeMismatchInExpression(node)
                e.mismatch_node = node
                raise e

            self.validate_struct_literal(rtype, ltype, o, node.rhs)
            rtype = ltype

        if type(ltype) is AutoType and type(rtype) is AutoType:
            raise TypeCannotBeInferred(node)

        if type(ltype) is AutoType:
            if isinstance(node.lhs, Identifier):
                Utils.infer_type(o, node.lhs.name, rtype)
                ltype = rtype
            else:
                if type(rtype) is not AutoType:
                    raise TypeCannotBeInferred(node.lhs)

        if type(rtype) is AutoType:
            if isinstance(node.rhs, Identifier):
                Utils.infer_type(o, node.rhs.name, ltype)
                rtype = ltype
            else:
                if type(ltype) is not AutoType:
                    raise TypeCannotBeInferred(node.rhs)

        if type(ltype) is AutoType or type(rtype) is AutoType:
            return AutoType()
        
        if type(ltype) is type(rtype):
            if isinstance(ltype, StructType):
                if ltype.struct_name != rtype.struct_name:
                    e = TypeMismatchInExpression(node)
                    e.mismatch_node = node
                    raise e
            return ltype
            
        e = TypeMismatchInExpression(node)
        e.mismatch_node = node
        raise e
    

    #obj:Expr, member:str  : EXP -> return type
    def visit_member_access(self, node: "MemberAccess", o: Any = None):
        obj_type = self.visit(node.obj, o)

        if type(obj_type) is AutoType:
            raise TypeCannotBeInferred(node)
        
        if not isinstance(obj_type, StructType):
            raise TypeMismatchInExpression(node)
        
        struct_symbol = self.get_struct_def(obj_type.struct_name, o)
        if struct_symbol:
            for mem_symbol in struct_symbol.params:
                if mem_symbol.name == node.member:
                    return mem_symbol.mtype
        raise TypeMismatchInExpression(node)

    def validate_struct_literal(self, literal_values, expected_struct_type, o, literal_node):
        struct_def = self.get_struct_def(expected_struct_type.struct_name, o)
        
        if len(literal_values) != len(struct_def.params):
            raise TypeMismatchInExpression(literal_node)
            
        for i, val_type in enumerate(literal_values):
            expected_type = struct_def.params[i].mtype
      
            if isinstance(val_type, list):
                if not isinstance(expected_type, StructType):
                    raise TypeMismatchInExpression(literal_node)
                self.validate_struct_literal(val_type, expected_type, o, literal_node.values[i])

            elif type(val_type) is AutoType:
                if isinstance(literal_node.values[i], Identifier):
                    Utils.infer_type(o, literal_node.values[i].name, expected_type)
                else:
                    raise TypeCannotBeInferred(literal_node.values[i])

            elif type(val_type) is not type(expected_type):
                raise TypeMismatchInExpression(literal_node)
            
            elif isinstance(val_type, StructType):
                if val_type.struct_name != expected_type.struct_name:
                    raise TypeMismatchInExpression(literal_node)


    #name:str, args:List[Expr]  : EXP -> return type
    def visit_func_call(self, node: "FuncCall", o: Any = None):
        func_symbol = None
        built_ins = ["readInt", "readFloat", "readString", "printInt", "printFloat", "printString"] 

        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == node.name and (isinstance(getattr(symbol, "node", None), FuncDecl) or symbol.name in built_ins):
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

            if isinstance(arg_type, list):
                if not isinstance(param_type, StructType):
                    raise TypeMismatchInExpression(node)

                self.validate_struct_literal(arg_type, param_type, o, node.args[i])
                
                arg_type = param_type

            elif type(arg_type) is AutoType:
                if isinstance(node.args[i], Identifier):
                    Utils.infer_type(o, node.args[i].name, param_type)
                    arg_type = param_type
                else:
                    raise TypeCannotBeInferred(node.args[i])

            if type(arg_type) is not type(param_type):
                raise TypeMismatchInExpression(node)
            
            if isinstance(arg_type, StructType):
                if arg_type.struct_name != param_type.struct_name:
                    raise TypeMismatchInExpression(node)
            
        
        # if type(func_symbol.mtype) is AutoType:
        #     raise TypeCannotBeInferred(node)
        
        return func_symbol.mtype
    
    #name:str : EXP -> return type
    def visit_identifier(self, node: "Identifier", o: Any = None):
        for symbol_list in o:
            for symbol in symbol_list:
                if symbol.name == node.name and not isinstance(getattr(symbol, "node", None), FuncDecl):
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
