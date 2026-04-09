"""
Test cases for TyC Static Semantic Checker

This module contains test cases for the static semantic checker.
100 test cases covering all error types and comprehensive scenarios.
"""

from tests.utils import Checker
from src.utils.nodes import (
    Program,
    FuncDecl,
    BlockStmt,
    VarDecl,
    AssignExpr,
    ExprStmt,
    IntType,
    FloatType,
    StringType,
    VoidType,
    StructType,
    IntLiteral,
    FloatLiteral,
    StringLiteral,
    Identifier,
    BinaryOp,
    MemberAccess,
    FuncCall,
    StructDecl,
    MemberDecl,
    Param,
    ReturnStmt,
)


# ============================================================================
# Valid Programs (test_001 - test_010)
# ============================================================================
def test_001():
    """Test a valid program that should pass all checks"""
    source = """
void main() {
    int x = 5;
    int y = x + 1;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_002():
    """Test valid program with auto type inference"""
    source = """
void main() {
    auto x = 10;
    auto y = 3.14;
    auto z = x + y;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_003():
    """Test valid program with functions"""
    source = """
int add(int x, int y) {
    return x + y;
}
void main() {
    int sum = add(5, 3);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_004():
    """Test valid program with struct"""
    source = """
struct Point {
    int x;
    int y;
};
void main() {
    Point p;
    p.x = 10;
    p.y = 20;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_005():
    """Test valid program with nested blocks"""
    source = """
void main() {
    int x = 10;
    {
        int y = 20;
        int z = x + y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_006():
    source = """
struct Point {
    int x;
    int y;
};
struct Point {
    int z;
};
"""
    assert Checker(source).check_from_source() == "Redeclared(Struct, Point)"

def test_007():
    source = """
int add(int x, int y) {
    return x + y;
}
int add(int a, int b) {
    return a + b;
}
"""
    assert Checker(source).check_from_source() == "Redeclared(Function, add)"



def test_008():
    source = """
void main() {
    int count = 10;
    int count = 20;  // Redeclared(Variable, count)
}
"""
    assert Checker(source).check_from_source() == "Redeclared(Variable, count)"

def test_009():
    source = """
int calculate(int x, float y, int x) {  // Redeclared(Parameter, x)
    return x + y;
}
"""
    assert Checker(source).check_from_source() == "Redeclared(Parameter, x)"

def test_010():
    source = """
void example() {
    int value = 100;  // Function variable
    
    {
        int value = 200;  // Valid: shadows function variable
        {
            int value = 300;  // Valid: shadows block variable
        }
    }
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_011():
    source = """
void test() {
    int x = 10;
    {
        int y = 20;  // Valid: different variable name
    }
    int y = 30;  // Valid: y in outer scope doesn't conflict with y in inner scope (different block)
}

"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_012():
    source = """
void example() {
    int result = undeclaredVar + 10;  // UndeclaredIdentifier(undeclaredVar)
}
"""
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(undeclaredVar)"

def test_013():
    source = """
void test() {
    int x = y + 5;  // UndeclaredIdentifier(y) - y used before declaration
    int y = 10;
}
"""
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(y)"

def test_014():
    source = """
void method1() {
    int localVar = 42;
}

void method2() {
    int value = localVar + 1;  // UndeclaredIdentifier(localVar) - different function scope
}
"""
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(localVar)"

def test_015():
    source = """
void valid() {
    int x = 10;
    int y = x + 5;  // Valid: x is declared before use
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_016():
    source = """
int calculate(int x, int y) {
    int result = x + y;  // Valid: parameters x and y are visible
    return result;
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_017():
    source = """
void nested() {
    int outer = 10;
    {
        int inner = outer + 5;  // Valid: outer is in enclosing scope
    }
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_018():
    source = """
void main() {
    int result = calculate(5, 3);  // UndeclaredFunction(calculate)
}
"""
    assert Checker(source).check_from_source() == "UndeclaredFunction(calculate)"

def test_019():
    source = """
void test() {
    int value = add(10, 20);  // UndeclaredFunction(add) - if add is declared later
}

int add(int x, int y) {
    return x + y;
}
"""
    assert Checker(source).check_from_source() == "UndeclaredFunction(add)"


def test_020():
    source = """
int multiply(int x, int y) {
    return x * y;
}

void main() {
    int result = multiply(5, 3);  // Valid: multiply is declared before
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_021():
    source = """
void example() {
    int x = readInt();        // Valid: built-in function
    printInt(x);              // Valid: built-in function
    float y = readFloat();    // Valid: built-in function
    string s = readString();  // Valid: built-in function
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_022():
    source = """
void main() {
    Point p;  // UndeclaredStruct(Point)
}

struct Point {
    int x;
    int y;
};
"""
    assert Checker(source).check_from_source() == "UndeclaredStruct(Point)"



def test_023():
    source = """
void test() {
    Person person;  // UndeclaredStruct(Person) - if Person is declared later
}

struct Person {
    string name;
    int age;
};
"""
    assert Checker(source).check_from_source() == "UndeclaredStruct(Person)"

def test_024():
    source = """
struct Address {
    string street;
    City city;  // UndeclaredStruct(City) - if City is declared later
};

struct City {
    string name;
};
"""
    assert Checker(source).check_from_source() == "UndeclaredStruct(City)"


def test_025():
    source = """
struct Point {
    int x;
    int y;
};

void main() {
    Point p1;  // Valid: Point is declared before
    Point p2 = {10, 20};  // Valid: Point is declared before
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_026():
    source = """
struct Point {
    int x;
    int y;
};

struct Address {
    string street;
    Point location;  // Valid: Point is declared before
};
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_027():
    source = """
void loopError() {
    break;     // Error: MustInLoop(break)
}
"""
    assert Checker(source).check_from_source() == "MustInLoop(BreakStmt())"

def test_028():
    source = """
void loopError() {
    continue;  // Error: MustInLoop(continue)
}
"""
    assert Checker(source).check_from_source() == "MustInLoop(ContinueStmt())"

def test_029():
    source = """
void switchError() {
    int x = 1;
    switch (x) {
        case 1:
            break;
            continue;
    }
}
"""
    assert Checker(source).check_from_source() == "MustInLoop(ContinueStmt())"

def test_030():
    source = """
void switchError() {
    for (int i = 0; i < 5; ++i) {            
        break;
        continue;
    }
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"



def test_031():
    source = """
void arithmeticError() {
    int x = 5;
    string text = "hello";
    
    int sum = x + text;     // Error: TypeMismatchInExpression at binary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), +, Identifier(text)))"

def test_032():
    source = """
void arithmeticError() {
    int x = 5;
    string text = "hello";
    
    float result = x * text; // Error: TypeMismatchInExpression at binary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), *, Identifier(text)))"


def test_033():
    source = """
void modulusError() {
    float f = 3.14;
    int x = 10 % 2;
    
    int result = f % x;      // Error: TypeMismatchInExpression at binary operation (float % int)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(f), %, Identifier(x)))"


def test_034():
    source = """
void modulusError() {
    float f = 3.14;
    int x = 10;
    
    int result2 = x % f;     // Error: TypeMismatchInExpression at binary operation (int % float)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), %, Identifier(f)))"

def test_035():
    source = """
void relationalError() {
    int x = 10 == 1;
    string text = "hello";
    
    int equal = text == x;   // Error: TypeMismatchInExpression at binary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(text), ==, Identifier(x)))"

def test_036():
    source = """
void relationalError() {
    int x = 10 > 2;
    string text = "hello";
    
    int result = x < text;   // Error: TypeMismatchInExpression at binary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), <, Identifier(text)))"


def test_037():
    source = """
void logicalError() {
    float f = 3.14;
    int x = 10 && 20;
    
    int result = f && x;     // Error: TypeMismatchInExpression at binary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(f), &&, Identifier(x)))"


def test_038():
    source = """
void logicalError() {
    float f = 3.14;
    int x = !10;
    
    int not = !f;            // Error: TypeMismatchInExpression at unary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PrefixOp(!Identifier(f)))"

def test_039():
    source = """
void incrementError() {
    float f = 3.14;
    ++f;                     // Error: TypeMismatchInExpression at unary operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PrefixOp(++Identifier(f)))"

def test_040():
    source = """
void incrementError() {
    float f = 3.14;
    f++;                     // Error: TypeMismatchInExpression at postfix operation
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PostfixOp(Identifier(f)++))"


def test_041():
    source = """
void incrementOperandError() {
    int x = 5;
    ++ x;
    x ++;
    ++5;                     // Error: TypeMismatchInExpression at unary operation (cannot increment literal)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PrefixOp(++IntLiteral(5)))"


def test_042():
    source = """
void incrementOperandError() {
    int x = 5;
    --(x + 1);               // Error: TypeMismatchInExpression at unary operation (cannot increment expression)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PrefixOp(--BinaryOp(Identifier(x), +, IntLiteral(1))))"

def test_043():
    source = """
void incrementOperandError() {
    int x = 5;
    (x + 2)++;               // Error: TypeMismatchInExpression at postfix operation (cannot increment expression
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PostfixOp(BinaryOp(Identifier(x), +, IntLiteral(2))++))"


def test_044():
    source = """
struct Point {
    int x;
    int y;
};

void memberAccessError() {
    int x = 10;
    int value = x.member;    // Error: TypeMismatchInExpression at member access
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(MemberAccess(Identifier(x).member))"

def test_045():
    source = """
struct Point {
    int x;
    int y;
};

void memberAccessError() {
    Point p = {10, 20};
    int t = p.x + p.y;
    int invalid = p.z;       // Error: TypeMismatchInExpression at member access (z doesn't exist)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(MemberAccess(Identifier(p).z))"


def test_046():
    source = """
void process(int x) { }

void callError() {
    string text = "123";
    process(text);   // sai kiểu: string -> int
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(FuncCall(process, [Identifier(text)]))"

def test_047():
    source = """
int add(int x, int y) {
    return x + y;
}

void callArgumentError() {
    int result = add(10);   // thiếu 1 tham số
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(FuncCall(add, [IntLiteral(10)]))"

def test_048():
    source = """
int add(int x, int y) {
    return x + y;
}

void callArgumentError() {
    int result = add(10, 20, 30);   // dư tham số
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(FuncCall(add, [IntLiteral(10), IntLiteral(20), IntLiteral(30)]))"

def test_049():
    source = """
void assignmentExpressionError() {
    int x = 10;
    string text = "hello";
    float f = 3.14;
    
    int result = (x = text) + 5;     // Error: TypeMismatchInExpression at assignment expression (int = string)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(AssignExpr(Identifier(x) = Identifier(text)))"

def test_050():
    source = """
void conditionalError() {
    float x = 5.0;
    if (x) {
        printInt(1);
    }
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(IfStmt(if Identifier(x) then BlockStmt([ExprStmt(FuncCall(printInt, [IntLiteral(1)]))])))"

def test_051():
    source = """
void conditionalError() {
    string message = "hello";
    if (message) {
        printString(message);
    }
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(IfStmt(if Identifier(message) then BlockStmt([ExprStmt(FuncCall(printString, [Identifier(message)]))])))"

def test_052():
    source = """
void whileError() {
    float f = 1.5;
    while (f) {
        printFloat(f);
    }
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(WhileStmt(while Identifier(f) do BlockStmt([ExprStmt(FuncCall(printFloat, [Identifier(f)]))])))"

def test_053():
    source = """
void whileError() {
    int x = 10;
    string text = "hello";
    
    x = text;
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(AssignExpr(Identifier(x) = Identifier(text)))"

def test_054():
    source = """
void foo() {
    int i = 0;
    for (i=1; "s"; i++) {}
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ForStmt(for ExprStmt(AssignExpr(Identifier(i) = IntLiteral(1))); StringLiteral('s'); PostfixOp(Identifier(i)++) do BlockStmt([])))"

def test_055():
    source = """
void switchError() {
    float f = 3.14;
    switch (f) {  // Error: TypeMismatchInStatement at switch statement
        case 1: break;
    }
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(f) cases [CaseStmt(case IntLiteral(1): [BreakStmt()])]))"

def test_056():
    source = """
int getValue() {
    return "invalid";  // Error: TypeMismatchInStatement at return statement
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ReturnStmt(return StringLiteral('invalid')))"


def test_057():
    source = """
int returnVoidError() {
    return;  // Error: TypeMismatchInStatement at return statement (non-void function must return value)
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ReturnStmt(return))"

def test_058():
    source = """
int foo() {
    auto a;
    a = 10;
    a = 2;
    a = 1.2;
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(AssignExpr(Identifier(a) = FloatLiteral(1.2)))"

def test_059():
    source = """
int foo() {
    auto a;
    auto b;
    a = b;
}
"""
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(a)"

def test_060():
    source = """
int foo() {
    auto a;
    auto b;
    {{{
        b && a;
    }}}
    b = 2;
    a = 2.2;
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(AssignExpr(Identifier(a) = FloatLiteral(2.2)))"

def test_061():
    source = """
foo() {
   return 1;
}
int foo1() {
   int a;
   a = foo();
   float b;
   b = foo();
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(AssignExpr(Identifier(b) = FuncCall(foo, [])))"

def test_62():
        # Trả lại dưới dạng raw string mã nguồn
        source = """
        void main() {
            auto x;
            auto y;
            auto z = x + y;
        }
        """
        expected = "TypeCannotBeInferred(x)"
        assert Checker(source).check_from_source() == expected
