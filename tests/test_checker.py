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

def test_11():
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


def test_12():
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


def test_13():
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


def test_14():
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


def test_15():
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


def test_16():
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


def test_17():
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

def test_18():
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


def test_19():
    """Từ tyc-semantic_constraints_and_errors.md: Valid one unknown auto + int literal"""
    source = """
void valid4() {
    auto value;
    auto result = value + 5;  // Valid: value inferred as int (other operand is IntLiteral 5)
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_20():
    """Từ tyc-semantic_constraints_and_errors.md: Valid auto inferred from function parameter"""
    source = """
void valid6() {
    auto x;
    printInt(x);  // Valid: type inferred as int from printInt(int) parameter type
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_21():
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


def test_22():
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


def test_23():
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


def test_24():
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


def test_25():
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


def test_26():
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


def test_27():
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


def test_28():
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


def test_29():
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


def test_30():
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


def test_31():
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
    c = d = e = 10;           // Valid: right-associative, all variables are 10
    
    // Valid: Member access assignment expression
    int result = (p.x = 15) + 5;  // Valid: assignment expression returns value of p.x (15), result = 20
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_32():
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


def test_33():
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


def test_34():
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


def test_35():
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


def test_36():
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

def test_40():
    source = """
    void m() {
        auto x = 10;   
        auto y = 3.14;
        auto msg = "luv u <3"; 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_41():
    source = """
    void m() {
        auto a;
        a = 10;      

        auto b;
        b = 3.14;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_42():
    source = """
    void m() {
        auto x;
        x = readInt(); 

        auto y;
        int z = 10;
        y = z + 5;  
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_43():
    source = """
    void m() {
        auto x;
        auto y = x + 5;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_44():
    source = """
    void m() {
        int a = 10;
        float b = 3.14;
        auto c = a + b; 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_45():
    source = """
    void m() {
        auto x;
        printInt(x); 
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_46():
    source = """
    void m(){
        auto a;
        int b = a;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_47():
    source = """
    void m(){
        auto a = {"i luv u", 100}; 
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(VarDecl(auto, a = StructLiteral({StringLiteral('i luv u'), IntLiteral(100)})))"

def test_48():
    source = """
    struct Moi{ int moi; };
    void m(){
        Moi Moi;
        auto moi = Moi;
        auto m = moi.moi;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_49():
    source = """
    struct Moi{ int moi; };
    Moi Moi(){}

    void moi(){
        auto moi = Moi();
        auto m = moi.moi;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_50():
    source = """
    struct Moi{ int moi; };
    Moi Moi(Moi Moi){}

    void moi(){
        auto Moi;
        auto moi;
        moi = Moi(Moi);
        moi.moi = Moi.moi;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_51():
    source = """
    struct Uia { float uia; };
    Uia Uia(){}
    Uia uia(){
        auto Uia;
        Uia = Uia();
        return Uia;
    }
    void UIA(){
        auto uia_res = uia();
        auto Uia_val = uia_res.uia;
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_52():
    source = """
    void m(){
        auto a;
        {
            a = 5;
        }
    }
    """
    assert Checker(source).check_from_source() == "Static checking passed"

def test_53():
    source = """
    void m(){
        auto c;
        {
            float c;
        }
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BlockStmt([VarDecl(auto, c), BlockStmt([VarDecl(FloatType(), c)])]))"

def test_54():
    source = """
    struct Moew{};
    void moew_func(){
        Moew Moew;
        auto moew_var;
        auto moe = moew_var + Moew;
    }
    """
    assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(moew_var), +, Identifier(Moew)))"

def test_55():
    source = """
void foo() {
    int x = 1;
    switch (x) {
        case - 1:
        case 1 + 2:
        case - 2:
        case 1 || 2 * 3 / 5 + 4:

    }
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"

def test_56():
    source = """
    void m(){
        auto a = a;
    }
    """
    assert Checker(source).check_from_source() == "UndeclaredIdentifier(a)"

def test_57():
    source = """
    void m() {
        int x = 5;
        string text = "hello";
        int sum = x + text;     
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), +, Identifier(text)))"

def test_58():
    source = """
    void m() {
        float f = 3.14;
        int x = 10;
        int result = f % x;    
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(f), %, Identifier(x)))"

def test_59():
    source = """
    void m() {
        int x = 10;
        string text = "hello";
        int result = x < text;
    }
    """
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(BinaryOp(Identifier(x), <, Identifier(text)))"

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
    expected = "TypeCannotBeInferred(BinaryOp(Identifier(n), *, FuncCall(badFactorial, [BinaryOp(Identifier(n), -, IntLiteral(1))])))"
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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(x) cases [CaseStmt(case Identifier(id): [BreakStmt()])]))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(x) cases [CaseStmt(case BinaryOp(Identifier(a), +, Identifier(b)): [BreakStmt()])]))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(x) cases [CaseStmt(case FuncCall(getVal, []): [BreakStmt()])]))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(x) cases [CaseStmt(case AssignExpr(Identifier(a) = IntLiteral(2026)): [BreakStmt()])]))"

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
    assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch Identifier(x) cases [CaseStmt(case FloatLiteral(3.14): [BreakStmt()])]))"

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

