grammar TyC;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}

// ----------------- PASER ------------------ //

// TODO Literal Integer, floating-point, and string literals
// INT_LIT: DIGIT+;
// FLOAT_LIT: INT_LIT? (FRAC | FRAC?EXP);

// STRING_LIT: '"' ( ESC | ~["\\\r\n] )* '"' {self.text = self.text[1:-1]};

// ILLEGAL_ESCAPE: '"' ( ESC | ~["\\\r\n] )* '\\' ~[bfrnt"\\\r\n] {self.text = self.text[1:]};
// UNCLOSE_STRING: '"' ( ESC | ~["\\\r\n] )* '\n' {self.text = self.text[1:]};

// ------------------------------------------------ //
// ----------------- Expressions ------------------ //
// ------------------------------------------------ //

list_expression: expression COMMA list_expression | expression;

// ASSIGN - right-associative
expression: expression1 ASSIGN expression | expression1 ;

// OR - left-associative
expression1: expression1 OR expression2 | expression2;

// OR - left-associative
expression2: expression2 AND expression3 | expression3;

// EQUAL | NOT_EQUAL - left-associative
expression3: expression3 (EQUAL | NOT_EQUAL) expression4 | expression4;

// LT | LE | GT | GE - left-associative
expression4: expression4 (LT | LE | GT | GE) expression5 | expression5;

// ADD | SUB - left-associative
expression5: expression5 (ADD | SUB) expression6 | expression6;

// ADD | SUB - left-associative
expression6: expression6 (MUL | DIV | MOD) expression7 | expression7;

// NOT | ADD | SUB (unary) - right-associative
expression7: (NOT | ADD | SUB) expression7 | expression8;

// INC | DEC (prefix) - right-associative     // ++x
expression8: (INC | DEC) expression8 | expression9;

// INC | DEC (postfix) - left-associative     // x++
expression9: expression10 (INC | DEC)?;

// MEM_ACCESS - left-associative
expression10: expression10 MEM_ACCESS ID | expression11;

// Base operands
expression11: ID LPR list_expression? RPR  // Function call (Check this first)
            | ID                           // Simple ID
            | literal 
            | LPR expression RPR;

literal: INT_LIT | FLOAT_LIT | STRING_LIT | array_literal;
array_literal: LBR list_expression? RBR;

// TODO type `int`, `float`, `string`, `void`, struct types, and type inference using `auto`
// ----------------------------------------- //
// ----------------- TYPE ------------------ //
// ----------------------------------------- //
type_explicit: INT | FLOAT | STRING | ID;   // ID is struct name
type_var: type_explicit | AUTO;
type_return: type_explicit | VOID;

// ------------------------------------------- //
// ----------------- STRUCT ------------------ //
// ------------------------------------------- //
struct_decl: STRUCT ID LBR struct_member* RBR SEMI;
struct_member: type_explicit ID SEMI;

// ----------------------------------------- //
// ---------- VARIABLE DECLARATION --------- //
// ----------------------------------------- //
var_decl: type_var ID (ASSIGN expression)? SEMI;

decl_statement: struct_decl | var_decl;

// TODO Statements Variable declarations, assignments, control flow (if, while, for, switch-case), break, continue, return, expression statements, and blocks
list_statement: statement list_statement | statement;
statement:if_statement
		| while_statement
		| for_statement
        | switch_statement
		| break_statement
		| continue_statement
        | return_statement
        | block_statement
        | expression_statement
        | struct_decl
        | var_decl;

// assign_statement: expression10 ASSIGN expression SEMI;

// var_statement: type_var ID (ASSIGN expression)? SEMI;

if_statement: IF LPR expression RPR statement (ELSE statement)?;

while_statement: WHILE LPR expression RPR statement;

for_statement: FOR LPR for_init RPR statement;
for_init: for_init_var expression? SEMI expression? ;
for_init_var: var_decl | expression_statement | SEMI;

switch_statement: SWITCH LPR expression RPR LBR switch_block* RBR;
switch_block: (CASE expression COLON | DEFAULT COLON)+ statement*;

break_statement: BREAK SEMI;
continue_statement: CONTINUE SEMI;
block_statement: LBR statement* RBR;
expression_statement: expression SEMI;
return_statement: RETURN expression? SEMI;


// TODO Structs and Functions
program: (struct_decl | function_decl)* EOF;

// --------------------------------------------- //
// ----------------- FUCNTION ------------------ //
// --------------------------------------------- //
function_decl: type_return? ID LPR param_list? RPR block_statement;

param_list: param_prime | ;
param_prime: param COMMA param_prime | param;
param: type_explicit ID;



// --- TODO TASK LEXER --- //
// ----------------- LEXER ------------------ //

// ------ KEYWORDS ------
AUTO: 'auto';
BREAK: 'break';
// BOOL:'bool';
CASE: 'case';
CONTINUE: 'continue';
DEFAULT: 'default';
ELSE: 'else';
FLOAT: 'float';
FOR: 'for';
IF: 'if';
INT: 'int';
RETURN: 'return';
STRING: 'string';
STRUCT: 'struct';
SWITCH: 'switch';
// T: 'T';
VOID: 'void';
WHILE: 'while';

// ------ OPERATORS ------
ADD: '+';
SUB: '-';
MUL: '*';
DIV: '/';
MOD: '%';
POW: '**';
EQUAL: '==';
NOT_EQUAL: '!=';
LT: '<';
GT: '>';
LE: '<=';
GE: '>=';
OR: '||';
AND: '&&';
NOT: '!';
INC: '++';
DEC: '--';
ASSIGN: '=';
MEM_ACCESS: '.';

// ------ SEPARATOR ------
// LSB: '[';
// RSB: ']';
LBR: '{';
RBR: '}';
LPR: '(';
RPR: ')';
SEMI: ';';
COMMA: ',';
COLON: ':';

// ------ IDENTIFIER ------
ID: [a-zA-Z_][a-zA-Z_0-9]*;

// ------ LITERALS ------

INT_LIT: DIGIT+;

FLOAT_LIT: DIGIT+ FRAC? EXP      // e.g., 123e4
         | DIGIT+ FRAC           // e.g., 3.14 or 1.
         | FRAC                  // e.g., .5
         ;

STRING_LIT: '"' ( ESC | ~["\\\r\n] )* '"' {self.text = self.text[1:-1]};

ILLEGAL_ESCAPE: '"' ( ESC | ~["\\\r\n] )* '\\' ~[bfrnt"\\\r\n] {self.text = self.text[1:]};
UNCLOSE_STRING: '"' ( ESC | ~["\\\r\n] )* '\n' {self.text = self.text[1:]};


// ------ COMMENT ------
// COMMENT : '//' .*? '\n' -> skip ;
LINE_COMMENT : '//' ~[\n\r]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

// WS : [ \t\r\n]+ -> skip ; // skip spaces, tabs
WS : [ \t\f\r\n]+ -> skip ;

// ------ ERROR ------
ERROR_CHAR: .;

// ------ FRAGMENT ------
fragment ESC: '\\' [bfrnt"\\];
fragment DIGIT: [0-9];
fragment FRAC: '.' DIGIT*;
fragment EXP: [eE] [+-]? DIGIT+;