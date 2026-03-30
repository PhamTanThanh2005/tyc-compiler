"""
AST Generation module for TyC programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.TyCVisitor import TyCVisitor
from build.TyCParser import TyCParser
from src.utils.nodes import *


class ASTGeneration(TyCVisitor):
    """AST Generation visitor for TyC language."""

    # // ----------------- Expressions ------------------ //

    # list_expression: expression COMMA list_expression | expression;
    def visitList_expression(self,ctx:TyCParser.List_expressionContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.expression())]
        return [self.visit(ctx.expression())] + self.visit(ctx.list_expression())
    

    # // ASSIGN - right-associative
    # expression: lhs ASSIGN expression | expression1 ; // a = (2 + 3)
    def visitExpression(self,ctx:TyCParser.ExpressionContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression1())
        # return BinaryOp(self.visit(ctx.lhs()), ctx.ASSIGN().getText(), self.visit(ctx.expression()))
        return AssignExpr(self.visit(ctx.lhs()), self.visit(ctx.expression()))

    # // OR - left-associative
    # expression1: expression1 OR expression2 | expression2; 
    def visitExpression1(self,ctx:TyCParser.Expression1Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression2())
        return BinaryOp(self.visit(ctx.expression1()), ctx.OR().getText(), self.visit(ctx.expression2()))
        

    # // OR - left-associative
    # expression2: expression2 AND expression3 | expression3;
    def visitExpression2(self,ctx:TyCParser.Expression2Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression3())
        return BinaryOp(self.visit(ctx.expression2()), ctx.AND().getText(), self.visit(ctx.expression3()))


    # // EQUAL | NOT_EQUAL - left-associative
    # expression3: expression3 (EQUAL | NOT_EQUAL) expression4 | expression4;
    def visitExpression3(self,ctx:TyCParser.Expression3Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression4())
        elif ctx.EQUAL():
            return BinaryOp(self.visit(ctx.expression3()), ctx.EQUAL().getText(), self.visit(ctx.expression4()))
        
        return BinaryOp(self.visit(ctx.expression3()), ctx.NOT_EQUAL().getText(), self.visit(ctx.expression4()))
        

    # // LT | LE | GT | GE - left-associative
    # expression4: expression4 (LT | LE | GT | GE) expression5 | expression5;
    def visitExpression4(self,ctx:TyCParser.Expression4Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression5())
        elif ctx.LT():
            return BinaryOp(self.visit(ctx.expression4()), ctx.LT().getText(), self.visit(ctx.expression5()))
        elif ctx.LE():
            return BinaryOp(self.visit(ctx.expression4()), ctx.LE().getText(), self.visit(ctx.expression5()))
        elif ctx.GT():
            return BinaryOp(self.visit(ctx.expression4()), ctx.GT().getText(), self.visit(ctx.expression5()))
        
        return BinaryOp(self.visit(ctx.expression4()), ctx.GE().getText(), self.visit(ctx.expression5()))
    

    # // ADD | SUB - left-associative
    # expression5: expression5 (ADD | SUB) expression6 | expression6;
    def visitExpression5(self,ctx:TyCParser.Expression5Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression6())
        elif ctx.ADD():
            return BinaryOp(self.visit(ctx.expression5()), ctx.ADD().getText(), self.visit(ctx.expression6()))
        
        return BinaryOp(self.visit(ctx.expression5()), ctx.SUB().getText(), self.visit(ctx.expression6()))
    

    # // ADD | SUB - left-associative
    # expression6: expression6 (MUL | DIV | MOD) expression7 | expression7;
    def visitExpression6(self,ctx:TyCParser.Expression6Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression7())
        elif ctx.MUL():
            return BinaryOp(self.visit(ctx.expression6()), ctx.MUL().getText(), self.visit(ctx.expression7()))
        elif ctx.DIV():
            return BinaryOp(self.visit(ctx.expression6()), ctx.DIV().getText(), self.visit(ctx.expression7()))
        
        return BinaryOp(self.visit(ctx.expression6()), ctx.MOD().getText(), self.visit(ctx.expression7()))
    

    # // NOT | ADD | SUB (unary) - right-associative
    # expression7: (NOT | ADD | SUB) expression7 | expression8;
    def visitExpression7(self, ctx:TyCParser.Expression7Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression8())
        elif ctx.NOT():
            return PrefixOp(ctx.NOT().getText(), self.visit(ctx.expression7()))
        elif ctx.ADD():
            return PrefixOp(ctx.ADD().getText(), self.visit(ctx.expression7()))
        
        return PrefixOp(ctx.SUB().getText(), self.visit(ctx.expression7()))

            
    # // INC | DEC (prefix) - right-associative     // ++x
    # expression8: (INC | DEC) expression8 | expression9;
    def visitExpression8(self, ctx:TyCParser.Expression8Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression9())
        elif ctx.INC():
            return PrefixOp(ctx.INC().getText(), self.visit(ctx.expression8()))
    
        return PrefixOp(ctx.DEC().getText(), self.visit(ctx.expression8()))


    # // INC | DEC (postfix) - left-associative     // x++
    # expression9: expression10 (INC | DEC)*;
    def visitExpression9(self, ctx:TyCParser.Expression9Context):
        res = self.visit(ctx.expression10())

        for i in range(1, ctx.getChildCount()):
            res = PostfixOp(ctx.getChild(i).getText(), res)
        
        return res
            

    # // MEM_ACCESS - left-associative
    # expression10: expression10 MEM_ACCESS ID | expression11;
    def visitExpression10(self, ctx:TyCParser.Expression10Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expression11())
        # return BinaryOp(self.visit(ctx.expression10()), ctx.MEM_ACCESS().getText(), self.visit(ctx.ID()))
        return MemberAccess(self.visit(ctx.expression10()), ctx.ID().getText())
        

    # // Base operands
    # expression11: ID LPR list_expression? RPR  // Function call
    #             | ID                           // Simple ID
    #             | literal 
    #             | LPR expression RPR
    #             ;
    def visitExpression11(self, ctx:TyCParser.Expression11Context):
        if ctx.ID():
            name = ctx.ID().getText()
            if ctx.LPR():
                args = self.visit(ctx.list_expression()) if ctx.list_expression() else []
                return FuncCall(name, args)
            return Identifier(name)
        elif ctx.literal():
            return self.visit(ctx.literal())
            
        return self.visit(ctx.expression())


    # literal: INT_LIT | FLOAT_LIT | STRING_LIT | array_literal;
    def visitLiteral(self, ctx:TyCParser.LiteralContext):
        if ctx.INT_LIT():
            return IntLiteral(int(ctx.INT_LIT().getText()))
        elif ctx.FLOAT_LIT():
            return FloatLiteral(float(ctx.FLOAT_LIT().getText()))
        elif ctx.STRING_LIT():
            return StringLiteral(ctx.STRING_LIT().getText())
        return self.visit(ctx.array_literal())
    

    # array_literal: LBR list_expression? RBR;
    def visitArray_literal(self, ctx:TyCParser.Array_literalContext):
        if ctx.list_expression():
            return StructLiteral(self.visit(ctx.list_expression()))
        return StructLiteral([])

    # lhs: ID | expression10 MEM_ACCESS ID;
    def visitLhs(self, ctx:TyCParser.LhsContext):
        if ctx.getChildCount() == 1:
            return Identifier(ctx.ID().getText())
        return MemberAccess(self.visit(ctx.expression10()), ctx.ID().getText())
    


    # // ----------------- TYPE ------------------ //

    # type_explicit: INT | FLOAT | STRING | ID;   // ID is struct name
    def visitType_explicit(self, ctx:TyCParser.Type_explicitContext):
        if ctx.INT():
            return IntType()
        elif ctx.FLOAT():
            return FloatType()
        elif ctx.STRING():
            return StringType()
        
        return StructType(ctx.ID().getText())


    # type_var: type_explicit | AUTO;
    def visitType_var(self, ctx:TyCParser.Type_varContext):
        if ctx.AUTO():
            return None
        
        return self.visit(ctx.type_explicit())


    # type_return: type_explicit | VOID;
    def visitType_return(self, ctx:TyCParser.Type_returnContext):
        if ctx.VOID():
            return VoidType()
        
        return self.visit(ctx.type_explicit())
    
    # // ----------------- STRUCT ------------------ //

    # struct_decl: STRUCT ID LBR struct_member* RBR SEMI;
    def visitStruct_decl(self, ctx:TyCParser.Struct_declContext):
        name = ctx.ID().getText()

        members = [self.visit(m) for m in ctx.struct_member()]

        return StructDecl(name, members)


    # struct_member: type_explicit ID SEMI;
    def visitStruct_member(self, ctx:TyCParser.Struct_memberContext):
        # return VarDecl(self.visit(ctx.type_explicit()), ctx.ID().getText())
        return MemberDecl(self.visit(ctx.type_explicit()), ctx.ID().getText())
    

    # // ---------- VARIABLE DECLARATION --------- //

    # var_decl: type_var ID (ASSIGN expression)? SEMI;
    def visitVar_decl(self, ctx:TyCParser.Var_declContext):
        return VarDecl(self.visit(ctx.type_var()), ctx.ID().getText(), self.visit(ctx.expression()) if ctx.expression() else None)

    # decl_statement: struct_decl | var_decl;
    def visitDecl_statement(self, ctx:TyCParser.Decl_statementContext):
        return self.visit(ctx.struct_decl()) if ctx.struct_decl() else self.visit(ctx.var_decl())

    # list_statement: statement list_statement | statement;
    def visitList_statement(self, ctx:TyCParser.List_statementContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.statement())]
        return [self.visit(ctx.statement())] + self.visit(ctx.list_statement())

    # statement: if_statement
    #         | while_statement
    #         | for_statement
    #         | switch_statement
    #         | break_statement
    #         | continue_statement
    #         | return_statement
    #         | block_statement
    #         | expression_statement
    #         | var_decl
    #         ;
    def visitStatement(self, ctx:TyCParser.StatementContext):
          return self.visit(ctx.getChild(0))
    

    # if_statement: IF LPR expression RPR statement (ELSE statement)?;
    def visitIf_statement(self, ctx:TyCParser.If_statementContext):
        return IfStmt(self.visit(ctx.expression()), self.visit(ctx.statement(0)), self.visit(ctx.statement(1)) if len(ctx.statement()) >  1  else None)

    # while_statement: WHILE LPR expression RPR statement;
    def visitWhile_statement(self, ctx:TyCParser.While_statementContext):
        return WhileStmt(self.visit(ctx.expression()), self.visit(ctx.statement()))

    # for_statement: FOR LPR for_init RPR statement;
    def visitFor_statement(self, ctx:TyCParser.For_statementContext):
        init, cond, update = self.visit(ctx.for_init())
        return ForStmt(init, cond, update, self.visit(ctx.statement()))
    
    # for_init: for_init_var expression? SEMI for_update ;
    def visitFor_init(self, ctx:TyCParser.For_initContext):
        return self.visit(ctx.for_init_var()), self.visit(ctx.expression()) if ctx.expression() else None, self.visit(ctx.for_update())
    
    # for_init_var: var_decl 
    #             | lhs ASSIGN expression SEMI
    #             | SEMI                       
    #             ;
    def visitFor_init_var(self, ctx:TyCParser.For_init_varContext):
        if ctx.var_decl():
            return self.visit(ctx.var_decl())
        elif ctx.lhs():
            return ExprStmt(AssignExpr(self.visit(ctx.lhs()), self.visit(ctx.expression())))
        return None

    # for_update: lhs ASSIGN expression
    #             | (INC | DEC) expression8         // Prefix
    #             | expression10 (INC | DEC)+       // Postfix
    #             |
    #         ;
    def visitFor_update(self, ctx:TyCParser.For_updateContext):
        if ctx.lhs():
            return AssignExpr(self.visit(ctx.lhs()), self.visit(ctx.expression())) 
        elif ctx.expression8():
            return PrefixOp(ctx.getChild(0).getText(), self.visit(ctx.expression8()))
        elif ctx.expression10():
            # return PostfixOp(ctx.getChild(1).getText(), self.visit(ctx.expression10()))
            res = self.visit(ctx.expression10())
            for i in range(1, ctx.getChildCount()):
                res = PostfixOp(ctx.getChild(i).getText(), res)
            return res
        return None

    # switch_statement: SWITCH LPR expression RPR LBR switch_body RBR;
    def visitSwitch_statement(self, ctx:TyCParser.Switch_statementContext):
        cases, default_case = self.visit(ctx.switch_body())
        return SwitchStmt(self.visit(ctx.expression()), cases, default_case)

    # switch_body: switch_case_block* (switch_default_block switch_case_block*)? ;
    def visitSwitch_body(self, ctx:TyCParser.Switch_bodyContext):
        all_cases = []
        default_case = None

        for child in ctx.getChildren():
            if isinstance(child, TyCParser.Switch_case_blockContext):
                all_cases.extend(self.visit(child))
            elif isinstance(child, TyCParser.Switch_default_blockContext):
                cases, def_stmt = self.visit(child)
                all_cases.extend(cases)
                default_case = def_stmt
        return all_cases, default_case

    # switch_case_block: (CASE expression COLON)+ statement* ;
    def visitSwitch_case_block(self, ctx:TyCParser.Switch_case_blockContext):
        stmts = [self.visit(s) for s in ctx.statement()]
        exprs = [self.visit(e) for e in ctx.expression()]
        cases = []

        for i, expr in enumerate(exprs):
            if i == len(exprs) - 1:
                cases.append(CaseStmt(expr, stmts))
            else:
                cases.append(CaseStmt(expr, []))

        return cases

    # switch_default_block: (CASE expression COLON)* DEFAULT COLON (CASE expression COLON)* statement* ;
    def visitSwitch_default_block(self, ctx:TyCParser.Switch_default_blockContext):
        # exprs = [self.visit(e) for e in ctx.expression()]
        stmts = [self.visit(s) for s in ctx.statement()]

        cases = [CaseStmt(self.visit(e), []) for e in ctx.expression()]

        default_stmt = DefaultStmt(stmts)
        
        return cases, default_stmt

    # break_statement: BREAK SEMI;
    def visitBreak_statement(self, ctx:TyCParser.Break_statementContext):
        return BreakStmt()
    
    # continue_statement: CONTINUE SEMI;
    def visitContinue_statement(self, ctx:TyCParser.Continue_statementContext):
        return ContinueStmt()

    # block_statement: LBR statement* RBR;
    def visitBlock_statement(self, ctx:TyCParser.Block_statementContext):
        res = [self.visit(stmt) for stmt in ctx.statement()]
        return BlockStmt(res) 

    # expression_statement: expression SEMI;
    def visitExpression_statement(self, ctx:TyCParser.Expression_statementContext):
        return ExprStmt(self.visit(ctx.expression()))
    

    # return_statement: RETURN expression? SEMI;
    def visitReturn_statement(self, ctx:TyCParser.Return_statementContext):
        return ReturnStmt(self.visit(ctx.expression()) if ctx.expression() else None)


    # // ----------------- PROGRAM ------------------ //

    # program: (struct_decl | function_decl)* EOF;
    def visitProgram(self, ctx:TyCParser.ProgramContext):
        decls = []
        for child in ctx.getChildren():
            if isinstance(child, TyCParser.Struct_declContext) or isinstance(child, TyCParser.Function_declContext):
                decls.append(self.visit(child))
        return Program(decls)

    # // ----------------- FUCNTION ------------------ //

    # function_decl: type_return? ID LPR param_list RPR block_statement;
    def visitFunction_decl(self, ctx:TyCParser.Function_declContext):
        return FuncDecl(self.visit(ctx.type_return()) if ctx.type_return() else None, ctx.ID().getText(), self.visit(ctx.param_list()), self.visit(ctx.block_statement()))


    # param_list: param_prime | ;
    def visitParam_list(self, ctx:TyCParser.Param_listContext):
        if ctx.getChildCount() == 0:
            return []
        return self.visit(ctx.param_prime())
    
    # param_prime: param COMMA param_prime | param;
    def visitParam_prime(self, ctx:TyCParser.Param_primeContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.param())]
        return [self.visit(ctx.param())] + self.visit(ctx.param_prime())
    

    # param: type_explicit ID;
    def visitParam(self, ctx:TyCParser.ParamContext):
        return Param(self.visit(ctx.type_explicit()), ctx.ID().getText())