# def test_101():

#     source = """
#     void whileError() {
#         int x = 10;
#         string text = "hello";
#         x = text;
#     }
#     """

#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(ExprStmt(AssignExpr(Identifier(x) = Identifier(text))))"

# def test_101():

#     source = """
#     void whileError() {
#         int x;
#         auto b;
#         x = b;
#     }
#     """
#     assert Checker(source).check_from_source() == "Static checking passed"

# def test_102():

#     source = """
#     void whileError() {
#         int x;
#         auto b;
#         b = x;
#         auto a;
#         int c = a;
#     }
#     """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(IntType(), c = Identifier(a)))"

# def test_169():
#     source = """
#     void main() {
#         int a; int b;
#         if (1) int a = b;
#     }
#     """
#     assert Checker(source).check_from_source() == "Static checking passed"

# def test_145():
#     source = """
#     void main(){
#         switch(1 || 2){case 1.0: }
#     }
#     """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch BinaryOp(IntLiteral(1), ||, IntLiteral(2)) cases [CaseStmt(case FloatLiteral(1.0): [])]))"

# def test_165():
#     source = """
# void main() {
#     int a = 5 == 3;
#     int b = 5.0 > 3;
# }
# """
#     assert Checker(source).check_from_source() == "Static checking passed"

# def test_194():
#     source = """
# void getValue() {
#     return ;
# }

# void main() {
#     int x = getValue();
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(IntType(), x = FuncCall(getValue, [])))"

# def test_227():
#     source = """
# void main() {
#     auto b;
#     int c = b > 2;
# }
# """
#     assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(b), >, IntLiteral(2)))"

# def test_234():
#     source = """
# void main() {
#     auto a;
#     ++ a;
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(FloatType(), b = Identifier(a)))"

# def test_240():
#     source = """
# void main() {
#     auto a; auto b;
#     a = 1;
#     a + b;
# }
# """
#     assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(a), +, Identifier(b)))"

# def test_241():
#     source = """
# void main() {
#     auto a;
#     a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeCannotBeInferred(ExprStmt(Identifier(a)))"

# def test_242():
#     source = """
# void main(){

# auto a; auto b;

# a=1;

# a+b;

# }
# """
#     assert Checker(source).check_from_source() == "TypeCannotBeInferred(BinaryOp(Identifier(a), +, Identifier(b)))"


# def test_241():
#     source = """
# void main() {
#     auto a;
#     a ++;
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(FloatType(), b = Identifier(a)))"


# def test_248():
#     source = """
# void main() {
#     auto a;
#     if (a) {}
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(FloatType(), b = Identifier(a)))"

# def test_249():
#     source = """
# void main() {
#     auto a;
#     while (a) {}
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(FloatType(), b = Identifier(a)))"

# def test_254():
#     source = """
# void main() {
#     for (auto a;;) {float b = a;}

# }
# """
#     assert Checker(source).check_from_source() == "Static checking passed"


# def test_255():
#     source = """
# void main() {
#     auto a;
#     switch (a){}
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(VarDecl(FloatType(), b = Identifier(a)))"

# def test_256():
#     source = """
# void main() {
#     auto a;
#     switch (1){case a:}
#     float b = a;
# }
# """
#     assert Checker(source).check_from_source() == "TypeMismatchInStatement(SwitchStmt(switch IntLiteral(1) cases [CaseStmt(case Identifier(a): [])]))"

# def test_269():
#     source = """
# void unused_auto() {
#     switch (1) {
#         case 1:
#             auto c;
#     }
# }
# """
#     assert Checker(source).check_from_source() == "TypeCannotBeInferred(SwitchStmt(switch IntLiteral(1) cases [CaseStmt(case IntLiteral(1): [VarDecl(auto, c)])]))"

def test_309():
    source = """
struct Point {
    int x;
    int y;
};

void foo() {
    Point p = {10};
}
"""
    assert Checker(source).check_from_source() == "TypeMismatchInExpression(StructLiteral({IntLiteral(10)}))"

def test_227():
    source = """
void main() {
    auto b;
    int c = b;
}
"""
    assert Checker(source).check_from_source() == "Static checking passed"