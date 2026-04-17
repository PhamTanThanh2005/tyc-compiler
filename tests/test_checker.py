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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(x) = Identifier(text))))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(a) = FloatLiteral(1.2))))"

def test_059():
    source = """
void main() {
   int a;
   x a = b;
}
"""
    assert Checker(source).check_from_source() == "Redeclared(Variable, a)"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(a) = FloatLiteral(2.2))))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(b) = FuncCall(foo, []))))"

def test_062():
        # Trả lại dưới dạng raw string mã nguồn
        source = """
        void main() {
            auto x;
            auto y;
            auto z = x + y;
        }
        """
        expected = "TypeCannotBeInferred(BinaryOp(Identifier(x), +, Identifier(y)))"
        assert Checker(source).check_from_source() == expected

def test_063():
    """Test Redeclared Member within the same struct"""
    source = """
    struct Point {
        int x;
        float x;  // Redeclared(Member, x)
    };
    """
    assert Checker(source).check_from_source() == "Redeclared(Member, x)"

def test_064():
    source = """
    void func(int param) {
        int param = 10;  
    }
    """
    assert Checker(source).check_from_source() == "Redeclared(Variable, param)"

def test_065():
    source = """
    void drawShape(Rectangle r) {  // UndeclaredStruct(Rectangle)
    }
    """
    assert Checker(source).check_from_source() == "UndeclaredStruct(Rectangle)"

def test_066():
    """Test TypeCannotBeInferred for an auto variable that is never used"""
    source = """
    void unused_auto() {
        auto x;
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BlockStmt([VarDecl(auto, x)]))"

def test_067():
    """Test TypeMismatchInStatement: Function with inferred return type changing type mid-way"""
    source = """
    infer_func() {
        return 10;       // Infers return type as int
        return 3.14;     // Error: TypeMismatchInStatement
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ReturnStmt(return FloatLiteral(3.14)))"

def test_068():
    """Test MustInLoop: Break statement nested inside if, but outside of any loop"""
    source = """
    void conditionalError() {
        if (1) {
            break;  // Error: MustInLoop(break)
        }
    }
    """
    assert Checker(source).check_from_source() == "MustInLoop(BreakStmt())"

def test_069():
    """Test TypeMismatchInExpression: Logical NOT (!) applied to a float"""
    source = """
    void notError() {
        float f = 1.0;
        int result = !f;  // Error: ! operates on int only
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(PrefixOp(!Identifier(f)))"

def test_070():
    """Test TypeMismatchInExpression: Arithmetic addition between two strings"""
    source = """
    void stringConcat() {
        string s1 = "hello";
        string s2 = "world";
        string s3 = s1 + s2;  // Error: + operates on int or float only
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(s1), +, Identifier(s2)))"

def test_071():
    """Test UndeclaredIdentifier: Accessing a variable declared in a sibling block"""
    source = """
    void siblingBlocks() {
        {
            int x = 5;
        }
        {
            int y = x + 1;  // UndeclaredIdentifier(x)
        }
    }
    """
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(x)"

