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

// TODO: Define grammar rules here
program: EOF;
// ----------------- LEXER ------------------ //

// COMMENT
// COMMENT : '//' .*? '\n' -> skip ;
LINE_COMMENT : '//' ~[\n\r]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

WS : [ \t\f\r\n]+ -> skip ;

// KEYWORDS
AUTO: 'auto';
BREAK: 'break';
BOOL:'bool';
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
T: 'T';
VOID: 'void';
WHILE: 'while';

// OPERATORS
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

// SEPARATOR
LSB: '[';
RSB: ']';
LB: '{';
RB: '}';
LP: '(';
RP: ')';
SM: ';';
CM: ',';

// IDENTIFIER
ID: [a-zA-Z_][a-zA-Z_0-9]*;

// LITERALS
INT_LIT: '-'? DIGIT+;
FLOAT_LIT: INT_LIT? (FRAC | FRAC?EXP);

STRING_LIT: '"' ( ESC | ~["\\\r\n] )* '"' { self.text = self.text[1:-1] };

ILLEGAL_ESCAPE: '"' ( ESC | ~["\\\r\n] )* '\\' ~[bfrnt"\\\r\n] {self.text = self.text[1:]};
UNCLOSE_STRING: '"' ( ESC | ~["\\\r\n] )* '\n' {self.text = self.text[1:]};
// ----------------- LEXER ------------------ //

// WS : [ \t\r\n]+ -> skip ; // skip spaces, tabs


ERROR_CHAR: .;

fragment ESC: '\\' [bfrnt"\\];
fragment DIGIT: [0-9];
fragment FRAC: '.' [0-9]*;
fragment EXP: [eE] [+-]? DIGIT+;