def test_072():
    """Test TypeMismatchInExpression: Assigning a struct to another struct of a different type"""
    source = """
    struct Point2D { int x; int y; };
    struct Point3D { int x; int y; int z; };
    void structAssign() {
        Point2D p2;
        Point3D p3;
        p2 = p3;  // Error: TypeMismatchInExpression
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(p2) = Identifier(p3))))"

def test_073():
    """Test TypeCannotBeInferred: Circular dependency between two auto variables"""
    source = """
    void circular() {
        auto a;
        auto b;
        a = b;  // Error: cannot infer type for a or b
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(AssignExpr(Identifier(a) = Identifier(b)))"

def test_074():
    """Test TypeMismatchInStatement: Void function trying to return a value"""
    source = """
    void returnError() {
        return 10;  // Error: TypeMismatchInStatement
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ReturnStmt(return IntLiteral(10)))"
def test_075():
    """
    (1) Hàm không có return expr suy ra void. Dùng như statement thì hợp lệ, 
    nhưng gọi trong biểu thức (vd: gán cho biến int) sẽ báo lỗi TypeMismatch.
    """
    source = """
    // Hàm không có return -> suy ra return type là void
    doNothing() { 
        return; 
    }

    void main() {
        doNothing();       // Dùng như statement -> Hợp lệ
        int a;
        a = doNothing();   // Lỗi: gán void cho int
    }
    """
    expected = "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(a) = FuncCall(doNothing, []))))"
    assert Checker(source).check_from_source() == expected

def test_076():
    """
    (2) Hàm đệ quy nhưng return đầu tiên trả về giá trị cụ thể (như int) trước khi gọi đệ quy.
    Đây là trường hợp HỢP LỆ theo spec vì kiểu trả về (int) đã được chốt trước.
    """
    source = """
    factorial(int n) {
        if (n <= 1) {
            return 1;  
        } else {
            return n * factorial(n - 1);
        }
    }
    
    void main() {
        int result = factorial(5);
    }
    """
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_077():
    """
    (2) Hàm đệ quy nhưng return đầu tiên lại chứa chính lời gọi đệ quy (vòng suy luận).
    Không thể suy luận kiểu trả về vì bị phụ thuộc vòng (circular dependency).
    """
    source = """
    badFactorial(int n) {
        if (n > 1) {
            return n * badFactorial(n - 1); 
        }
        return 1;
    }
    """
    expected = "TypeCannotBeInferred(ReturnStmt(return BinaryOp(Identifier(n), *, FuncCall(badFactorial, [BinaryOp(Identifier(n), -, IntLiteral(1))]))))"
    assert Checker(source).check_from_source() == expected

def test_078():
    source = """
    void main() {
    int a = 5;
    int i = 5;
    for (int i = 0; i < 10; i++) {
        printInt(i);
    }
}
    """
    expected = "Redeclared(Variable, i)"
    assert Checker(source).check_from_source() == expected


def test_078():
    source = """
void main() {
    int a;
    a = "abc";
    int a;
}
    """
    expected = "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(a) = StringLiteral('abc'))))"
    assert Checker(source).check_from_source() == expected

def test_079():
        """Test Valid: Các biểu thức hằng số nguyên (Constant Expressions) hợp lệ trong nhãn case"""
        source = """
        void testValidCases() {
            int x = 10;
            switch (x) {
                case 1: 
                    break;
                case 1 + 2:          // Hợp lệ: Phép cộng 2 literal
                    break;
                case -5:             // Hợp lệ: PrefixOp trên literal
                    break;
                case (10 * 2) / 4:   // Hợp lệ: Biểu thức toán học chỉ chứa literal
                    break;
            }
        }
        """
        assert Checker(source).check_from_source() == "Static checking passed"

def test_080():
    """Test Error: Sử dụng biến thông thường làm nhãn case (Không phải hằng lúc compile)"""
    source = """
    void testVariableCase() {
        int x = 10;
        int id = 1;
        switch (x) {
            case id:  // Error: TypeMismatchInStatement (Biến không xác định lúc compile)
                break;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(CaseStmt(case Identifier(id): [BreakStmt()]))"

def test_081():
    """Test Error: Sử dụng biểu thức toán học chứa biến làm nhãn case"""
    source = """
    void testExpressionWithVarCase() {
        int x = 10;
        int a = 2;
        int b = 3;
        switch (x) {
            case a + b:  // Error: TypeMismatchInStatement (Chứa biến nên không phải biểu thức hằng)
                break;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(CaseStmt(case BinaryOp(Identifier(a), +, Identifier(b)): [BreakStmt()]))"

def test_082():
    """Test Error: Sử dụng lời gọi hàm làm nhãn case"""
    source = """
    int getVal() {
        return 5;
    }

    void testFuncCallCase() {
        int x = 10;
        switch (x) {
            case getVal():  // Error: TypeMismatchInStatement (Hàm trả về int nhưng chạy lúc runtime)
                break;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(CaseStmt(case FuncCall(getVal, []): [BreakStmt()]))"

def test_083():
    """Test Error: Sử dụng phép gán làm nhãn case (Có tác dụng phụ)"""
    source = """
    void testAssignCase() {
        int x = 10;
        int a;
        switch (x) {
            case a = 2026:  // Error: TypeMismatchInStatement (Phép gán không phải biểu thức hằng)
                break;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(CaseStmt(case AssignExpr(Identifier(a) = IntLiteral(2026)): [BreakStmt()]))"

def test_084():
    """Test Error: Sử dụng hằng số nhưng KHÔNG PHẢI kiểu int (vd: float, string)"""
    source = """
    void testFloatLiteralCase() {
        int x = 10;
        switch (x) {
            case 3.14:  // Error: TypeMismatchInStatement (Nhãn case phải đánh giá ra int)
                break;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(CaseStmt(case FloatLiteral(3.14): [BreakStmt()]))"

def test_085():
    """Test Valid: Khởi tạo và gán Struct Literal neo kiểu từ vế trái"""
    source = """
    struct Point { int x; int y; };
    
    void testValidStruct() {
        Point p1 = {10, 20};       // Neo kiểu từ khai báo biến
        Point p2;
        p2 = {30, 40};             // Neo kiểu từ phép gán
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"
def test_086():
    """Test Valid: Struct Literal neo kiểu từ tham số hàm"""
    source = """
    struct Vector { float dx; float dy; };
    
    void move(Vector v) {}
    
    void testCall() {
        move({1.5, -2.0});         // Neo kiểu từ tham số hàm move
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_087():
    """Test Error: Struct Literal sai số lượng field (Arity Mismatch)"""
    source = """
    struct Point { int x; int y; };
    
    void testArityError() {
        Point p = {10, 20, 30};    // Error: Thừa 1 giá trị so với Point
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(StructLiteral({IntLiteral(10), IntLiteral(20), IntLiteral(30)}))"

def test_088():
    """Test Error: Struct Literal sai kiểu của field bên trong (Per-member Mismatch)"""
    source = """
    struct Person { string name; int age; };
    
    void testMemberTypeError() {
        Person p;
        p = {"Alice", 3.14};       // Error: age cần int, nhưng đưa vào float
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(StructLiteral({StringLiteral('Alice'), FloatLiteral(3.14)}))"

def test_089():
    """
    Test Error: Cố tình dùng auto với Struct Literal. 
    Vì literal không tự suy kiểu (không khớp mù), nên nếu không có ngữ cảnh neo kiểu, sẽ văng lỗi suy luận.
    """
    source = """
    void testAutoStruct() {
        auto p = {10, 20};         // Error: Cả auto và literal đều không có kiểu cụ thể!
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(VarDecl(auto, p = StructLiteral({IntLiteral(10), IntLiteral(20)})))"

def test_090():
    """Test Error: Truyền Struct Literal sai kiểu vào hàm"""
    source = """
    struct Rectangle { int w; int h; };
    
    void draw(Rectangle r) {}
    
    void testCallError() {
        draw({10, "20"});          // Error: Tham số thứ 2 mong đợi int, đưa vào string
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(StructLiteral({IntLiteral(10), StringLiteral('20')}))"


def test_091():
    """
    Test 1: Thân vòng for có block {}. 
    Hợp lệ vì block tạo scope mới, shadow biến a ở init.
    """
    source = """
    void testBlockScope() {
        for (int a = 0; a < 5; a++) { 
            int a = 5;  // Hợp lệ: Không bị Redeclared
        }
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_092():
    """
    Test 2: Thân vòng for chỉ là 1 câu lệnh (không có {}). 
    Theo TyC, single statement này VẪN thuộc một scope con mới, do đó shadow hợp lệ.
    """
    source = """
    void testSingleStmtScope() {
        for (int a = 0; a < 5; a++) 
            int a = 5;  // Hợp lệ: Không bị Redeclared
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_093():
    """
    Test 3: Chứng minh biến ở <init> nằm cùng scope với block chứa vòng for.
    Nếu khai báo lại biến đó SAU vòng for, sẽ bị dính lỗi Redeclared.
    """
    source = """
    void testInitLeak() {
        for (int a = 0; a < 5; a++) {
            // do nothing
        }
        int a = 10;  // Error: Redeclared(Variable, a) do 'a' từ init đã tồn tại ở scope này
    }
    """
    assert Checker(source).check_from_source() == "Redeclared(Variable, a)"

def test_094():
    """
    Test Valid: Suy luận kiểu thông qua Integer Literal Anchor.
    Biến 'value' được suy luận là int nhờ đứng chung phép cộng với hằng số nguyên 5.
    """
    source = """
    void valid4() {
        auto value;
        auto result = value + 5;  // value -> int, result -> int
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_095():
    """
    Test Error: Hai biến auto chưa biết kiểu nằm trong biểu thức nhị phân.
    Kiểu 'int c' KHÔNG lội ngược dòng vào trong biểu thức 'a * b' được.
    """
    source = """
    void mixed_decl() {
        auto a;
        auto b;
        int c = a * b;  // Error: TypeCannotBeInferred tại a * b
    }
    """
    # Trúng phóc format lỗi thầy đưa ra trong ví dụ
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(a), *, Identifier(b)))"

def test_096():
    """
    Test Valid: Biến auto đứng một mình làm đối số hàm.
    Được suy luận trực tiếp từ kiểu của tham số hàm (printInt nhận int).
    """
    source = """
    void valid6() {
        auto x;
        printInt(x);  // x -> int
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_097():
    """
    Test Error: Biểu thức chứa nhiều auto làm đối số hàm.
    Kiểu tham số của hàm KHÔNG lội ngược dòng vào từng toán hạng của 'x + y' được.
    """
    source = """
    void f(int m) {}
    
    void main(){
        auto x;
        auto y;
        f(x + y);      // Error: TypeCannotBeInferred tại x + y
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(x), +, Identifier(y)))"

def test_098():
    """
    Test Valid: Suy luận liên hoàn qua các phép gán đứng độc lập (single identifier).
    """
    source = """
    void testChain() {
        auto a;
        a = 10;       // a -> int
        auto b;
        b = a;        // b -> int (do a đã có kiểu)
        auto c = b;   // c -> int
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"


def test_099():
    """
    Test Error: Struct Literal bị sai kiểu của một thành viên bên trong (trong phép gán).
    Lỗi phải văng ra ở toàn bộ StructLiteral, không phải ở FloatLiteral.
    """
    source = """
    struct Point { 
        int x; 
        int y; 
    };

    void testAssign() {
        Point p;
        int a = 10;
        // Thành viên thứ hai là float (3.14), vi phạm khuôn của Point (cần int)
        p = {a, 3.14};  
    }
    """
    expected_error = "TypeMismatchInExpression(StructLiteral({Identifier(a), FloatLiteral(3.14)}))"
    assert Checker(source).check_from_source() == expected_error


def test_100():
    """
    Test Error: Struct Literal bị sai kiểu của một thành viên bên trong (trong khai báo).
    """
    source = """
    struct Point { 
        int x; 
        int y; 
    };

    void testDecl() {
        // Thành viên thứ nhất là string, vi phạm khuôn của Point (cần int)
        Point p = {"hello", 20};  
    }
    """
    expected_error = "TypeMismatchInExpression(StructLiteral({StringLiteral('hello'), IntLiteral(20)}))"
    assert Checker(source).check_from_source() == expected_error


def test_101():
    source= """
void main() {
    int a = 5;
    {
        auto a;
        auto b;
        b = 10;
    }
    float c = a + 3.1;
}
"""
    expected = "TypeCannotBeInferred(BlockStmt([VarDecl(auto, a), VarDecl(auto, b), ExprStmt(AssignExpr(Identifier(b) = IntLiteral(10)))]))"
    assert Checker(source).check_from_source() == expected

def test_102():
    """Test Error: Struct tự tham chiếu đến chính nó (Self-reference)"""
    source = """
    struct A { 
        A x;  // Error: A chưa hoàn thành khai báo nên chưa tồn tại
    };
    """
    assert Checker(source).check_from_source() == "UndeclaredStruct(A)"

def test_103():
    """Test Error: Biến dùng ở vế phải khi chưa khai báo xong vế trái"""
    source = """
    void main() {
        int x = x + 1; // Error: x ở vế phải chưa tồn tại trong scope
    }
    """
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(x)"

def test_104():
    """Test Valid: Khởi tạo biến từ biến cùng tên ở scope cha"""
    source = """
    void main() {
        int x = 10;
        {
            int x = x + 1; // Valid: x vế phải là 10 (scope cha), x vế trái là biến mới (scope con)
        }
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_105():
    """Test Valid: Đệ quy thông thường với hàm có kiểu rõ ràng"""
    source = """
    void foo() { 
        foo(); 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_106():
    """
    Test Error: Gọi đệ quy hàm auto trước khi có câu lệnh return xác định kiểu.
    Do hàm chạy tuần tự (single-pass), foo() lúc này vẫn trả về auto -> Không thể suy luận.
    """
    source = """
    foo() {
        int a = foo();  
        return 1;
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(VarDecl(IntType(), a = FuncCall(foo, [])))"

def test_107():
    """
    Câu 1: Toán tử không định đoạt được kiểu duy nhất (+, -)
    -x có thể là int hoặc float, nên không thể tự ý ép x thành int/float.
    """
    source = """
    void main() { 
        auto x; 
        -x; 
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(PrefixOp(-Identifier(x)))"

def test_108():
    """
    Câu 2: Suy luận từ ngữ cảnh bắt buộc (If/While/For/Switch)
    Ngữ cảnh If ép biểu thức bên trong phải là int.
    """
    source = """
    void main() { 
        auto x; 
        if (x) {
            int y = x + 5; // x đã là int
        } 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_109():
    """
    Câu 3: Suy luận ngược vào Struct Literal khi đã có khuôn
    A c = {a, b} -> Khuôn A ép a và b phải là int.
    """
    source = """
    struct A { int x; int y; }; 
    void main() { 
        auto a; 
        auto b; 
        A c = { a, b }; 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_110():
    """
    Câu 3: Member Access trên biến auto
    Không biết c là Struct nào nên không thể truy cập .x -> Lỗi ngay tại biểu thức MemberAccess.
    """
    source = """
    void main() { 
        int a; 
        auto c; 
        c.x = a; 
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(MemberAccess(Identifier(c).x))"

def test_111():
    """
    Câu 4: Mismatch bắn ra trước Inference do duyệt Bottom-up
    Biểu thức 1 + "abc" nằm ở lá (leaf) của cây AST, nó bị lỗi TypeMismatchInExpression
    trước khi cây AST kịp leo lên tới biến auto 'a'.
    """
    source = """
    void main() { 
        auto a = 1 + "abc"; 
    }
    """
    # Lưu ý: StringLiteral có dấu nháy đơn do hàm repr()
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(IntLiteral(1), +, StringLiteral('abc')))"

def test_112():
    source = """
void main() {
    int x = 0;
    x = "bad";
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(x) = StringLiteral('bad'))))"


def test_113():
    source = """
void main() {
    int a = 5;
    {
        auto a;
        auto b;
        b = 10;
    }
    float c = a + 3.1;
}
"""
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BlockStmt([VarDecl(auto, a), VarDecl(auto, b), ExprStmt(AssignExpr(Identifier(b) = IntLiteral(10)))]))"

def test_113():
    source = """
void main() {
    auto x;
    auto y;
    x = y;
}
"""
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(AssignExpr(Identifier(x) = Identifier(y)))"

def test_114():
    source = """
"""
    assert Checker(source).check_from_source() == "Static checking passed"


def testcase201():
    """Lỗi: Redeclared Struct in global scope"""
    source = """
struct Point {
    int x;
    int y;
};
struct Point {
    int z;
};
"""
    expected = "Redeclared(Struct, Point)"
    assert Checker(source).check_from_source() == expected


def testcase202():
    """Lỗi: Redeclared Function in global scope"""
    source = """
int add(int x, int y) {
    return x + y;
}
int add(int a, int b) {
    return a + b;
}
"""
    expected = "Redeclared(Function, add)"
    assert Checker(source).check_from_source() == expected


def testcase203():
    """Hợp lệ: Struct và Function có thể trùng tên do nằm ở hai namespace khác nhau"""
    source = """
struct foo {
    int x;
    int y;
};
int foo(int x, int y) {
    return x + y;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase204():
    """Lỗi: Redeclared Variable trong cùng một block"""
    source = """
void main() {
    int count = 10;
    int count = 20;
}
"""
    expected = "Redeclared(Variable, count)"
    assert Checker(source).check_from_source() == expected


def testcase205():
    """Lỗi: Redeclared Parameter"""
    source = """
int calculate(int x, float y, int x) {
    return x + y;
}
"""
    expected = "Redeclared(Parameter, x)"
    assert Checker(source).check_from_source() == expected


def testcase206():
    """Lỗi: Biến local sử dụng lại tên của tham số truyền vào hàm"""
    source = """
void func(int x) {
    int x = 10;
}
"""
    expected = "Redeclared(Variable, x)"
    assert Checker(source).check_from_source() == expected


def testcase207():
    """Lỗi: Các member trong cùng một struct bị trùng tên"""
    source = """
struct Point {
    int x;
    int x;
};
"""
    expected = "Redeclared(Member, x)"
    assert Checker(source).check_from_source() == expected


def testcase208():
    """Hợp lệ: Shadowing biến ở các block lồng nhau"""
    source = """
void example() {
    int value = 100;
    
    {
        int value = 200;
        {
            int value = 300;
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase209():
    """Hợp lệ: Khai báo lại biến ở các block khác nhau (không lồng nhau)"""
    source = """
void test() {
    int x = 10;
    {
        int y = 20;
    }
    int y = 30;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase210():
    """Lỗi: Sử dụng biến chưa được khai báo (Undeclared Variable)"""
    source = """
void example() {
    int result = undeclaredVar + 10;
}
"""
    expected = "UndeclaredIdentifier(undeclaredVar)"
    assert Checker(source).check_from_source() == expected

def testcase211():
    """Lỗi: Sử dụng biến trước khi khai báo trong cùng một scope"""
    source = """
void test() {
    int x = y + 5;  // Lỗi ở đây: y được dùng trước khi khai báo
    int y = 10;
}
"""
    expected = "UndeclaredIdentifier(y)"
    assert Checker(source).check_from_source() == expected


def testcase212():
    """Lỗi: Truy cập biến ngoài scope (khác hàm)"""
    source = """
void method1() {
    int localVar = 42;
}

void method2() {
    int value = localVar + 1;  // Lỗi: localVar không nằm trong scope của method2
}
"""
    expected = "UndeclaredIdentifier(localVar)"
    assert Checker(source).check_from_source() == expected


def testcase213():
    """Hợp lệ: Khai báo biến đúng thứ tự trước khi sử dụng"""
    source = """
void valid() {
    int x = 10;
    int y = x + 5;  // Hợp lệ
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase214():
    """Hợp lệ: Tham số (Parameter) được hiển thị và sử dụng trong toàn bộ thân hàm"""
    source = """
int calculate(int x, int y) {
    int result = x + y;  // Hợp lệ: x và y là tham số
    return result;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase215():
    """Hợp lệ: Sử dụng biến từ scope cha (enclosing scope)"""
    source = """
void nested() {
    int outer = 10;
    {
        int inner = outer + 5;  // Hợp lệ: outer nằm ở scope cha
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase216():
    """Lỗi: Undeclared Function - Gọi hàm hoàn toàn chưa được khai báo"""
    source = """
void main() {
    int result = calculate(5, 3);
}
"""
    expected = "UndeclaredFunction(calculate)"
    assert Checker(source).check_from_source() == expected


def testcase217():
    """Lỗi: Undeclared Function - Gọi hàm trước khi nó được khai báo (Top-down)"""
    source = """
void test() {
    int value = add(10, 20);  // Lỗi: add được khai báo bên dưới
}

int add(int x, int y) {
    return x + y;
}
"""
    expected = "UndeclaredFunction(add)"
    assert Checker(source).check_from_source() == expected


def testcase218():
    """Hợp lệ: Hàm được khai báo trước khi sử dụng"""
    source = """
int multiply(int x, int y) {
    return x * y;
}

void main() {
    int result = multiply(5, 3);  // Hợp lệ
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase219():
    """Hợp lệ: Sử dụng các hàm Built-in (được ngầm định khai báo sẵn)"""
    source = """
void example() {
    int x = readInt();        
    printInt(x);              
    float y = readFloat();    
    string s = readString();  
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase220():
    """Lỗi: Undeclared Struct - Sử dụng struct type trước khi khai báo"""
    source = """
void main() {
    Point p;  // Lỗi: Point chưa được định nghĩa ở thời điểm này
}

struct Point {
    int x;
    int y;
};
"""
    expected = "UndeclaredStruct(Point)"
    assert Checker(source).check_from_source() == expected

def testcase221():
    """Lỗi: Undeclared Struct - Sử dụng struct type trước khi nó được khai báo (khai báo nằm bên dưới)"""
    source = """
void test() {
    Person person; 
}

struct Person {
    string name;
    int age;
};
"""
    expected = "UndeclaredStruct(Person)"
    assert Checker(source).check_from_source() == expected


def testcase222():
    """Lỗi: Undeclared Struct - Một struct member sử dụng kiểu struct khác chưa được khai báo"""
    source = """
struct Address {
    string street;
    City city;  
};

struct City {
    string name;
};
"""
    expected = "UndeclaredStruct(City)"
    assert Checker(source).check_from_source() == expected


def testcase223():
    """Hợp lệ: Khai báo Struct trước khi sử dụng để định nghĩa biến"""
    source = """
struct Point {
    int x;
    int y;
};

void main() {
    Point p1;  
    Point p2 = {10, 20};  
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase224():
    """Hợp lệ: Struct member sử dụng một struct khác đã được khai báo trước đó"""
    source = """
struct Point {
    int x;
    int y;
};

struct Address {
    string street;
    Point location;  
};
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase225():
    """Lỗi: TypeCannotBeInferred - Phép cộng giữa hai biến auto chưa biết kiểu"""
    source = """
void example() {
    auto x;
    auto y;
    auto result = x + y;  
}
"""
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(x), +, Identifier(y)))"
    assert Checker(source).check_from_source() == expected


def testcase226():
    """Lỗi: TypeCannotBeInferred - Gán hai biến auto chưa biết kiểu cho nhau"""
    source = """
void test() {
    auto x;
    auto y;
    x = y;  
}
"""
    expected = "TypeCannotBeInferred(AssignExpr(Identifier(x) = Identifier(y)))"
    assert Checker(source).check_from_source() == expected


def testcase227():
    """Lỗi: TypeCannotBeInferred - Phụ thuộc vòng (Circular dependency) giữa các biến auto"""
    source = """
void circular() {
    auto a;
    auto b;
    a = b;  
}
"""
    expected = "TypeCannotBeInferred(AssignExpr(Identifier(a) = Identifier(b)))"
    assert Checker(source).check_from_source() == expected


def testcase228():
    """Lỗi: TypeCannotBeInferred - Phép toán quan hệ giữa hai biến auto chưa có kiểu"""
    source = """
void compare_autos() {
    auto x;
    auto y;
    int result = x < y;  
}
"""
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(x), <, Identifier(y)))"
    assert Checker(source).check_from_source() == expected


def testcase229():
    """Lỗi: TypeCannotBeInferred - Khai báo biến auto nhưng không bao giờ sử dụng để neo kiểu (Unused auto)"""
    source = """
void unused_auto() {
    auto x;
}  
"""
    expected = "TypeCannotBeInferred(BlockStmt([VarDecl(auto, x)]))"
    assert Checker(source).check_from_source() == expected


def testcase230():
    """Lỗi: TypeCannotBeInferred - Trả về một biến auto chưa có kiểu trong hàm (Inferred-return function)"""
    source = """
func() {
    auto x;
    return x;  
}
void main() {}
"""
    expected = "TypeCannotBeInferred(ReturnStmt(return Identifier(x)))"
    assert Checker(source).check_from_source() == expected


def testcase231():
    """Example 1: Hello World từ file tyc_specification.md"""
    source = """
void main() {
    printString("Hello, World!");
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase232():
    """Example 2: Simple Calculator từ file tyc_specification.md"""
    source = """
int add(int x, int y) {
    return x + y;
}

int multiply(int x, int y) {
    return x * y;
}

void main() {
    auto a = readInt();
    auto b = readInt();
    
    auto sum = add(a, b);
    auto product = multiply(a, b);
    
    printInt(sum);
    printInt(product);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase233():
    """Example 3: Loop with Conditions từ file tyc_specification.md"""
    source = """
void main() {
    auto n = readInt();
    auto i = 0;
    
    while (i < n) {
        printInt(i);
        ++i;
    }
    
    for (auto j = 0; j < n; ++j) {
        if (j % 2 == 0) {
            printInt(j);
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase234():
    """Example 4: Factorial Function (Đệ quy) từ file tyc_specification.md"""
    source = """
int factorial(int n) {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

void main() {
    auto num = readInt();
    auto result = factorial(num);
    printInt(result);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase235():
    """Example 5: Variable Declaration with Optional Initialization từ file tyc_specification.md"""
    source = """
void main() {
    // With auto and initialization
    auto x = readInt();
    auto y = readFloat();
    auto name = readString();
    
    // With auto without initialization
    auto sum;
    sum = x + y;              // sum: float (inferred from first usage - assignment)
    
    // With explicit type and initialization
    int count = 0;
    float total = 0.0;
    string greeting = "Hello, ";
    
    // With explicit type without initialization
    int i;
    float f;
    i = readInt();            // assignment to int
    f = readFloat();          // assignment to float
    
    printFloat(sum);
    printString(greeting);
    printString(name);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase236():
    """Example 6: Struct Usage từ file tyc_specification.md"""
    source = """
struct Point {
    int x;
    int y;
};

struct Person {
    string name;
    int age;
    float height;
};

void main() {
    // Struct variable declaration without initialization
    Point p1;
    p1.x = 10;
    p1.y = 20;
    
    // Struct variable declaration with initialization
    Point p2 = {30, 40};
    
    // Access and modify struct members
    printInt(p2.x);
    printInt(p2.y);
    
    // Struct assignment
    p1 = p2;  // Copy all members
    
    // Person struct usage
    Person person1 = {"John", 25, 1.75};
    printString(person1.name);
    printInt(person1.age);
    printFloat(person1.height);
    
    // Modify struct members
    person1.age = 26;
    person1.height = 1.76;
    
    // Using struct with auto
    auto p3 = p2;  // p3: Point (inferred from assignment)
    printInt(p3.x);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

from tests.utils import Checker

def testcase237():
    """Từ tyc_specification.md: Example with Inferred Return Type"""
    source = """
// Return type inferred as int
add(int x, int y) {
    return x + y;
}

// Return type inferred as float
multiply(float a, float b) {
    return a * b;
}

// Return type inferred as void (no return statement)
greet(string name) {
    printString("Hello, ");
    printString(name);
}

void main() {
    auto sum = add(3, 5);              // sum: int
    auto product = multiply(2.5, 3.0);  // product: float
    greet("World");
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase238():
    """Từ tyc-semantic_constraints_and_errors.md: Error compare_autos"""
    source = """
void compare_autos() {
    auto x;
    auto y;
    int result = x < y;  // TypeCannotBeInferred(BinaryOp(Identifier(x), <, Identifier(y)))
}
"""
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(x), <, Identifier(y)))"
    assert Checker(source).check_from_source() == expected


def testcase239():
    """Từ tyc-semantic_constraints_and_errors.md: Error string_mix"""
    source = """
void string_mix() {
    auto x;
    auto y;  // unused; mirrors reference test_066 — failure is on the next line’s initializer
    auto result = x + "hello";  // TypeCannotBeInferred(BinaryOp(Identifier(x), +, StringLiteral('hello')))
}
"""
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(x), +, StringLiteral('hello')))"
    assert Checker(source).check_from_source() == expected


def testcase240():
    """Từ tyc-semantic_constraints_and_errors.md: Error unused_auto"""
    source = """
void unused_auto() {
    auto x;
}  // TypeCannotBeInferred(BlockStmt([VarDecl(auto, x)]))
"""
    expected = "TypeCannotBeInferred(BlockStmt([VarDecl(auto, x)]))"
    assert Checker(source).check_from_source() == expected


def testcase241():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto inferred from assignment"""
    source = """
void valid2() {
    auto a;
    a = 10;        // Valid: type inferred as int from assignment (first usage)

    auto b;
    b = 3.14;      // Valid: type inferred as float from assignment (first usage)
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase242():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto inferred from expression / function return"""
    source = """
void valid3() {
    auto x;
    x = readInt();  // Valid: type inferred as int from function return type (first usage)

    auto y;
    int temp = 10;
    y = temp + 5;   // Valid: type inferred as int from expression (first usage)
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase243():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto with initialization from expression"""
    source = """
void valid5() {
    int a = 10;
    float b = 3.14;
    auto sum = a + b;  // Valid: type inferred as float from expression
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase244():
    """Từ tyc-semantic_constraints_and_errors.md: Error Non-int condition in while statement"""
    source = """
void whileError() {
    float f = 1.5;
    while (f) {  // Error: TypeMismatchInStatement at while statement
        printFloat(f);
    }
}
"""
    expected = "TypeMismatchInStatement(WhileStmt(while Identifier(f) do BlockStmt([ExprStmt(FuncCall(printFloat, [Identifier(f)]))])))"
    assert Checker(source).check_from_source() == expected


def testcase245():
    """Từ tyc-semantic_constraints_and_errors.md: Error Assignment type mismatch"""
    source = """
void assignmentError() {
    int x = 10;
    string text = "hello";
    float f = 3.14;
    
    x = text;    // Error: TypeMismatchInStatement at assignment
    text = x;    // Error: TypeMismatchInStatement at assignment
    f = x;       // Error: TypeMismatchInStatement at assignment (no int to float coercion in assignment)
}
"""
    # Lỗi sẽ bắt ngay tại câu lệnh gán đầu tiên bị sai: x = text;
    expected = "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(x) = Identifier(text))))"
    assert Checker(source).check_from_source() == expected


def testcase246():
    """Từ tyc-semantic_constraints_and_errors.md: Error Struct assignment type mismatch"""
    source = """
struct Point {
    int x;
    int y;
};

struct Person {
    string name;
    int age;
};

void structError() {
    Point p;
    Person person;
    p = person;  // Error: TypeMismatchInStatement at assignment
}
"""
    expected = "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(p) = Identifier(person))))"
    assert Checker(source).check_from_source() == expected

def testcase247():
    """Từ tyc-semantic_constraints_and_errors.md: Error returnError"""
    source = """
void returnError() {
    return 10;  // Error: TypeMismatchInStatement at return statement (void function cannot return value)
}
"""
    expected = "TypeMismatchInStatement(ReturnStmt(return IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected


def testcase248():
    """Từ tyc-semantic_constraints_and_errors.md: Error returnVoidError"""
    source = """
int returnVoidError() {
    return;  // Error: TypeMismatchInStatement at return statement (non-void function must return value)
}
"""
    expected = "TypeMismatchInStatement(ReturnStmt(return))"
    assert Checker(source).check_from_source() == expected


def testcase249():
    """Từ tyc-semantic_constraints_and_errors.md: Error switchError"""
    source = """
void switchError() {
    float f = 3.14;
    switch (f) {  // Error: TypeMismatchInStatement at switch statement
        case 1: break;
    }
}
"""
    expected = "TypeMismatchInStatement(SwitchStmt(switch Identifier(f) cases [CaseStmt(case IntLiteral(1): [BreakStmt()])]))"
    assert Checker(source).check_from_source() == expected


def testcase250():
    """Từ tyc-semantic_constraints_and_errors.md: Error arithmeticError"""
    source = """
void arithmeticError() {
    int x = 5;
    string text = "hello";
    
    int sum = x + text;     // Error: TypeMismatchInExpression at binary operation
    float result = x * text; // Error: TypeMismatchInExpression at binary operation
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(x), +, Identifier(text)))"
    assert Checker(source).check_from_source() == expected


def testcase251():
    """Từ tyc-semantic_constraints_and_errors.md: Error modulusError"""
    source = """
void modulusError() {
    float f = 3.14;
    int x = 10;
    
    int result = f % x;      // Error: TypeMismatchInExpression at binary operation (float % int)
    int result2 = x % f;     // Error: TypeMismatchInExpression at binary operation (int % float)
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(f), %, Identifier(x)))"
    assert Checker(source).check_from_source() == expected


def testcase252():
    """Từ tyc-semantic_constraints_and_errors.md: Error relationalError"""
    source = """
void relationalError() {
    int x = 10;
    string text = "hello";
    
    int result = x < text;   // Error: TypeMismatchInExpression at binary operation
    int equal = text == x;   // Error: TypeMismatchInExpression at binary operation
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(x), <, Identifier(text)))"
    assert Checker(source).check_from_source() == expected


def testcase253():
    """Từ tyc-semantic_constraints_and_errors.md: Error logicalError"""
    source = """
void logicalError() {
    float f = 3.14;
    int x = 10;
    
    int result = f && x;     // Error: TypeMismatchInExpression at binary operation
    int not = !f;            // Error: TypeMismatchInExpression at unary operation
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(f), &&, Identifier(x)))"
    assert Checker(source).check_from_source() == expected


def testcase254():
    """Từ tyc-semantic_constraints_and_errors.md: Error incrementError"""
    source = """
void incrementError() {
    float f = 3.14;
    ++f;                     // Error: TypeMismatchInExpression at unary operation
    f++;                     // Error: TypeMismatchInExpression at postfix operation
}
"""
    expected = "TypeMismatchInExpression(PrefixOp(++Identifier(f)))"
    assert Checker(source).check_from_source() == expected


def testcase255():
    """Từ tyc-semantic_constraints_and_errors.md: Error loopError (MustInLoop)"""
    source = """
void loopError() {
    break;     // Error: MustInLoop(break)
    continue;  // Error: MustInLoop(continue)
}
"""
    # Trình phân tích sẽ ném lỗi ngay khi bắt gặp break nằm ngoài vòng lặp
    expected = "MustInLoop(BreakStmt())"
    assert Checker(source).check_from_source() == expected


def testcase256():
    """Từ tyc-semantic_constraints_and_errors.md: Error conditionalError (MustInLoop)"""
    source = """
void conditionalError() {
    if (1) {
        break;     // Error: MustInLoop(break)
        continue;  // Error: MustInLoop(continue)
    }
}
"""
    expected = "MustInLoop(BreakStmt())"
    assert Checker(source).check_from_source() == expected

def testcase257():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto with initialization"""
    source = """
void valid1() {
    auto x = 10;         // Valid: type inferred as int from literal
    auto y = 3.14;       // Valid: type inferred as float from literal
    auto msg = "hello";  // Valid: type inferred as string from literal
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase258():
    """Từ tyc-semantic_constraints_and_errors.md: Valid one unknown auto + int literal"""
    source = """
void valid4() {
    auto value;
    auto result = value + 5;  // Valid: value inferred as int (other operand is IntLiteral 5)
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase259():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto inferred from function parameter"""
    source = """
void valid6() {
    auto x;
    printInt(x);  // Valid: type inferred as int from printInt(int) parameter type
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase260():
    """Từ tyc-semantic_constraints_and_errors.md: Error mixed_decl (declaring int c does not supply types for a and b)"""
    source = """
void mixed_decl() {
    auto a;
    auto b;
    int c = a * b;  // TypeCannotBeInferred(BinaryOp(Identifier(a), *, Identifier(b)))
}
"""
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(a), *, Identifier(b)))"
    assert Checker(source).check_from_source() == expected


def testcase261():
    """Từ tyc-semantic_constraints_and_errors.md: Error Return type mismatch"""
    source = """
int getValue() {
    return "invalid";  // Error: TypeMismatchInStatement at return statement
}

string getText() {
    return 42;  // Error: TypeMismatchInStatement at return statement
}
"""
    # Lỗi sẽ bắt ngay tại hàm đầu tiên getValue()
    expected = "TypeMismatchInStatement(ReturnStmt(return StringLiteral('invalid')))"
    assert Checker(source).check_from_source() == expected


def testcase262():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Proper type matching (Statement)"""
    source = """
struct Point {
    int x;
    int y;
};

void valid() {
    int x = 10;
    int y = 20;
    if (x < y) {  // Valid: condition is int
        x = y;    // Valid: both sides are int
    }
    
    Point p1 = {10, 20};
    Point p2 = {30, 40};
    p1 = p2;      // Valid: both sides are Point
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase263():
    """Từ tyc-semantic_constraints_and_errors.md: Error Increment/decrement on literal or expression"""
    source = """
void incrementOperandError() {
    int x = 5;
    ++5;                     // Error: TypeMismatchInExpression at unary operation (cannot increment literal)
    --(x + 1);               // Error: TypeMismatchInExpression at unary operation (cannot increment expression)
    (x + 2)++;               // Error: TypeMismatchInExpression at postfix operation (cannot increment expression)
}
"""
    expected = "TypeMismatchInExpression(PrefixOp(++IntLiteral(5)))"
    assert Checker(source).check_from_source() == expected


def testcase264():
    """Từ tyc-semantic_constraints_and_errors.md: Error Member access on non-struct"""
    source = """
struct Point {
    int x;
    int y;
};
void memberAccessError() {
    int x = 10;
    int value = x.member;    // Error: TypeMismatchInExpression at member access

    Point p = {10, 20};
    int invalid = p.z;       // Error: TypeMismatchInExpression at member access (z doesn't exist)
}
"""
    expected = "TypeMismatchInExpression(MemberAccess(Identifier(x).member))"
    assert Checker(source).check_from_source() == expected


def testcase265():
    """Từ tyc-semantic_constraints_and_errors.md: Error Function call argument type mismatch"""
    source = """
void process(int x) { }

void callError() {
    string text = "123";
    process(text);           // Error: TypeMismatchInExpression at function call
}
"""
    expected = "TypeMismatchInExpression(FuncCall(process, [Identifier(text)]))"
    assert Checker(source).check_from_source() == expected


def testcase266():
    """Từ tyc-semantic_constraints_and_errors.md: Error Assignment expression type mismatch"""
    source = """
void assignmentExpressionError() {
    int x = 10;
    string text = "hello";
    float f = 3.14;
    
    int result = (x = text) + 5;     // Error: TypeMismatchInExpression at assignment expression (int = string)
    int value = (x = f) + 3;         // Error: TypeMismatchInExpression at assignment expression (int = float)
}
"""
    expected = "TypeMismatchInExpression(AssignExpr(Identifier(x) = Identifier(text)))"
    assert Checker(source).check_from_source() == expected


def testcase267():
    """Từ tyc-semantic_constraints_and_errors.md: Error Non-int condition in if statement"""
    source = """
void conditionalError() {
    float x = 5.0;
    if (x) {  // Error: TypeMismatchInStatement at if statement
        printInt(1);
    }
    
    string message = "hello";
    if (message) {  // Error: TypeMismatchInStatement at if statement
        printString(message);
    }
}
"""
    # Bắt lỗi ở lệnh if đầu tiên bị sai kiểu
    expected = "TypeMismatchInStatement(IfStmt(if Identifier(x) then BlockStmt([ExprStmt(FuncCall(printInt, [IntLiteral(1)]))])))"
    assert Checker(source).check_from_source() == expected


def testcase268():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Assignment expression in expression context"""
    source = """
struct Point {
    int x;
    int y;
};
void assignmentExpressionValid() {
    int x;
    int y = (x = 5) + 7;  // Valid: assignment expression returns value of x (after assignment)
    // y = 12, x = 5
    
    int a;
    int b;
    int c;
    a = b = c = 10;  // Valid: right-associative chained assignment
    // All a, b, c are 10
    
    
    Point p;
    int result = (p.x = 5) + 3;  // Valid: member access assignment expression
    // result = 8, p.x = 5
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase269():
    """Từ tyc-semantic_constraints_and_errors.md: Error Function call argument type mismatch (arity)"""
    source = """
int add(int x, int y) {
    return x + y;
}

void callArgumentError() {
    int result = add(10);    // Error: TypeMismatchInExpression at function call (wrong number of arguments)
    int result2 = add(10, 20, 30);  // Error: TypeMismatchInExpression at function call (wrong number of arguments)
}
"""
    # Lỗi bắt tại lời gọi hàm đầu tiên bị thiếu tham số
    expected = "TypeMismatchInExpression(FuncCall(add, [IntLiteral(10)]))"
    assert Checker(source).check_from_source() == expected


# def testcase270():
#     """Từ tyc-semantic_constraints_and_errors.md: Error Assignment expression with invalid left-hand side"""
#     source = """
# void assignmentLeftHandSideError() {
#     int x = 5;
#     int y = (5 = x) + 3;             // Error: TypeMismatchInExpression at assignment expression (cannot assign to literal)
#     int z = ((x + 1) = 10) + 2;      // Error: TypeMismatchInExpression at assignment expression (cannot assign to expression)
# }
# """
#     expected = "TypeMismatchInExpression(AssignExpr(IntLiteral(5) = Identifier(x)))"
#     assert Checker(source).check_from_source() == expected


def testcase271():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Proper expression types"""
    source = """
struct Point {
    int x;
    int y;
};
void valid() {
    int x = 10;
    int y = 20;
    int sum = x + y;         // Valid: both int
    int compare = x < y;     // Valid: relational returns int
    int logic = x && y;      // Valid: logical returns int
    ++x;                     // Valid: increment on int
    
    
    
    Point p = {10, 20};
    int x_coord = p.x;       // Valid: member access
    
    // Valid: Assignment expression in expression context
    int a;
    int b = (a = 5) + 7;      // Valid: assignment expression returns value of a (5), b = 12
    
    // Valid: Chained assignment expression
    int c;
    int d;
    int e;
    c = d = e = 10;          // Valid: right-associative, all variables are 10
    
    // Valid: Member access assignment expression
    int result = (p.x = 15) + 5;  // Valid: assignment expression returns value of p.x (15), result = 20
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase272():
    """Từ tyc-semantic_constraints_and_errors.md: Error Continue in switch"""
    source = """
void switchError() {
    int x = 1;
    switch (x) {
        case 1:
            continue;  // Error: MustInLoop(continue) - continue not allowed in switch
            break;
    }
}
"""
    expected = "MustInLoop(ContinueStmt())"
    assert Checker(source).check_from_source() == expected


def testcase273():
    """Từ tyc-semantic_constraints_and_errors.md: Error Break/continue in function called from loop"""
    source = """
void helperMethod() {
    break;     // Error: MustInLoop(break) - different function scope
    continue;  // Error: MustInLoop(continue)
}

void loopWithCall() {
    for (auto i = 0; i < 10; ++i) {
        helperMethod();  // Method call doesn't transfer loop context
    }
}
"""
    expected = "MustInLoop(BreakStmt())"
    assert Checker(source).check_from_source() == expected


def testcase274():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Break/continue in loops"""
    source = """
void validLoops() {
    for (auto i = 0; i < 10; ++i) {
        if (i == 5) {
            break;     // Valid: in for loop
        }
        if (i % 2 == 0) {
            continue;  // Valid: in for loop
        }
        printInt(i);
    }
    
    auto j = 0;
    while (j < 10) {
        if (j == 3) {
            continue;  // Valid: in while loop
        }
        if (j == 8) {
            break;     // Valid: in while loop
        }
        printInt(j);
        ++j;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase275():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Break in switch"""
    source = """
void validSwitch() {
    int day = 2;
    switch (day) {
        case 1:
            printInt(1);
            break;     // Valid: break in switch
        case 2:
        case 3:
            printInt(2);
            break;     // Valid: break in switch
        default:
            printInt(0);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def testcase276():
    """Từ tyc-semantic_constraints_and_errors.md: Valid Nested loops"""
    source = """
void nestedLoops() {
    for (auto i = 0; i < 5; ++i) {
        for (auto j = 0; j < 5; ++j) {
            if (i == j) {
                continue;  // Valid: affects inner loop
            }
            if (j > 3) {
                break;     // Valid: breaks inner loop
            }
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected