"""
AST Generation test cases for TyC compiler.
TODO: Implement 100 test cases for AST generation
"""

import pytest
from tests.utils import ASTGenerator
from src.utils.nodes import *

def testcase_01():
    source = """
struct Point {
    int x;
    int y;
};
"""
    expected = Program([StructDecl("Point", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")])])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_02():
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
    expected = Program([
        FuncDecl(
            IntType(),
            "add",
            [Param(IntType(), "x"), Param(IntType(), "y")],
            BlockStmt([
                ReturnStmt(
                    BinaryOp(Identifier("x"), "+", Identifier("y"))
                )
            ])
        ),
        FuncDecl(
            IntType(),
            "multiply",
            [Param(IntType(), "x"), Param(IntType(), "y")],
            BlockStmt([
                ReturnStmt(
                    BinaryOp(Identifier("x"), "*", Identifier("y"))
                )
            ])
        ),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(None, "a", FuncCall("readInt", [])),
                VarDecl(None, "b", FuncCall("readInt", [])),
                VarDecl(None, "sum", FuncCall("add", [Identifier("a"), Identifier("b")])),
                VarDecl(None, "product", FuncCall("multiply", [Identifier("a"), Identifier("b")])),
                ExprStmt(FuncCall("printInt", [Identifier("sum")])),
                ExprStmt(FuncCall("printInt", [Identifier("product")]))
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_03():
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
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(None, "n", FuncCall("readInt", [])),
                VarDecl(None, "i", IntLiteral(0)),
                WhileStmt(
                    BinaryOp(Identifier("i"), "<", Identifier("n")),
                    BlockStmt([
                        ExprStmt(FuncCall("printInt", [Identifier("i")])),
                        ExprStmt(PrefixOp("++", Identifier("i")))
                    ])
                ),
                ForStmt(
                    VarDecl(None, "j", IntLiteral(0)),
                    BinaryOp(Identifier("j"), "<", Identifier("n")),
                    PrefixOp("++", Identifier("j")),
                    BlockStmt([
                        IfStmt(
                            BinaryOp(
                                BinaryOp(Identifier("j"), "%", IntLiteral(2)),
                                "==",
                                IntLiteral(0)
                            ),
                            BlockStmt([
                                ExprStmt(FuncCall("printInt", [Identifier("j")]))
                            ]),
                            None
                        )
                    ])
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_04():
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
    expected = Program([
        FuncDecl(
            IntType(),
            "factorial",
            [Param(IntType(), "n")],
            BlockStmt([
                IfStmt(
                    BinaryOp(Identifier("n"), "<=", IntLiteral(1)),
                    BlockStmt([
                        ReturnStmt(IntLiteral(1))
                    ]),
                    BlockStmt([
                        ReturnStmt(
                            BinaryOp(
                                Identifier("n"),
                                "*",
                                FuncCall(
                                    "factorial",
                                    [BinaryOp(Identifier("n"), "-", IntLiteral(1))]
                                )
                            )
                        )
                    ])
                )
            ])
        ),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(None, "num", FuncCall("readInt", [])),
                VarDecl(None, "result", FuncCall("factorial", [Identifier("num")])),
                ExprStmt(FuncCall("printInt", [Identifier("result")]))
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_05():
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
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(None, "x", FuncCall("readInt", [])),
                VarDecl(None, "y", FuncCall("readFloat", [])),
                VarDecl(None, "name", FuncCall("readString", [])),

                VarDecl(None, "sum", None),
                ExprStmt(
                    AssignExpr(
                        Identifier("sum"),
                        BinaryOp(Identifier("x"), "+", Identifier("y"))
                    )
                ),

                VarDecl(IntType(), "count", IntLiteral(0)),
                VarDecl(FloatType(), "total", FloatLiteral(0.0)),
                VarDecl(StringType(), "greeting", StringLiteral("Hello, ")),

                VarDecl(IntType(), "i", None),
                VarDecl(FloatType(), "f", None),
                ExprStmt(
                    AssignExpr(Identifier("i"), FuncCall("readInt", []))
                ),
                ExprStmt(
                    AssignExpr(Identifier("f"), FuncCall("readFloat", []))
                ),

                ExprStmt(FuncCall("printFloat", [Identifier("sum")])),
                ExprStmt(FuncCall("printString", [Identifier("greeting")])),
                ExprStmt(FuncCall("printString", [Identifier("name")]))
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_06():
    source = """
    void 
      main  (   ) 
    {       }
    """
    expected = Program([FuncDecl(VoidType(), "main", [], BlockStmt([]))])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_07():
    source = """
    /* Header comment */
    struct /* This is an inline comment */ A { 
        int x; // This is a line comment
    }; 
    // Comment between decls
    void main() { /* empty */ }
    """
    expected = Program([StructDecl("A", [MemberDecl(IntType(), "x")]), FuncDecl(VoidType(), "main", [], BlockStmt([]))])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_08():
    """
    Struct rỗng.
    """
    source = """
    struct Empty {}; 
    void main() {}
    """
    expected = Program([StructDecl("Empty", []), FuncDecl(VoidType(), "main", [], BlockStmt([]))])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_09():
    """
    Struct chứa đủ các kiểu dữ liệu cho phép.
    """
    source = """
    struct AllTypes {
        int a;
        float b;
        string str;
    };
    void main() {
    }
    """
    expected = Program([
        StructDecl("AllTypes",[MemberDecl(IntType(), "a"), MemberDecl(FloatType(), "b"), MemberDecl(StringType(), "str")] ),
        FuncDecl(VoidType(), "main", [], BlockStmt([]))
        ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_10():
    """
    Thành viên của struct là một struct khác.
    """
    source = """
    struct Point { 
        int x; 
        int y; 
    };
    struct Line { 
        Point p1; 
        Point p2; 
    };
    void main() {
    }
    """
    expected = Program([
        StructDecl("Point", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        StructDecl("Line", [MemberDecl(StructType("Point"), "p1"), MemberDecl(StructType("Point"), "p2")]),
        FuncDecl(VoidType(), "main", [], BlockStmt([]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_11():
    """
    Hàm không có kiểu trả về.
    """
    source = """
    myFunc(int x) {
        return x;
    }
    void main() {
        myFunc(3);
    }
    """
    expected = Program([
        FuncDecl(None, "myFunc", [Param(IntType(), "x")], BlockStmt([ReturnStmt(Identifier("x"))])),
        FuncDecl(VoidType(), "main", [], BlockStmt([ExprStmt(FuncCall("myFunc", [IntLiteral(3)]))]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_12():
    source = """
    struct Point {
        int x;
        int y;
        float z;
    };

    struct Transform {
        Point position;
        Point rotation;
        float scale;
    };

    void processGameEntity(
        int frameIndex
    ) {
        int internalId = frameIndex;
        float status;
    }


    void initializeSystem(Transform meta, int bufferSize) {
        return;
    }

    void main() {
        int startSignal = 1;
    }
    """
    
    expected = Program([
        StructDecl("Point",[
            MemberDecl(IntType(), "x"), 
            MemberDecl(IntType(), "y"), 
            MemberDecl(FloatType(), "z")
        ]),
        StructDecl("Transform",[
            MemberDecl(StructType("Point"), "position"),
            MemberDecl(StructType("Point"), "rotation"),
            MemberDecl(FloatType(), "scale")
        ]),
        FuncDecl(VoidType(), "processGameEntity",[Param(IntType(), "frameIndex")], 
            BlockStmt([
                VarDecl(IntType(), "internalId", Identifier("frameIndex")), 
                VarDecl(FloatType(), "status")
            ])
        ),
        FuncDecl(VoidType(), "initializeSystem",[
            Param(StructType("Transform"), "meta"), 
            Param(IntType(), "bufferSize")
        ], 
            BlockStmt([ReturnStmt(None)])
        ),
        FuncDecl(VoidType(), "main",[], 
            BlockStmt([
                VarDecl(IntType(), "startSignal", IntLiteral(1))
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_13():
    """
    Hàm void không tham số.
    """
    source = """
    // ==========================================
    // SYSTEM INITIALIZATION MODULE
    // ==========================================
    
    void clearHardwareCache() {
        // Hàm trống để kiểm tra trình phân tích cú pháp
    }

    void resetGlobalState() {
        return;
    }

    void performDeepValidation() {
        {
            {
                // Khối lệnh lồng nhau rỗng
            }
        }
        return;
    }

    /* * Kiểm tra hàng loạt các hàm void liên tiếp
     * để đảm bảo Parser không bị tràn bộ đệm hoặc lệch token
     */
    void service_reboot_alpha() {}
    void service_reboot_beta() { return; }
    void service_reboot_gamma() {}
    void service_reboot_delta() {
        { }
    }

    void main() {
        // Entry point
    }

    void finalize_system_shutdown_sequence_final_v3() {
        return;
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "clearHardwareCache", [], BlockStmt([])),
        FuncDecl(VoidType(), "resetGlobalState", [], BlockStmt([ReturnStmt(None)])),
        FuncDecl(VoidType(), "performDeepValidation", [],
                 BlockStmt([BlockStmt([BlockStmt([])]), ReturnStmt(None)])
                ),
        FuncDecl(VoidType(), "service_reboot_alpha", [], BlockStmt([])),
        FuncDecl(VoidType(), "service_reboot_beta", [], BlockStmt([ReturnStmt(None)])),
        FuncDecl(VoidType(), "service_reboot_gamma", [], BlockStmt([])),
        FuncDecl(VoidType(), "service_reboot_delta", [], BlockStmt([BlockStmt([])])),
        FuncDecl(VoidType(), "main", [], BlockStmt([])),
        FuncDecl(VoidType(), "finalize_system_shutdown_sequence_final_v3", [], BlockStmt([ReturnStmt(None)]))
        
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)      

def testcase_14():
    """
    Hàm trả về kiểu Struct.
    """
    source = """
    struct Box { int size; };
    Box createBox() {
        Box b = {10};
        return b;
    }
    void main() {}
    """
    expected = Program([
        StructDecl("Box", [MemberDecl(IntType(), "size")]),
        FuncDecl(StructType("Box"), "createBox", [],
                 BlockStmt([VarDecl(StructType("Box"), "b", StructLiteral([IntLiteral(10)])), ReturnStmt(Identifier("b"))])
                 ),
        FuncDecl(VoidType(), "main", [], BlockStmt([]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected) 

def testcase_15():
    """
    Khai báo biến 'auto' KHÔNG khởi tạo.
    """
    source = """
    struct Resource {
        int id;
        float weight;
    };

    struct Manager {
        int capacity;
    };

    void main() {
        int baseValue = 100;
        float multiplier = 1.5;
        
        auto unknown;
        auto secondaryVar;
        
        unknown = 5;
        secondaryVar = 10.5;

        Resource res;
        Manager mng;
        
        auto finalStatus;
        finalStatus = 1;
    }
    """
    expected = Program([
        StructDecl("Resource", [MemberDecl(IntType(), "id"), MemberDecl(FloatType(), "weight")]),
        StructDecl("Manager", [MemberDecl(IntType(), "capacity")]),
        FuncDecl(VoidType(), "main", [],
                 BlockStmt([
                    VarDecl(IntType(), "baseValue", IntLiteral(100)),
                    VarDecl(FloatType(), "multiplier", FloatLiteral(1.5)),
                    VarDecl(None, "unknown"),
                    VarDecl(None, "secondaryVar"),
                    ExprStmt(
                        AssignExpr(Identifier("unknown"), IntLiteral(5))
                    ),
                    ExprStmt(
                        AssignExpr(Identifier("secondaryVar"), FloatLiteral(10.5))
                    ),
                    VarDecl(StructType("Resource"), "res"),
                    VarDecl(StructType("Manager"), "mng"),
                    VarDecl(None, "finalStatus"),
                    ExprStmt(
                        AssignExpr(Identifier("finalStatus"), IntLiteral(1))
                    )
                 ]))

    ])
    assert str(ASTGenerator(source).generate()) == str(expected) 

def testcase_16():
    """
    Khai báo biến Struct có và không khởi tạo.
    """
    source = """
    struct Vector { int x; int y; };
    void main() {
        Vector v1;
        Vector v2 = {1, 2};
    }
    """
    expected = Program([
        StructDecl("Vector", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        FuncDecl(VoidType(), "main", [],
                 BlockStmt([
                    VarDecl(StructType("Vector"), "v1"),
                    VarDecl(StructType("Vector"), "v2", StructLiteral([IntLiteral(1), IntLiteral(2)]))
                 ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected) 

def testcase_17():
    """
    Khai báo biến lồng trong nhiều tầng Block Statement và cấu trúc dữ liệu.
    """
    source = """
    struct Vector3 {
        float x;
        float y;
        float z;
    };

    struct Entity {
        int id;
        Vector3 position;
    };

    void main() {
        int systemStatus = 200;
        Entity player;

        {
            int levelOffset = 10;
            auto basePower = 100.5;
            
            {
                int multiplier = 2;
                float tempEffect = 1.5e-2;
                auto calculatedValue = (basePower * multiplier) + levelOffset;
                
                {
                    string scopeLabel = "Deeply Nested Block";
                    auto finalMetric = systemStatus + calculatedValue;
                }
            }

            int postNestedVar = 0;
        }

        float exitCode = 0.0;
    }
    """
    expected = Program([
        StructDecl("Vector3", [MemberDecl(FloatType(), "x"), MemberDecl(FloatType(), "y"), MemberDecl(FloatType(), "z")]),
        StructDecl("Entity", [MemberDecl(IntType(), "id"), MemberDecl(StructType("Vector3"), "position")]),
        FuncDecl(VoidType(), "main", [],
                BlockStmt([
                    VarDecl(IntType(), "systemStatus", IntLiteral(200)),
                    VarDecl(StructType("Entity"), "player"),
                    BlockStmt([
                        VarDecl(IntType(), "levelOffset", IntLiteral(10)),
                        VarDecl(None, "basePower", FloatLiteral(100.5)),
                        BlockStmt([
                            VarDecl(IntType(), "multiplier", IntLiteral(2)),
                            VarDecl(FloatType(), "tempEffect", FloatLiteral(1.5e-2)),
                            VarDecl(None, "calculatedValue",
                                BinaryOp(BinaryOp(Identifier("basePower"), "*", Identifier("multiplier")), "+", Identifier("levelOffset"))
                            ),
                            BlockStmt([
                                VarDecl(StringType(), "scopeLabel", StringLiteral("Deeply Nested Block")),
                                VarDecl(None, "finalMetric", BinaryOp(Identifier("systemStatus"), "+", Identifier("calculatedValue")))
                            ])
                        ]),
                        VarDecl(IntType(), "postNestedVar", IntLiteral(0))

                    ]),
                    VarDecl(FloatType(), "exitCode", FloatLiteral(0.0))
                ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_18():
    """
    Nested Blocks (Block lồng nhau cực sâu và phức tạp).
    """
    source = """
    struct NestedData {
        int value;
    };
    void main() {
        {
            {
                {
                    {
                        {
                            {
                                int extremeDepth = 99;
                                {
                                    // Empty deep block
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    """
    expected = Program([
        StructDecl("NestedData", [MemberDecl(IntType(), "value")]),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            BlockStmt([
                BlockStmt([
                    BlockStmt([
                        BlockStmt([
                            BlockStmt([
                                BlockStmt([
                                    VarDecl(IntType(), "extremeDepth", IntLiteral(99)),
                                    BlockStmt([])
                                ])
                            ])
                        ])
                    ])
                ])
            ])
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_19():
    """
    Block rỗng (Empty Block) trong nhiều ngữ cảnh điều khiển.
    """
    source = """
    struct Signal {
        int id;
    };

    void main() {
        int timeout = 100;

        while (timeout) {
            {
                {}
            }
            timeout = 0;
        }

        if (1) {} 
        else if (0) {
            {}
        } 
        else {
            {
                {
                    // Nhiều tầng block rỗng
                }
            }
        }
    }
    """
    expected = Program([
        StructDecl("Signal", [MemberDecl(IntType(), "id")]),
        FuncDecl(VoidType(), "main", [],
                BlockStmt([
                    VarDecl(IntType(), "timeout", IntLiteral(100)),
                    WhileStmt(Identifier("timeout"), BlockStmt([
                        BlockStmt([
                            BlockStmt([])
                        ]),
                        ExprStmt(
                            AssignExpr(Identifier("timeout"), IntLiteral(0))
                        )
                    ])),
                    IfStmt(IntLiteral(1),
                           BlockStmt([]), 
                           IfStmt(
                               IntLiteral(0),
                               BlockStmt([
                                   BlockStmt([])
                               ]),
                               BlockStmt([
                                   BlockStmt([
                                       BlockStmt([])
                                   ])
                               ])
                           ))
                ]))

    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_20():
    """
    Khai báo biến với biểu thức khởi tạo phức tạp.
    """
    source = """
    void main() {
        int x = (1 + 2) * 3 % 4;
        auto flag = (x > 0) || (x != 1) && !0;
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", BinaryOp(
                BinaryOp(
                    BinaryOp(IntLiteral(1), "+", IntLiteral(2)), 
                    "*", 
                    IntLiteral(3)
                ),
                "%",
                IntLiteral(4)
            )),
            VarDecl(None, "flag", BinaryOp(
                BinaryOp(Identifier("x"), ">", IntLiteral(0)),
                "||",
                BinaryOp(
                    BinaryOp(Identifier("x"), "!=", IntLiteral(1)),
                    "&&",
                    PrefixOp("!", IntLiteral(0))
                ),
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_21():
    """
    Chuỗi gán liên tiếp trong khai báo
    """
    source = """
    struct Vector3 {
        float x;
        float y;
        float z;
    };

    struct PhysicsState {
        Vector3 gravity;
        int velocity;
        int acceleration;
        int mass;
    };

    void updateSystem(int factor) {
        int temp;
        temp = factor;
    }

    void main() {
        int a;
        int b;
        int c;
        int d;
        int e;

        // Chuỗi gán liên tiếp cực dài để kiểm tra tính đệ quy của Expression
        int initialValue = a = b = c = d = e = 100;

        PhysicsState state;
        auto currentPower = a;

        updateSystem(initialValue);
    }
    """
    expected = Program([
        StructDecl("Vector3", [MemberDecl(FloatType(), "x"), MemberDecl(FloatType(), "y"), MemberDecl(FloatType(), "z")]),
        StructDecl("PhysicsState", [MemberDecl(StructType("Vector3"), "gravity"), MemberDecl(IntType(), "velocity"), MemberDecl(IntType(), "acceleration"), MemberDecl(IntType(), "mass")]),
        FuncDecl(VoidType(), "updateSystem", [Param(IntType(), "factor")], BlockStmt([
            VarDecl(IntType(), "temp"),
            ExprStmt(
                AssignExpr(Identifier("temp"), Identifier("factor"))
            )
        ]    
        )),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "a"),
            VarDecl(IntType(), "b"),
            VarDecl(IntType(), "c"),
            VarDecl(IntType(), "d"),
            VarDecl(IntType(), "e"),
            VarDecl(IntType(), "initialValue",
                    AssignExpr(Identifier("a"), 
                        AssignExpr(Identifier("b"), 
                            AssignExpr(Identifier("c"), 
                                AssignExpr(Identifier("d"), 
                                    AssignExpr(Identifier("e"), IntLiteral(100))
                                )
                            )
                        )
                    )
                    ),
            VarDecl(StructType("PhysicsState"), "state"),
            VarDecl(None, "currentPower", Identifier("a")),
            ExprStmt(
                FuncCall("updateSystem", [Identifier("initialValue")])
            )
        ]))
        
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_22():
    """
    Khai báo biến shadowing.
    """
    source = """
    void main() {
        int x = 1;
        {
            float x = 2.0;
            {
                string x = "deep";
            }
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", IntLiteral(1)),
            BlockStmt([
                VarDecl(FloatType(), "x", FloatLiteral(2.0)),
                BlockStmt([
                    VarDecl(StringType(), "x", StringLiteral("deep"))
                ])
            ])
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_23():
    """
    Sử dụng kiểu dữ liệu chưa định nghĩa.
    """
    source = """
    void establishLink(int id) {
        return;
    }

    void main() {
        ExternalService service;
        UndefinedBuffer buffer;
        
        {
            CustomHandler handler;
        }

        establishLink(defaultTimeout);
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "establishLink", [Param(IntType(), "id")], BlockStmt([
            ReturnStmt(None)
        ])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("ExternalService"), "service"),
            VarDecl(StructType("UndefinedBuffer"), "buffer"),
            BlockStmt([
                VarDecl(StructType("CustomHandler"), "handler")
            ]),
            ExprStmt(
                FuncCall("establishLink", [Identifier("defaultTimeout")])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_24():
    """
    If đơn giản với Block statement.
    """
    source = """
    void main() {
        if (x > 0) {
            printInt(x);
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            IfStmt(BinaryOp(Identifier("x"), ">", IntLiteral(0)), BlockStmt([
                ExprStmt(
                    FuncCall("printInt", [Identifier("x")])
                )
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_25():
    """
    Cấu trúc If-Else đầy đủ với logic lồng nhau và biểu thức phức tạp.
    """
    source = """
    void main() {
        int x = 0;
        int y = 0;
        float intensity = 0.85;

        if (intensity != 0) {
            if (intensity > 0.5) 
                x = 100;
            else 
                x = 0;
        } else {
            x = -1;
        }

        if (x == 100)
            if (y == 0) y = 1; else y = 2; // Cấu trúc rút gọn không dùng block
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", IntLiteral(0)),
            VarDecl(IntType(), "y", IntLiteral(0)),
            VarDecl(FloatType(), "intensity", FloatLiteral(0.85)),

            IfStmt(BinaryOp(Identifier("intensity"), "!=", IntLiteral(0)), BlockStmt([
                IfStmt(BinaryOp(Identifier("intensity"), ">", FloatLiteral(0.5)), 
                       ExprStmt(AssignExpr(Identifier("x"), IntLiteral(100))), 
                       ExprStmt(AssignExpr(Identifier("x"), IntLiteral(0)))),
            ]), BlockStmt([
                ExprStmt(AssignExpr(Identifier("x"), PrefixOp("-", IntLiteral(1))))
            ])),
            
            IfStmt(
                BinaryOp(Identifier("x"), "==", IntLiteral(100)),
                IfStmt(
                    BinaryOp(Identifier("y"), "==", IntLiteral(0)),
                    ExprStmt(AssignExpr(Identifier("y"), IntLiteral(1))),
                    ExprStmt(AssignExpr(Identifier("y"), IntLiteral(2)))
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_26():
    """
    Hanging Else (Dangling Else).
    """
    source = """
    void main() {
        if (a)
            if (b)
                x = 1;
            else
                x = 2;
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            IfStmt(
                Identifier("a"),
                IfStmt(
                    Identifier("b"),
                    ExprStmt(AssignExpr(Identifier("x"), IntLiteral(1))),
                    ExprStmt(AssignExpr(Identifier("x"), IntLiteral(2)))
                ),
                None
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_27():
    """
    While loop cơ bản.
    """
    source = """
    void main() {
        while (i < 10) {
            i = i + 1;
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            WhileStmt(BinaryOp(Identifier("i"), "<", IntLiteral(10)), BlockStmt([
                ExprStmt(AssignExpr(Identifier("i"), BinaryOp(Identifier("i"), "+", IntLiteral("1"))))
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_28():
    source = """
void main() {
}
"""
    expected = "Program([FuncDecl(VoidType(), main, [], [])])"
    assert str(ASTGenerator(source).generate()) == expected

def testcase_29():
    source = """
int add(int x, int y) {
    return x + y;
}
"""
    expected = "Program([FuncDecl(IntType(), add, [Param(IntType(), x), Param(IntType(), y)], [ReturnStmt(return BinaryOp(Identifier(x), +, Identifier(y)))])])"
    assert str(ASTGenerator(source).generate()) == expected

def testcase_30():
    source = """
add(int x, int y) {
    return x + y;
}
"""
    expected = "Program([FuncDecl(auto, add, [Param(IntType(), x), Param(IntType(), y)], [ReturnStmt(return BinaryOp(Identifier(x), +, Identifier(y)))])])"
    assert str(ASTGenerator(source).generate()) == expected

def testcase_31():
    source = """
void main() {
    auto x = 10;
}
"""
    expected = "Program([FuncDecl(VoidType(), main, [], [VarDecl(auto, x = IntLiteral(10))])])"
    assert str(ASTGenerator(source).generate()) == expected

def testcase_32():
    """
    While loop với điều kiện logic phức tạp và cấu trúc lồng nhau.
    """
    source = """
    struct Packet {
        int id;
        int size;
        bool checksumValid;
    };

    struct Buffer {
        int head;
        int tail;
        int capacity;
    };

    void main() {
        int retryCount = 0;
        int maxRetries = 10;
        bool isConnected = true;
        
        Buffer eth0;
        Packet currentPacket;

        // Vòng lặp với điều kiện logic phức tạp lồng nhau
        while ((retryCount < maxRetries) && (eth0.head != eth0.tail) || !(isConnected)) {
            
            if (currentPacket.size > 1500) {
                {
                    // Xử lý biệt lệ trong block lồng sâu
                    break;
                }
            }

            retryCount = retryCount + 1;
            
            while (retryCount > 5) {
                // Vòng lặp lồng nhau rỗng để thử thách Parser
                break;
            }
        }
    }
    """
    expected = Program([
        StructDecl("Packet",[
            MemberDecl(IntType(), "id"),
            MemberDecl(IntType(), "size"),
            MemberDecl(StructType("bool"), "checksumValid")
        ]),
        StructDecl("Buffer",[
            MemberDecl(IntType(), "head"),
            MemberDecl(IntType(), "tail"),
            MemberDecl(IntType(), "capacity")
        ]),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "retryCount", IntLiteral(0)),
            VarDecl(IntType(), "maxRetries", IntLiteral(10)),
            VarDecl(StructType("bool"), "isConnected", Identifier("true")),
            VarDecl(StructType("Buffer"), "eth0"),
            VarDecl(StructType("Packet"), "currentPacket"),
            WhileStmt(
                BinaryOp(
                    BinaryOp(
                        BinaryOp(Identifier("retryCount"), "<", Identifier("maxRetries")),
                        "&&",
                        BinaryOp(
                            MemberAccess(Identifier("eth0"), "head"),
                            "!=",
                            MemberAccess(Identifier("eth0"), "tail")
                        )
                    ),
                    "||",
                    PrefixOp("!", Identifier("isConnected"))
                ),
                BlockStmt([
                    IfStmt(
                        BinaryOp(
                            MemberAccess(Identifier("currentPacket"), "size"),
                            ">",
                            IntLiteral(1500)
                        ),
                        BlockStmt([
                            BlockStmt([
                                BreakStmt()
                            ])
                        ])
                    ),
                    ExprStmt(
                        AssignExpr(
                            Identifier("retryCount"),
                            BinaryOp(Identifier("retryCount"), "+", IntLiteral(1))
                        )
                    ),
                    WhileStmt(
                        BinaryOp(Identifier("retryCount"), ">", IntLiteral(5)),
                        BlockStmt([
                            BreakStmt()
                        ])
                    )
                ])
            )
        ]))
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_33():
    """
    For loop đầy đủ thành phần.
    """
    source = """
    void main() {
        for (int i = 0; i < 10; i++) {
            printInt(i);
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ForStmt(VarDecl(IntType(), "i", IntLiteral(0)), BinaryOp(Identifier("i"), "<", IntLiteral(10)), PostfixOp("++", Identifier("i")), BlockStmt([
                ExprStmt(FuncCall("printInt", [Identifier("i")]))
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_34():
    """
    For loop KHUYẾT thành phần (Infinite loop).
    """
    source = """
    struct NetworkPacket {
        int id;
        string payload;
        float timestamp;
    };

    struct ServerContext {
        int port;
        bool isRunning;
        NetworkPacket lastPacket;
    };

    void logStatus(string msg) {
        return;
    }

    void main() {
        ServerContext ctx;
        int errorCount = 0;
        float uptime = 0.0;

        // Vòng lặp vô hạn khuyết tất cả thành phần, mô phỏng Event Loop
        for (;;) {
            {
                if (errorCount > 10) {
                    break;
                }
            }
            
            // Khối lệnh rỗng lồng nhau bên trong for
            {
                {}
            }

            uptime = uptime + 1.0;
        }

        logStatus("Server stopped.");
    }
    """
    
    expected = Program([
        # Struct NetworkPacket
        StructDecl("NetworkPacket",[
            MemberDecl(IntType(), "id"),
            MemberDecl(StringType(), "payload"),
            MemberDecl(FloatType(), "timestamp")
        ]),
        
        # Struct ServerContext
        StructDecl("ServerContext",[
            MemberDecl(IntType(), "port"),
            MemberDecl(StructType("bool"), "isRunning"),
            MemberDecl(StructType("NetworkPacket"), "lastPacket")
        ]),
        
        # Function logStatus
        FuncDecl(VoidType(), "logStatus", [Param(StringType(), "msg")], BlockStmt([
            ReturnStmt()
        ])),
        
        # Function main
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("ServerContext"), "ctx"),
            VarDecl(IntType(), "errorCount", IntLiteral(0)),
            VarDecl(FloatType(), "uptime", FloatLiteral(0.0)),
            
            # Vòng lặp for(;;) khuyết 3 thành phần (None, None, None)
            ForStmt(None, None, None, BlockStmt([
                # Block 1 lồng nhau { if(...) { break; } }
                BlockStmt([
                    IfStmt(
                        BinaryOp(Identifier("errorCount"), ">", IntLiteral(10)),
                        BlockStmt([
                            BreakStmt()
                        ])
                    )
                ]),
                
                # Block 2 lồng nhau và rỗng { {} }
                BlockStmt([
                    BlockStmt([])
                ]),
                
                # Phép gán trong body của for
                ExprStmt(
                    AssignExpr(
                        Identifier("uptime"),
                        BinaryOp(Identifier("uptime"), "+", FloatLiteral(1.0))
                    )
                )
            ])),
            
            # Lời gọi hàm logStatus
            ExprStmt(
                FuncCall("logStatus",[
                    StringLiteral("Server stopped.")
                ])
            )
        ]))
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_35():
    """
    For loop khuyết Init, có Condition và Update.
    """
    source = """
    struct RenderLayer {
        int id;
        float opacity;
        bool visible;
    };

    struct Scene {
        int layerCount;
        float ambientLight;
    };

    void main() {
        Scene mainScene;
        mainScene.layerCount = 5;
        
        int i = 0;
        float totalOpacity = 0.0;

        // For loop khuyết phần Init, sử dụng biến i đã khai báo trước đó
        for (; i < mainScene.layerCount; i = i + 1) {
            {
                RenderLayer current;
                current.opacity = 0.5;
                
                if (mainScene.ambientLight > 0.8) {
                    {
                        // Khối lệnh lồng sâu xử lý logic tính toán
                        totalOpacity = totalOpacity + current.opacity;
                    }
                }
            }
        }

        bool isRendered = true;
    }
    """
    expected = Program([
        # Struct RenderLayer
        StructDecl("RenderLayer",[
            MemberDecl(IntType(), "id"),
            MemberDecl(FloatType(), "opacity"),
            MemberDecl(StructType("bool"), "visible")
        ]),
        
        # Struct Scene
        StructDecl("Scene",[
            MemberDecl(IntType(), "layerCount"),
            MemberDecl(FloatType(), "ambientLight")
        ]),
        
        # Function main
        # SỬA LỖI Ở ĐÂY: Dùng trực tiếp list [...] cho body của FuncDecl thay vì BlockStmt
        FuncDecl(VoidType(), "main", [],[
            VarDecl(StructType("Scene"), "mainScene"),
            ExprStmt(
                AssignExpr(
                    MemberAccess(Identifier("mainScene"), "layerCount"),
                    IntLiteral(5)
                )
            ),
            VarDecl(IntType(), "i", IntLiteral(0)),
            VarDecl(FloatType(), "totalOpacity", FloatLiteral(0.0)),
            
            # For loop khuyết init (tham số đầu tiên là None)
            ForStmt(
                None, 
                # Condition
                BinaryOp(
                    Identifier("i"),
                    "<",
                    MemberAccess(Identifier("mainScene"), "layerCount")
                ),
                # Update
                AssignExpr(
                    Identifier("i"),
                    BinaryOp(Identifier("i"), "+", IntLiteral(1))
                ),
                # Body của vòng lặp
                BlockStmt([
                    # Block lồng thêm một cấp do cặp ngoặc nhọn { ... } bên trong
                    BlockStmt([
                        VarDecl(StructType("RenderLayer"), "current"),
                        ExprStmt(
                            AssignExpr(
                                MemberAccess(Identifier("current"), "opacity"),
                                FloatLiteral(0.5)
                            )
                        ),
                        IfStmt(
                            BinaryOp(
                                MemberAccess(Identifier("mainScene"), "ambientLight"),
                                ">",
                                FloatLiteral(0.8)
                            ),
                            # Then Statement
                            BlockStmt([
                                # Lại lồng thêm một cấp block do cặp ngoặc nhọn { ... } bên trong if
                                BlockStmt([
                                    ExprStmt(
                                        AssignExpr(
                                            Identifier("totalOpacity"),
                                            BinaryOp(
                                                Identifier("totalOpacity"),
                                                "+",
                                                MemberAccess(Identifier("current"), "opacity")
                                            )
                                        )
                                    )
                                ])
                            ])
                        )
                    ])
                ])
            ),
            
            # Khai báo biến bool cuối cùng
            VarDecl(StructType("bool"), "isRendered", Identifier("true"))
        ])
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_36():
    """
    For loop khuyết Update.
    """
    source = """
    void main() {
        for (auto i = 0; i < 10; ) {
            i = i + 1;
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ForStmt(VarDecl(None, "i", IntLiteral(0)), BinaryOp(Identifier("i"), "<", IntLiteral(10)), None, BlockStmt([
                ExprStmt(AssignExpr(Identifier("i"), BinaryOp(Identifier("i"), "+", IntLiteral(1))))
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_37():
    """
    Switch Case cơ bản.
    """
    source = """
    void main() {
        switch (x) {
            case 1: y = 1; break;
            default: y = 0;
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            SwitchStmt(Identifier("x"), [
                CaseStmt(IntLiteral(1), [ExprStmt(AssignExpr(Identifier("y"), IntLiteral(1))), BreakStmt()])
            ], DefaultStmt([ExprStmt(AssignExpr(Identifier("y"), IntLiteral(0)))]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_38():
    """
    Switch Case với biểu thức hằng số phức tạp.
    """
    source = """
    void main() {
        switch (x) {
            case 1 + 2: break;
            case (4 * 5): break;
            case -10: break;
        }
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                SwitchStmt(
                    Identifier("x"),
                    [
                        CaseStmt(
                            BinaryOp(IntLiteral(1), "+", IntLiteral(2)),
                            [BreakStmt()]
                        ),
                        CaseStmt(
                            BinaryOp(IntLiteral(4), "*", IntLiteral(5)),
                            [BreakStmt()]
                        ),
                        CaseStmt(
                            PrefixOp("-", IntLiteral(10)),
                            [BreakStmt()]
                        )
                    ],
                    None
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_39():
    """
    Switch Case Fall-through (Nhiều case dồn lại).
    """
    source = """
    struct ServerStatus {
        int code;
        bool isAlive;
        string region;
    };

    struct AdminPanel {
        int accessLevel;
        ServerStatus currentServer;
    };

    void main() {
        AdminPanel panel;
        panel.accessLevel = 2;
        int actionType = 5;

        switch (panel.accessLevel) {
            case 0:
            case 1:
                actionType = 0;
                break;
            case 2:
            case 3:
            case 4:
            {
                panel.currentServer.code = 200;
                panel.currentServer.isAlive = true;
                break;
            }
            case 5:
                actionType = 100;
                break;
            default:
                actionType = -1;
        }

        int finalCode = actionType;
    }
    """
    
    expected = Program([
        StructDecl("ServerStatus", [
            MemberDecl(IntType(), "code"),
            MemberDecl(StructType("bool"), "isAlive"),
            MemberDecl(StringType(), "region")
        ]),
        StructDecl("AdminPanel", [
            MemberDecl(IntType(), "accessLevel"),
            MemberDecl(StructType("ServerStatus"), "currentServer")
        ]),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(StructType("AdminPanel"), "panel"),
                ExprStmt(AssignExpr(MemberAccess(Identifier("panel"), "accessLevel"), IntLiteral(2))),
                VarDecl(IntType(), "actionType", IntLiteral(5)),
                SwitchStmt(
                    MemberAccess(Identifier("panel"), "accessLevel"),
                    [
                        CaseStmt(IntLiteral(0), []),
                        CaseStmt(IntLiteral(1), [
                            ExprStmt(AssignExpr(Identifier("actionType"), IntLiteral(0))),
                            BreakStmt()
                        ]),
                        CaseStmt(IntLiteral(2), []),
                        CaseStmt(IntLiteral(3), []),
                        CaseStmt(IntLiteral(4), [
                            BlockStmt([
                                ExprStmt(AssignExpr(
                                    MemberAccess(MemberAccess(Identifier("panel"), "currentServer"), "code"),
                                    IntLiteral(200)
                                )),
                                ExprStmt(AssignExpr(
                                    MemberAccess(MemberAccess(Identifier("panel"), "currentServer"), "isAlive"),
                                    Identifier("true")
                                )),
                                BreakStmt()
                            ])
                        ]),
                        CaseStmt(IntLiteral(5), [
                            ExprStmt(AssignExpr(Identifier("actionType"), IntLiteral(100))),
                            BreakStmt()
                        ])
                    ],
                    DefaultStmt([
                        ExprStmt(AssignExpr(Identifier("actionType"), PrefixOp("-", IntLiteral(1))))
                    ])
                ),
                VarDecl(IntType(), "finalCode", Identifier("actionType"))
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_40():
    """
    Kiểm tra Parser có đệ quy xử lý đúng PrefixOp lặp lại nhiều lần trên một Literal không.
    """
    source = "void main() { int x = +-+-+1; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", PrefixOp("+", PrefixOp("-", PrefixOp("+", PrefixOp("-", PrefixOp("+", IntLiteral(1)))))))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_41():
    """
    Kiểm tra Lexer/Parser có bắt đúng format của float literal biên không.
    """
    source = "void main() { float f = 1e-37 * 0.0 + 9e38; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(
                FloatType(), 
                "f", 
                BinaryOp(
                    BinaryOp(FloatLiteral(1e-37), "*", FloatLiteral(0.0)), 
                    "+", 
                    FloatLiteral(9e38)
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_42():
    """
    Kiểm tra Parser xử lý mảng Statements trống ([]) liên tục mà không bị lỗi logic.
    """
    source = "void main() { { { switch(0) { default: {} } } } }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            BlockStmt([
                BlockStmt([
                    SwitchStmt(
                        IntLiteral(0), 
                        [], # cases rỗng
                        DefaultStmt([BlockStmt([])]) # default chứa block rỗng
                    )
                ])
            ])
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_43():
    """
    Boundary Test: Tính kết hợp phải (Right-associativity) xen kẽ Prefix/Postfix.
    a = b = c sẽ gộp từ phải sang. d++ tính trước, sau đó là 2 dấu !!.
    """
    source = "void main() { a = b = c = !!d++; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(AssignExpr(
                Identifier("a"),
                AssignExpr(
                    Identifier("b"),
                    AssignExpr(
                        Identifier("c"),
                        PrefixOp("!", PrefixOp("!", PostfixOp("++", Identifier("d"))))
                    )
                )
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_46():
    """
    Boundary Test: Liên hoàn toán tử quan hệ (<, >) và đẳng thức (==, !=) không dùng ngoặc.
    Relational operators có độ ưu tiên cao hơn Equality operators. Tính kết hợp trái.
    => (a < b) == (c > d) != (e <= f)
    => ((a < b) == (c > d)) != (e <= f)
    """
    source = "void main() { auto x = a < b == c > d != e <= f; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "x", BinaryOp(
                BinaryOp(
                    BinaryOp(Identifier("a"), "<", Identifier("b")),
                    "==",
                    BinaryOp(Identifier("c"), ">", Identifier("d"))
                ),
                "!=",
                BinaryOp(Identifier("e"), "<=", Identifier("f"))
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_44():
    source = """
    void main () {
        return a++--++--;
        return ++--++--a++--++--;
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ReturnStmt(PostfixOp("--", PostfixOp("++", PostfixOp("--", PostfixOp("++", Identifier("a")))))),
            ReturnStmt(PrefixOp("++", PrefixOp("--", PrefixOp("++", PrefixOp("--", PostfixOp("--", PostfixOp("++", PostfixOp("--", PostfixOp("++", Identifier("a"))))))))))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_46():
    source = "void main() { for (;;) {} }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ForStmt(None, None, None, BlockStmt([]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_45():
    """
    Kiểm tra thuật toán phân giải Dangling Else qua nhiều tầng For -> If -> While -> If.
    Quy tắc: 'else' luôn phải bắt cặp với 'if' gần nhất chưa có 'else' trước đó.
    """
    source = "void main() { for(auto i = {1, 2}.x; i < 10; i++) if (i > 5) while (i == 6) if (i != 0) break; else continue; else return; }"
    
    expected = Program([
        FuncDecl(
            VoidType(), 
            "main", 
            [], 
            BlockStmt([
                ForStmt(
                    # Init: Khai báo auto với MemberAccess trên StructLiteral
                    VarDecl(None, "i", MemberAccess(StructLiteral([IntLiteral(1), IntLiteral(2)]), "x")),
                    # Cond
                    BinaryOp(Identifier("i"), "<", IntLiteral(10)),
                    # Update
                    PostfixOp("++", Identifier("i")),
                    
                    # Body của For: Một IfStmt khổng lồ
                    IfStmt(
                        BinaryOp(Identifier("i"), ">", IntLiteral(5)),
                        # Nhánh THEN của if (i > 5): là một WhileStmt
                        WhileStmt(
                            BinaryOp(Identifier("i"), "==", IntLiteral(6)),
                            # Body của While: là một IfStmt khác có chứa else
                            IfStmt(
                                BinaryOp(Identifier("i"), "!=", IntLiteral(0)),
                                BreakStmt(),        # Nhánh THEN của if (i != 0)
                                ContinueStmt()      # Nhánh ELSE của if (i != 0)
                            )
                        ),
                        # Nhánh ELSE của if (i > 5)
                        ReturnStmt()
                    )
                )
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_47():
    """
    Kiểm tra tính kết hợp phải (Right-associativity) xen kẽ với truy cập thành viên lồng sâu (Left-associativity).
    """
    source = "void main() { a.b.c = d.e = f = 1; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(
                AssignExpr(
                    MemberAccess(MemberAccess(Identifier("a"), "b"), "c"),
                    AssignExpr(
                        MemberAccess(Identifier("d"), "e"),
                        AssignExpr(Identifier("f"), IntLiteral(1))
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_48():
    """
    Thử thách Parser trong việc phân tách dấu phẩy ',' của tham số hàm và dấu phẩy ',' của Struct.
    """
    source = "void main() { auto s = { f(1, g(2)), h() }; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(
                None, # Khai báo auto
                "s",
                StructLiteral([
                    FuncCall("f", [IntLiteral(1), FuncCall("g", [IntLiteral(2)])]),
                    FuncCall("h", [])
                ])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_49():
    """
    Mặc dù code thụt lề lừa thị giác (else trông như của if ngoài), Parser phải luôn 
    gắn nhánh else cho lệnh if gần nhất chưa có else (if thứ hai).
    """
    source = "void main() { if (1) if (0) {} else {} }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            IfStmt(
                IntLiteral(1),
                IfStmt(
                    IntLiteral(0), 
                    BlockStmt([]), 
                    BlockStmt([]) # Else này thuộc về if (0)
                ),
                None # If (1) không có else
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_50():
    """
    Kiểm tra việc kết thúc câu lệnh (dấu chấm phẩy) có cắt đúng lúc sau khi 
    cây phân tích đã phân giải xong độ ưu tiên (* / > + - > ==) hay không.
    """
    source = "int main() { return a + b * c == d - e / f; }"
    expected = Program([
        FuncDecl(IntType(), "main", [], BlockStmt([
            ReturnStmt(
                BinaryOp(
                    BinaryOp(
                        Identifier("a"),
                        "+",
                        BinaryOp(Identifier("b"), "*", Identifier("c"))
                    ),
                    "==",
                    BinaryOp(
                        Identifier("d"),
                        "-",
                        BinaryOp(Identifier("e"), "/", Identifier("f"))
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_51():
    """
    Biểu thức `!a.b++` phải được phân giải từ trong ra ngoài: 
    1. MemberAccess (a.b) -> 2. PostfixOp (++) -> 3. PrefixOp (!).
    """
    source = "void main() { auto x = !a.b++ + -c.d--; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "x", BinaryOp(
                PrefixOp("!", PostfixOp("++", MemberAccess(Identifier("a"), "b"))),
                "+",
                PrefixOp("-", PostfixOp("--", MemberAccess(Identifier("c"), "d")))
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_52():
    """
    - init: Phép gán bọc trong ExprStmt.
    - condition: Toán tử logic lồng toán tử so sánh.
    - update: Phép gán kết hợp PostfixOp và MemberAccess.
    """
    source = "void main() { for(a = 1; b == 2 && c; d.e = f++) {} }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ForStmt(
                ExprStmt(AssignExpr(Identifier("a"), IntLiteral(1))),
                BinaryOp(
                    BinaryOp(Identifier("b"), "==", IntLiteral(2)),
                    "&&",
                    Identifier("c")
                ),
                AssignExpr(MemberAccess(Identifier("d"), "e"), PostfixOp("++", Identifier("f"))),
                BlockStmt([])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_53():
    """
    Đánh lừa thị giác: `<` ưu tiên cao hơn `==`, và `=` kết hợp từ phải sang trái.
    Dẫn tới: a = (b = (c == (d < (e + f))))
    """
    source = "int main() { return a = b = c == d < e + f; }"
    expected = Program([
        FuncDecl(IntType(), "main", [], BlockStmt([
            ReturnStmt(
                AssignExpr(
                    Identifier("a"),
                    AssignExpr(
                        Identifier("b"),
                        BinaryOp(
                            Identifier("c"),
                            "==",
                            BinaryOp(
                                Identifier("d"),
                                "<",
                                BinaryOp(Identifier("e"), "+", Identifier("f"))
                            )
                        )
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_54():
    """
    Kiểm tra Parser xử lý Expr ở phần `switch(...)` và các hằng số toán học ở `case`.
    """
    source = "void main() { switch(a=b) { case 1+2: case -3: break; default: a++; } }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            SwitchStmt(
                AssignExpr(Identifier("a"), Identifier("b")),
                [
                    CaseStmt(BinaryOp(IntLiteral(1), "+", IntLiteral(2)), []),
                    CaseStmt(PrefixOp("-", IntLiteral(3)), [BreakStmt()])
                ],
                DefaultStmt([ExprStmt(PostfixOp("++", Identifier("a")))])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_55():
    """
    Dấu phẩy `,` của StructLiteral bao bọc cả Phép gán, Toán tử hai ngôi, và Unary.
    """
    source = "void main() { auto obj = { 1+2, { -a, b++ }, c = d }; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "obj", StructLiteral([
                BinaryOp(IntLiteral(1), "+", IntLiteral(2)),
                StructLiteral([
                    PrefixOp("-", Identifier("a")),
                    PostfixOp("++", Identifier("b"))
                ]),
                AssignExpr(Identifier("c"), Identifier("d"))
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_56():
    """
    Kiểm tra xem Parser có ánh xạ đúng thứ tự ưu tiên: 
    Gọi hàm () -> Truy cập thành viên . -> Hậu tố ++/-- -> Tiền tố !!!
    """
    source = "void main() { auto x = !!!f().a++ + -g(1).b--; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "x", BinaryOp(
                PrefixOp("!", PrefixOp("!", PrefixOp("!", PostfixOp("++", MemberAccess(FuncCall("f", []), "a"))))),
                "+",
                PrefixOp("-", PostfixOp("--", MemberAccess(FuncCall("g", [IntLiteral(1)]), "b")))
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_57():
    """
    Kiểm tra tính Right-Associative của phép gán đi xuyên qua cả dấu ngoặc nhọn `{}` của Literal.
    """
    source = "void main() { auto obj = a.b = c.d = { x = y = 1 }; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "obj", AssignExpr(
                MemberAccess(Identifier("a"), "b"),
                AssignExpr(
                    MemberAccess(Identifier("c"), "d"),
                    StructLiteral([
                        AssignExpr(Identifier("x"), AssignExpr(Identifier("y"), IntLiteral(1)))
                    ])
                )
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_58():
    """
    Ép Parser xử lý Dangling Else trong bối cảnh lồng ghép hỗn loạn không có BlockStmt.
    """
    source = "void main() { if (1) while (2) for(;;) if (3) a=1; else b=2; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            IfStmt(
                IntLiteral(1),
                WhileStmt(
                    IntLiteral(2),
                    ForStmt(
                        None, None, None,
                        IfStmt(
                            IntLiteral(3),
                            ExprStmt(AssignExpr(Identifier("a"), IntLiteral(1))),
                            ExprStmt(AssignExpr(Identifier("b"), IntLiteral(2)))
                        )
                    )
                ),
                None
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_59():
    """
    Phải phân giải chính xác thành: (a == (b < c)) || ((d != (e > f)) && ((!g) == h))
    """
    source = "int main() { return a == b < c || d != e > f && !g == h; }"
    expected = Program([
        FuncDecl(IntType(), "main", [], BlockStmt([
            ReturnStmt(
                BinaryOp(
                    BinaryOp(
                        Identifier("a"),
                        "==",
                        BinaryOp(Identifier("b"), "<", Identifier("c"))
                    ),
                    "||",
                    BinaryOp(
                        BinaryOp(
                            Identifier("d"),
                            "!=",
                            BinaryOp(Identifier("e"), ">", Identifier("f"))
                        ),
                        "&&",
                        BinaryOp(
                            PrefixOp("!", Identifier("g")),
                            "==",
                            Identifier("h")
                        )
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_60():
    """
    Rất nhiều dấu phẩy `,` mang ý nghĩa khác nhau nằm xen kẽ (tách param hàm vs tách element struct).
    """
    source = "void main() { f(g(a=1), {h(b=2), c=3}); }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(
                FuncCall("f", [
                    FuncCall("g", [AssignExpr(Identifier("a"), IntLiteral(1))]),
                    StructLiteral([
                        FuncCall("h", [AssignExpr(Identifier("b"), IntLiteral(2))]),
                        AssignExpr(Identifier("c"), IntLiteral(3))
                    ])
                ])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_61():
    """
    Đánh giá khả năng đệ quy của trình phân tích tham số (Argument List).
    """
    source = "void main() { f(g(h(i(j(k))))); }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(
                FuncCall("f", [
                    FuncCall("g", [
                        FuncCall("h", [
                            FuncCall("i", [
                                FuncCall("j", [Identifier("k")])
                            ])
                        ])
                    ])
                ])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_62():
    """
    Thứ tự phải phân giải (Từ cao xuống thấp):
    1. MemberAccess (.)  -> 2. Postfix (++) -> 3. Prefix (-)   -> 4. Multiply (*) 
    5. Add (+)           -> 6. Relational (<)-> 7. Equality (==) 
    8. Logic AND (&&)    -> 9. Logic OR (||) -> 10. Assignment (=)
    """
    source = "void main() { auto x = a = b || c && d == e < f + g * -h.i++; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "x", AssignExpr(
                Identifier("a"),
                BinaryOp(
                    Identifier("b"),
                    "||",
                    BinaryOp(
                        Identifier("c"),
                        "&&",
                        BinaryOp(
                            Identifier("d"),
                            "==",
                            BinaryOp(
                                Identifier("e"),
                                "<",
                                BinaryOp(
                                    Identifier("f"),
                                    "+",
                                    BinaryOp(
                                        Identifier("g"),
                                        "*",
                                        PrefixOp("-", PostfixOp("++", MemberAccess(Identifier("h"), "i")))
                                    )
                                )
                            )
                        )
                    )
                )
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_63():
    """
    Kiểm tra đệ quy của Statement: While -> For -> If -> Switch -> Case.
    """
    source = "void main() { while(1) for(;;) if(1) switch(1){case 1: break;}  }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            WhileStmt(
                IntLiteral(1),
                ForStmt(
                    None, None, None,
                    IfStmt(
                        IntLiteral(1),
                        SwitchStmt(
                            IntLiteral(1),
                            [CaseStmt(IntLiteral(1), [BreakStmt()])],
                            None
                        ),
                        None
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_64():
    """
    Toán tử tiền tố (Prefix) có độ ưu tiên cao hơn nhân chia chia dư (*, /, %).
    Kiểm tra Parser ánh xạ đúng: (-a.b) * (+c.d) / (!e.f) % (--g.h)
    """
    source = "void main() { int x = -a.b * +c.d / !e.f % --g.h; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", BinaryOp(
                BinaryOp(
                    BinaryOp(
                        PrefixOp("-", MemberAccess(Identifier("a"), "b")),
                        "*",
                        PrefixOp("+", MemberAccess(Identifier("c"), "d"))
                    ),
                    "/",
                    PrefixOp("!", MemberAccess(Identifier("e"), "f"))
                ),
                "%",
                PrefixOp("--", MemberAccess(Identifier("g"), "h"))
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_65():
    """
    C++ và các ngôn ngữ gốc C cho phép tạo các Block {} độc lập để giới hạn scope của biến.
    Kiểm tra Parser có hỗ trợ đệ quy sinh ra BlockStmt lồng BlockStmt không.
    """
    source = "void main() { { { a = 1; } { b = 2; } } }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([ 
            BlockStmt([
                BlockStmt([ExprStmt(AssignExpr(Identifier("a"), IntLiteral(1)))]),
                BlockStmt([ExprStmt(AssignExpr(Identifier("b"), IntLiteral(2)))])
            ])
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_66():
    """
    Chứa: Biểu thức toán học, Phép gán liên hoàn, Struct Literal lồng nhau, và PrefixOp 3 lớp.
    """
    source = "void main() { doMath(a + b * c, func(x = y = z), {1, {2, 3}}, !!!flag); }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(FuncCall("doMath", [
                BinaryOp(Identifier("a"), "+", BinaryOp(Identifier("b"), "*", Identifier("c"))),
                FuncCall("func", [AssignExpr(Identifier("x"), AssignExpr(Identifier("y"), Identifier("z")))]),
                StructLiteral([IntLiteral(1), StructLiteral([IntLiteral(2), IntLiteral(3)])]),
                PrefixOp("!", PrefixOp("!", PrefixOp("!", Identifier("flag"))))
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_67():
    """
    Các phép (<, <=, >, >=) cùng độ ưu tiên -> tính từ trái sang phải.
    Tiếp đến (==, !=) cùng độ ưu tiên (thấp hơn Relational) -> tính từ trái sang phải.
    Biểu thức: ((((x < y) <= z) > w) >= v) == a) != c
    """
    source = "void main() { auto b = x < y <= z > w >= v == a != c; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "b", BinaryOp(
                BinaryOp(
                    BinaryOp(
                        BinaryOp(
                            BinaryOp(
                                BinaryOp(Identifier("x"), "<", Identifier("y")),
                                "<=",
                                Identifier("z")
                            ),
                            ">",
                            Identifier("w")
                        ),
                        ">=",
                        Identifier("v")
                    ),
                    "==",
                    Identifier("a")
                ),
                "!=",
                Identifier("c")
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_68():
    """
    While -> If -> For -> Continue, phối hợp với Dangling Else -> Break.
    """
    source = "void main() { while(1) if(a) for(;;) continue; else break; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            WhileStmt(
                IntLiteral(1),
                IfStmt(
                    Identifier("a"),
                    ForStmt(None, None, None, ContinueStmt()),
                    BreakStmt()
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_69():
    """
    Về mặt ngữ pháp (Grammar), `obj.member` có `obj` là một `Expr`. `StructLiteral` và `FuncCall` 
    đều là `Expr` nên việc gọi trực tiếp `{1, 2}.y` hay `func().z` là cú pháp hoàn toàn hợp lệ!
    """
    source = "void main() { float x = {1, 2, 3}.y + func().z; }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(FloatType(), "x", BinaryOp(
                MemberAccess(StructLiteral([IntLiteral(1), IntLiteral(2), IntLiteral(3)]), "y"),
                "+",
                MemberAccess(FuncCall("func", []), "z")
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_70():
    """
    Struct không có thành viên, hàm không có thân. Thử nghiệm xem Parser có dính lỗi Empty List ([]).
    """
    source = "struct Empty {}; void doNothing() { return; } void main() {}"
    expected = Program([
        StructDecl("Empty", []),
        FuncDecl(VoidType(), "doNothing", [], BlockStmt([ReturnStmt(None)])),
        FuncDecl(VoidType(), "main", [], BlockStmt([]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_71():
    """
    Một dòng code kết hợp: For (đầy đủ 3 thành phần), If/Else, Switch (chỉ có Default rỗng lồng Continue), 
    Return kết hợp MemberAccess lên Literal và Prefix/Binary Op. Áp lực đệ quy tối đa.
    """
    source = "int main() { for(auto x=1; x<10; x++) if(x==5) return -x * {1}.y; else switch(x) {default: continue;} }"
    expected = Program([
        FuncDecl(IntType(), "main", [], BlockStmt([
            ForStmt(
                VarDecl(None, "x", IntLiteral(1)),
                BinaryOp(Identifier("x"), "<", IntLiteral(10)),
                PostfixOp("++", Identifier("x")),
                IfStmt(
                    BinaryOp(Identifier("x"), "==", IntLiteral(5)),
                    ReturnStmt(BinaryOp(
                        PrefixOp("-", Identifier("x")),
                        "*",
                        MemberAccess(StructLiteral([IntLiteral(1)]), "y")
                    )),
                    SwitchStmt(
                        Identifier("x"),
                        [],
                        DefaultStmt([ContinueStmt()])
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_72():
    """
    (Mặc dù về mặt ngữ nghĩa Semantic có thể báo lỗi cộng Struct, nhưng cú pháp Parser phải cho qua).
    """
    source = "int main() { return a + {1, {2, 3}} * b; }"
    expected = Program([
        FuncDecl(IntType(), "main", [], BlockStmt([
            ReturnStmt(
                BinaryOp(
                    Identifier("a"),
                    "+",
                    BinaryOp(
                        StructLiteral([
                            IntLiteral(1),
                            StructLiteral([IntLiteral(2), IntLiteral(3)])
                        ]),
                        "*",
                        Identifier("b")
                    )
                )
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_73():
    """
    Vắt kiệt bộ ParseExpr tại các vị trí Init, Cond, và Update.
    """
    # Đã sửa !!a++ thành a = !!a để tuân thủ luật Grammar của phần Init trong For
    source = "void main() { for(a = !!a; --b == ++c; d = e++ + ++f) {} }"
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ForStmt(
                ExprStmt(AssignExpr(Identifier("a"), PrefixOp("!", PrefixOp("!", Identifier("a"))))),
                BinaryOp(
                    PrefixOp("--", Identifier("b")),
                    "==",
                    PrefixOp("++", Identifier("c"))
                ),
                AssignExpr(
                    Identifier("d"),
                    BinaryOp(
                        PostfixOp("++", Identifier("e")),
                        "+",
                        PrefixOp("++", Identifier("f"))
                    )
                ),
                BlockStmt([])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_74():
    """
    Empty Switch (Switch rỗng).
    """
    source = """
    struct SignalProcessor {
        int signalId;
        float frequency;
        bool isEncrypted;
    };

    struct DeviceManager {
        SignalProcessor activeProcessor;
        int statusFlags;
    };

    void resetDevice(DeviceManager dev) {
        return;
    }

    void main() {
        DeviceManager manager;
        int systemVariable = 42;
        bool triggerSwitch = false;

        switch (systemVariable) {
        }

        {
            switch (manager.activeProcessor.signalId) {}
        }

        int postSwitchCheck = 1;
        resetDevice(manager);
    }
    """
    
    expected = Program([
        StructDecl("SignalProcessor", [
            MemberDecl(IntType(), "signalId"),
            MemberDecl(FloatType(), "frequency"),
            MemberDecl(StructType("bool"), "isEncrypted")
        ]),
        StructDecl("DeviceManager", [
            MemberDecl(StructType("SignalProcessor"), "activeProcessor"),
            MemberDecl(IntType(), "statusFlags")
        ]),
        FuncDecl(
            VoidType(),
            "resetDevice",
            [Param(StructType("DeviceManager"), "dev")],
            BlockStmt([
                ReturnStmt()
            ])
        ),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(StructType("DeviceManager"), "manager"),
                VarDecl(IntType(), "systemVariable", IntLiteral(42)),
                VarDecl(StructType("bool"), "triggerSwitch", Identifier("false")),
                
                # Switch rỗng thứ nhất
                SwitchStmt(Identifier("systemVariable"), [], None),
                
                # Block chứa Switch rỗng lồng MemberAccess
                BlockStmt([
                    SwitchStmt(
                        MemberAccess(MemberAccess(Identifier("manager"), "activeProcessor"), "signalId"),
                        [],
                        None
                    )
                ]),
                
                VarDecl(IntType(), "postSwitchCheck", IntLiteral(1)),
                ExprStmt(FuncCall("resetDevice", [Identifier("manager")]))
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_75():
    """
    Postfix Expression (x++, x--) với Nested Member Access.
    """
    source = """
    struct Vector3 {
        float x;
        float y;
        float z;
    };

    struct Particle {
        Vector3 position;
        Vector3 velocity;
        int lifeSpan;
    };

    struct Emitter {
        Particle p;
        int activeCount;
    };

    void main() {
        Emitter fire;
        fire.activeCount = 10;
    
        fire.p.position.x++;
        fire.p.position.y--;
        
        float nextX = fire.p.position.x++ + 5.0;
        
        fire.activeCount--;
        
        {
            fire.p.lifeSpan--;
        }
    }
    """
    
    expected = Program([
        StructDecl("Vector3", [
            MemberDecl(FloatType(), "x"),
            MemberDecl(FloatType(), "y"),
            MemberDecl(FloatType(), "z")
        ]),
        StructDecl("Particle", [
            MemberDecl(StructType("Vector3"), "position"),
            MemberDecl(StructType("Vector3"), "velocity"),
            MemberDecl(IntType(), "lifeSpan")
        ]),
        StructDecl("Emitter", [
            MemberDecl(StructType("Particle"), "p"),
            MemberDecl(IntType(), "activeCount")
        ]),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(StructType("Emitter"), "fire"),
                ExprStmt(AssignExpr(
                    MemberAccess(Identifier("fire"), "activeCount"), 
                    IntLiteral(10)
                )),
                
                # fire.p.position.x++;
                ExprStmt(PostfixOp("++", 
                    MemberAccess(MemberAccess(MemberAccess(Identifier("fire"), "p"), "position"), "x")
                )),
                
                # fire.p.position.y--;
                ExprStmt(PostfixOp("--", 
                    MemberAccess(MemberAccess(MemberAccess(Identifier("fire"), "p"), "position"), "y")
                )),
                
                # float nextX = fire.p.position.x++ + 5.0;
                VarDecl(FloatType(), "nextX", 
                    BinaryOp(
                        PostfixOp("++", 
                            MemberAccess(MemberAccess(MemberAccess(Identifier("fire"), "p"), "position"), "x")
                        ),
                        "+",
                        FloatLiteral(5.0)
                    )
                ),
                
                # fire.activeCount--;
                ExprStmt(PostfixOp("--", 
                    MemberAccess(Identifier("fire"), "activeCount")
                )),
                
                # { fire.p.lifeSpan--; }
                BlockStmt([
                    ExprStmt(PostfixOp("--", 
                        MemberAccess(MemberAccess(Identifier("fire"), "p"), "lifeSpan")
                    ))
                ])
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_76():
    """
    Prefix Expression (-a, !b) kết hợp BinaryOp.
    """
    source = """
    void main() {
        int x = -a * !b;
    }
    """
    
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(), 
                    "x", 
                    BinaryOp(
                        PrefixOp("-", Identifier("a")),
                        "*",
                        PrefixOp("!", Identifier("b"))
                    )
                )
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_77():
    """
    Binary Expression với độ ưu tiên và tính kết hợp (Precedence and Associativity).
    """
    source = """
    void main() {
        int x = a + b * c % d - e;
    }
    """
    
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(), 
                    "x", 
                    BinaryOp(
                        BinaryOp(
                            Identifier("a"),
                            "+",
                            BinaryOp(
                                BinaryOp(Identifier("b"), "*", Identifier("c")),
                                "%",
                                Identifier("d")
                            )
                        ),
                        "-",
                        Identifier("e")
                    )
                )
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_78():
    """
    Biểu thức toán học/quan hệ phức tạp lồng trong While, If và khai báo biến auto.
    """
    source = """
    struct Point {
        float x;
        float y;
    };

    struct Circle {
        Point center;
        float radius;
    };

    void main() {
        Circle c1;
        Circle c2;
        float offset = 1.5e-2;
        int padding = 10;

        if (c1.center.x + c1.radius + padding >= c2.center.x - c2.radius - offset) {
            bool collisionPossible = true;
        }

        while (c1.center.y + 5.0 < c2.center.y - 5.0) {
            c1.center.y = c1.center.y + 1.0;
            
            if (padding - 1 <= 0) {
                break;
            }
        }

        auto finalCheck = c1.radius + c2.radius > 100.0;
    }
    """
    
    expected = Program([
        StructDecl("Point", [
            MemberDecl(FloatType(), "x"),
            MemberDecl(FloatType(), "y")
        ]),
        StructDecl("Circle", [
            MemberDecl(StructType("Point"), "center"),
            MemberDecl(FloatType(), "radius")
        ]),
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(StructType("Circle"), "c1"),
                VarDecl(StructType("Circle"), "c2"),
                VarDecl(FloatType(), "offset", FloatLiteral(1.5e-2)),
                VarDecl(IntType(), "padding", IntLiteral(10)),
                
                # If statement với biểu thức kết hợp (+, -, >=)
                IfStmt(
                    BinaryOp(
                        BinaryOp(
                            BinaryOp(
                                MemberAccess(MemberAccess(Identifier("c1"), "center"), "x"),
                                "+",
                                MemberAccess(Identifier("c1"), "radius")
                            ),
                            "+",
                            Identifier("padding")
                        ),
                        ">=",
                        BinaryOp(
                            BinaryOp(
                                MemberAccess(MemberAccess(Identifier("c2"), "center"), "x"),
                                "-",
                                MemberAccess(Identifier("c2"), "radius")
                            ),
                            "-",
                            Identifier("offset")
                        )
                    ),
                    BlockStmt([
                        VarDecl(StructType("bool"), "collisionPossible", Identifier("true"))
                    ])
                ),
                
                # While loop với biểu thức kết hợp (+, -, <)
                WhileStmt(
                    BinaryOp(
                        BinaryOp(MemberAccess(MemberAccess(Identifier("c1"), "center"), "y"), "+", FloatLiteral(5.0)),
                        "<",
                        BinaryOp(MemberAccess(MemberAccess(Identifier("c2"), "center"), "y"), "-", FloatLiteral(5.0))
                    ),
                    BlockStmt([
                        # AssignExpr lồng trong ExprStmt
                        ExprStmt(AssignExpr(
                            MemberAccess(MemberAccess(Identifier("c1"), "center"), "y"),
                            BinaryOp(MemberAccess(MemberAccess(Identifier("c1"), "center"), "y"), "+", FloatLiteral(1.0))
                        )),
                        
                        # Nested If trong While
                        IfStmt(
                            BinaryOp(
                                BinaryOp(Identifier("padding"), "-", IntLiteral(1)),
                                "<=",
                                IntLiteral(0)
                            ),
                            BlockStmt([
                                BreakStmt()
                            ])
                        )
                    ])
                ),
                
                # Biến auto (type inference): var_type là None
                VarDecl(
                    None,
                    "finalCheck",
                    BinaryOp(
                        BinaryOp(
                            MemberAccess(Identifier("c1"), "radius"),
                            "+",
                            MemberAccess(Identifier("c2"), "radius")
                        ),
                        ">",
                        FloatLiteral(100.0)
                    )
                )
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_79():
    """
    Độ ưu tiên toán tử: Relational (<, >=) cao hơn Equality (==).
    """
    source = """
    void main() {
        auto check = a < b == c >= d;
    }
    """
    
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    None,  # 'auto' type inference
                    "check",
                    BinaryOp(
                        BinaryOp(Identifier("a"), "<", Identifier("b")),
                        "==",
                        BinaryOp(Identifier("c"), ">=", Identifier("d"))
                    )
                )
            ])
        )
    ])
    
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_80():
    source = """
    void main() {
        while (a == b && c != d) {}
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                WhileStmt(
                    BinaryOp(
                        BinaryOp(Identifier("a"), "==", Identifier("b")),
                        "&&",
                        BinaryOp(Identifier("c"), "!=", Identifier("d"))
                    ),
                    BlockStmt([])
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_81():
    source = """
    void main() {
        if (a || b && c) {}
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                IfStmt(
                    BinaryOp(
                        Identifier("a"),
                        "||",
                        BinaryOp(Identifier("b"), "&&", Identifier("c"))
                    ),
                    BlockStmt([]),
                    None
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_82():
    source = """
    void main() {
        x = a || b;
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                ExprStmt(
                    AssignExpr(
                        Identifier("x"),
                        BinaryOp(Identifier("a"), "||", Identifier("b"))
                    )
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_82():
    source = """
    void main() {
        int x = a - b - c;
        float y = a / b / c;
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(),
                    "x",
                    BinaryOp(
                        BinaryOp(Identifier("a"), "-", Identifier("b")),
                        "-",
                        Identifier("c")
                    )
                ),
                VarDecl(
                    FloatType(),
                    "y",
                    BinaryOp(
                        BinaryOp(Identifier("a"), "/", Identifier("b")),
                        "/",
                        Identifier("c")
                    )
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_83():
    source = """
    void main() {
        a = b = c = 0;
        bool check = !!x;
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                ExprStmt(
                    AssignExpr(
                        Identifier("a"),
                        AssignExpr(
                            Identifier("b"),
                            AssignExpr(Identifier("c"), IntLiteral(0))
                        )
                    )
                ),
                VarDecl(
                    StructType("bool"),
                    "check",
                    PrefixOp("!", PrefixOp("!", Identifier("x")))
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_84():
    source = """
    void main() {
        int x = (a + b) * c;
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(),
                    "x",
                    BinaryOp(
                        BinaryOp(Identifier("a"), "+", Identifier("b")),
                        "*",
                        Identifier("c")
                    )
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_85():
    source = """
    void main() {
        int val = rect.topLeft.x;
        person.address.street = "Main St";
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(),
                    "val",
                    MemberAccess(MemberAccess(Identifier("rect"), "topLeft"), "x")
                ),
                ExprStmt(
                    AssignExpr(
                        MemberAccess(MemberAccess(Identifier("person"), "address"), "street"),
                        StringLiteral("Main St")
                    )
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_86():
    source = """
    void main() {
        int val = rect.topLeft.x;
        person.address.street = "Main St";
    }
    """
    expected = Program([
        FuncDecl(
            VoidType(),
            "main",
            [],
            BlockStmt([
                VarDecl(
                    IntType(),
                    "val",
                    MemberAccess(MemberAccess(Identifier("rect"), "topLeft"), "x")
                ),
                ExprStmt(
                    AssignExpr(
                        MemberAccess(MemberAccess(Identifier("person"), "address"), "street"),
                        StringLiteral("Main St")
                    )
                )
            ])
        )
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_87():
    source = """
    struct Point2D { int x; int y; };
    struct Color { float r; float g; float b; };
    struct Transform { Point2D position; float rotation; };

    void renderSprite(Point2D pos, Color tint, float alpha) { return; }

    void main() {
        int offsetX = 100;
        int offsetY = 200;
        float defaultAlpha = 1.0;

        drawPoint({10, 20});
        drawLine({0, 0}, {offsetX + 10, offsetY + 20});
        renderSprite({offsetX, offsetY}, {0.5, 0.5, 1.0}, defaultAlpha);
        updateTransform({ {offsetX, offsetY}, 45.0 });

        {
            if (defaultAlpha > 0.0) {
                setEffect({255, 0, 0});
            }
        }
    }
    """
    expected = Program([
        StructDecl("Point2D", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        StructDecl("Color", [MemberDecl(FloatType(), "r"), MemberDecl(FloatType(), "g"), MemberDecl(FloatType(), "b")]),
        StructDecl("Transform", [MemberDecl(StructType("Point2D"), "position"), MemberDecl(FloatType(), "rotation")]),
        FuncDecl(VoidType(), "renderSprite", [Param(StructType("Point2D"), "pos"), Param(StructType("Color"), "tint"), Param(FloatType(), "alpha")], BlockStmt([ReturnStmt()])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "offsetX", IntLiteral(100)),
            VarDecl(IntType(), "offsetY", IntLiteral(200)),
            VarDecl(FloatType(), "defaultAlpha", FloatLiteral(1.0)),
            ExprStmt(FuncCall("drawPoint", [StructLiteral([IntLiteral(10), IntLiteral(20)])])),
            ExprStmt(FuncCall("drawLine", [
                StructLiteral([IntLiteral(0), IntLiteral(0)]), 
                StructLiteral([BinaryOp(Identifier("offsetX"), "+", IntLiteral(10)), BinaryOp(Identifier("offsetY"), "+", IntLiteral(20))])
            ])),
            ExprStmt(FuncCall("renderSprite", [
                StructLiteral([Identifier("offsetX"), Identifier("offsetY")]), 
                StructLiteral([FloatLiteral(0.5), FloatLiteral(0.5), FloatLiteral(1.0)]), 
                Identifier("defaultAlpha")
            ])),
            ExprStmt(FuncCall("updateTransform", [
                StructLiteral([StructLiteral([Identifier("offsetX"), Identifier("offsetY")]), FloatLiteral(45.0)])
            ])),
            BlockStmt([
                IfStmt(BinaryOp(Identifier("defaultAlpha"), ">", FloatLiteral(0.0)), BlockStmt([
                    ExprStmt(FuncCall("setEffect", [StructLiteral([IntLiteral(255), IntLiteral(0), IntLiteral(0)])]))
                ]))
            ])
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_88():
    source = """
    struct Point { int x; int y; };
    struct Dimension { int width; int height; };
    struct Margin { Point topLeft; Point bottomRight; };
    struct UIElement { Dimension size; Margin padding; float opacity; };

    void main() {
        Point p = {10, 20};
        Margin m = {{5, 5}, {5, 5}};
        UIElement button = {{200, 50}, {{10, 10}, {10, 10}}, 0.95};
        UIElement window = { {1024, 768}, { {0, 0}, {0, 0} }, 1.0 };
        auto windowPos = p;
    }
    """
    expected = Program([
        StructDecl("Point", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        StructDecl("Dimension", [MemberDecl(IntType(), "width"), MemberDecl(IntType(), "height")]),
        StructDecl("Margin", [MemberDecl(StructType("Point"), "topLeft"), MemberDecl(StructType("Point"), "bottomRight")]),
        StructDecl("UIElement", [MemberDecl(StructType("Dimension"), "size"), MemberDecl(StructType("Margin"), "padding"), MemberDecl(FloatType(), "opacity")]),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("Point"), "p", StructLiteral([IntLiteral(10), IntLiteral(20)])),
            VarDecl(StructType("Margin"), "m", StructLiteral([StructLiteral([IntLiteral(5), IntLiteral(5)]), StructLiteral([IntLiteral(5), IntLiteral(5)])])),
            VarDecl(StructType("UIElement"), "button", StructLiteral([
                StructLiteral([IntLiteral(200), IntLiteral(50)]),
                StructLiteral([StructLiteral([IntLiteral(10), IntLiteral(10)]), StructLiteral([IntLiteral(10), IntLiteral(10)])]),
                FloatLiteral(0.95)
            ])),
            VarDecl(StructType("UIElement"), "window", StructLiteral([
                StructLiteral([IntLiteral(1024), IntLiteral(768)]),
                StructLiteral([StructLiteral([IntLiteral(0), IntLiteral(0)]), StructLiteral([IntLiteral(0), IntLiteral(0)])]),
                FloatLiteral(1.0)
            ])),
            VarDecl(None, "windowPos", Identifier("p"))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_89():
    source = """
    void main() {
        auto complicated = (a + b * c) > (d / e) && !f || g.h != k;
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(None, "complicated", BinaryOp(
                BinaryOp(
                    BinaryOp(
                        BinaryOp(Identifier("a"), "+", BinaryOp(Identifier("b"), "*", Identifier("c"))),
                        ">",
                        BinaryOp(Identifier("d"), "/", Identifier("e"))
                    ),
                    "&&",
                    PrefixOp("!", Identifier("f"))
                ),
                "||",
                BinaryOp(MemberAccess(Identifier("g"), "h"), "!=", Identifier("k"))
            ))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_90():
    source = """
    void main() {
        int x = 10;
        while (x > 0) {
            if (x % 2 == 0) {
                switch (x) {
                    case 2: x = x - 1; break;
                    default: x = x - 2;
                }
            } else {
                x = x - 3;
            }
        }
    }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "x", IntLiteral(10)),
            WhileStmt(BinaryOp(Identifier("x"), ">", IntLiteral(0)), BlockStmt([
                IfStmt(
                    BinaryOp(BinaryOp(Identifier("x"), "%", IntLiteral(2)), "==", IntLiteral(0)),
                    BlockStmt([
                        SwitchStmt(Identifier("x"), [
                            CaseStmt(IntLiteral(2), [ExprStmt(AssignExpr(Identifier("x"), BinaryOp(Identifier("x"), "-", IntLiteral(1)))), BreakStmt()])
                        ], DefaultStmt([ExprStmt(AssignExpr(Identifier("x"), BinaryOp(Identifier("x"), "-", IntLiteral(2))))]))
                    ]),
                    BlockStmt([
                        ExprStmt(AssignExpr(Identifier("x"), BinaryOp(Identifier("x"), "-", IntLiteral(3))))
                    ])
                )
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_91():
    source = """
    struct Vector3 { float x; float y; float z; };
    struct Transform { Vector3 position; Vector3 rotation; float scale; };
    struct Entity { int id; Transform localTransform; bool isActive; };
    struct World { Entity player; Entity camera; };

    void main() {
        World gameWorld;
        float offset = 5.5;

        gameWorld.player.localTransform.position.x = 0.0;
        gameWorld.camera.localTransform.position.y = gameWorld.player.localTransform.position.y + offset;

        if (gameWorld.player.isActive) {
            { gameWorld.player.localTransform.scale = 1.0; }
        }
        float currentZ = gameWorld.camera.localTransform.rotation.z;
    }
    """
    expected = Program([
        StructDecl("Vector3", [MemberDecl(FloatType(), "x"), MemberDecl(FloatType(), "y"), MemberDecl(FloatType(), "z")]),
        StructDecl("Transform", [MemberDecl(StructType("Vector3"), "position"), MemberDecl(StructType("Vector3"), "rotation"), MemberDecl(FloatType(), "scale")]),
        StructDecl("Entity", [MemberDecl(IntType(), "id"), MemberDecl(StructType("Transform"), "localTransform"), MemberDecl(StructType("bool"), "isActive")]),
        StructDecl("World", [MemberDecl(StructType("Entity"), "player"), MemberDecl(StructType("Entity"), "camera")]),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("World"), "gameWorld"),
            VarDecl(FloatType(), "offset", FloatLiteral(5.5)),
            ExprStmt(AssignExpr(MemberAccess(MemberAccess(MemberAccess(MemberAccess(Identifier("gameWorld"), "player"), "localTransform"), "position"), "x"), FloatLiteral(0.0))),
            ExprStmt(AssignExpr(
                MemberAccess(MemberAccess(MemberAccess(MemberAccess(Identifier("gameWorld"), "camera"), "localTransform"), "position"), "y"),
                BinaryOp(MemberAccess(MemberAccess(MemberAccess(MemberAccess(Identifier("gameWorld"), "player"), "localTransform"), "position"), "y"), "+", Identifier("offset"))
            )),
            IfStmt(MemberAccess(MemberAccess(Identifier("gameWorld"), "player"), "isActive"), BlockStmt([
                BlockStmt([ExprStmt(AssignExpr(MemberAccess(MemberAccess(MemberAccess(Identifier("gameWorld"), "player"), "localTransform"), "scale"), FloatLiteral(1.0)))])
            ])),
            VarDecl(FloatType(), "currentZ", MemberAccess(MemberAccess(MemberAccess(MemberAccess(Identifier("gameWorld"), "camera"), "localTransform"), "rotation"), "z"))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_92():
    source = """
    struct Point { int x; int y; };
    Point getPoint() { Point p = {1, 2}; return p; }
    void main() { int val = getPoint().x; }
    """
    expected = Program([
        StructDecl("Point", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        FuncDecl(StructType("Point"), "getPoint", [], BlockStmt([
            VarDecl(StructType("Point"), "p", StructLiteral([IntLiteral(1), IntLiteral(2)])),
            ReturnStmt(Identifier("p"))
        ])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(IntType(), "val", MemberAccess(FuncCall("getPoint", []), "x"))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_93():
    source = """
    struct Point { int x; int y; };
    void draw(Point p) {}
    void main() { draw({10, 20}); draw({5, 5}); }
    """
    expected = Program([
        StructDecl("Point", [MemberDecl(IntType(), "x"), MemberDecl(IntType(), "y")]),
        FuncDecl(VoidType(), "draw", [Param(StructType("Point"), "p")], BlockStmt([])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            ExprStmt(FuncCall("draw", [StructLiteral([IntLiteral(10), IntLiteral(20)])])),
            ExprStmt(FuncCall("draw", [StructLiteral([IntLiteral(5), IntLiteral(5)])]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_94():
    source = """
    struct Sensor { int id; int battery; float signal; };
    struct Network { int nodeCount; float threshold; };
    int getNextActiveNode(int currentId, float limit) { return currentId + 1; }
    void main() {
        Network mesh; mesh.nodeCount = 256; mesh.threshold = 0.75;
        Sensor current; int scanCount = 0;
        for (auto i = 0; (current.id = getNextActiveNode(i, mesh.threshold)) < mesh.nodeCount && scanCount != 100; scanCount = scanCount + 1) {
            if (current.battery < 10) { { logAlert(current.id); break; } }
            i = current.id;
        }
    }
    """
    expected = Program([
        StructDecl("Sensor", [MemberDecl(IntType(), "id"), MemberDecl(IntType(), "battery"), MemberDecl(FloatType(), "signal")]),
        StructDecl("Network", [MemberDecl(IntType(), "nodeCount"), MemberDecl(FloatType(), "threshold")]),
        FuncDecl(IntType(), "getNextActiveNode", [Param(IntType(), "currentId"), Param(FloatType(), "limit")], BlockStmt([ReturnStmt(BinaryOp(Identifier("currentId"), "+", IntLiteral(1)))])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("Network"), "mesh"),
            ExprStmt(AssignExpr(MemberAccess(Identifier("mesh"), "nodeCount"), IntLiteral(256))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("mesh"), "threshold"), FloatLiteral(0.75))),
            VarDecl(StructType("Sensor"), "current"),
            VarDecl(IntType(), "scanCount", IntLiteral(0)),
            ForStmt(
                VarDecl(None, "i", IntLiteral(0)),
                BinaryOp(
                    BinaryOp(AssignExpr(MemberAccess(Identifier("current"), "id"), FuncCall("getNextActiveNode", [Identifier("i"), MemberAccess(Identifier("mesh"), "threshold")])), "<", MemberAccess(Identifier("mesh"), "nodeCount")),
                    "&&",
                    BinaryOp(Identifier("scanCount"), "!=", IntLiteral(100))
                ),
                AssignExpr(Identifier("scanCount"), BinaryOp(Identifier("scanCount"), "+", IntLiteral(1))),
                BlockStmt([
                    IfStmt(BinaryOp(MemberAccess(Identifier("current"), "battery"), "<", IntLiteral(10)), BlockStmt([
                        BlockStmt([ExprStmt(FuncCall("logAlert", [MemberAccess(Identifier("current"), "id")])), BreakStmt()])
                    ])),
                    ExprStmt(AssignExpr(Identifier("i"), MemberAccess(Identifier("current"), "id")))
                ])
            )
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_95():
    source = """
    struct DeviceStatus { int statusCode; bool isActive; };
    struct Controller { DeviceStatus device; int firmwareVersion; };
    void logSystemReady() { return; }
    void main() {
        Controller master; master.device.statusCode = 200; master.device.isActive = true;
        switch (master.device.statusCode) {}
        if (master.device.isActive) { { switch (master.firmwareVersion) {} } }
        logSystemReady();
    }
    """
    expected = Program([
        StructDecl("DeviceStatus", [MemberDecl(IntType(), "statusCode"), MemberDecl(StructType("bool"), "isActive")]),
        StructDecl("Controller", [MemberDecl(StructType("DeviceStatus"), "device"), MemberDecl(IntType(), "firmwareVersion")]),
        FuncDecl(VoidType(), "logSystemReady", [], BlockStmt([ReturnStmt()])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("Controller"), "master"),
            ExprStmt(AssignExpr(MemberAccess(MemberAccess(Identifier("master"), "device"), "statusCode"), IntLiteral(200))),
            ExprStmt(AssignExpr(MemberAccess(MemberAccess(Identifier("master"), "device"), "isActive"), Identifier("true"))),
            SwitchStmt(MemberAccess(MemberAccess(Identifier("master"), "device"), "statusCode"), [], None),
            IfStmt(MemberAccess(MemberAccess(Identifier("master"), "device"), "isActive"), BlockStmt([
                BlockStmt([SwitchStmt(MemberAccess(Identifier("master"), "firmwareVersion"), [], None)])
            ])),
            ExprStmt(FuncCall("logSystemReady", []))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_96():
    source = """
    void main() { switch (x) { default: printInt(0); break; case 1: printInt(1); break; } }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            SwitchStmt(Identifier("x"), [
                CaseStmt(IntLiteral(1), [ExprStmt(FuncCall("printInt", [IntLiteral(1)])), BreakStmt()])
            ], DefaultStmt([ExprStmt(FuncCall("printInt", [IntLiteral(0)])), BreakStmt()]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_97():
    source = """
    struct Sensor { int threshold; bool active; };
    int getReading() { return 10; }
    void main() {
        Sensor s; s.threshold = 50; s.active = true;
        int x = -(!(-(+5)));
        bool flag = !(-(+s.threshold) > 0);
        int result = -+-+getReading();
        if (!!s.active) { { s.threshold = -x; } }
    }
    """
    expected = Program([
        StructDecl("Sensor", [MemberDecl(IntType(), "threshold"), MemberDecl(StructType("bool"), "active")]),
        FuncDecl(IntType(), "getReading", [], BlockStmt([ReturnStmt(IntLiteral(10))])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("Sensor"), "s"),
            ExprStmt(AssignExpr(MemberAccess(Identifier("s"), "threshold"), IntLiteral(50))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("s"), "active"), Identifier("true"))),
            VarDecl(IntType(), "x", PrefixOp("-", PrefixOp("!", PrefixOp("-", PrefixOp("+", IntLiteral(5)))))),
            VarDecl(StructType("bool"), "flag", PrefixOp("!", BinaryOp(PrefixOp("-", PrefixOp("+", MemberAccess(Identifier("s"), "threshold"))), ">", IntLiteral(0)))),
            VarDecl(IntType(), "result", PrefixOp("-", PrefixOp("+", PrefixOp("-", PrefixOp("+", FuncCall("getReading", [])))))),
            IfStmt(PrefixOp("!", PrefixOp("!", MemberAccess(Identifier("s"), "active"))), BlockStmt([
                BlockStmt([ExprStmt(AssignExpr(MemberAccess(Identifier("s"), "threshold"), PrefixOp("-", Identifier("x"))))])
            ]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_98():
    source = """
    void main() { string s = "\\n \\t \\r \\\" \\\\ \\b \\f"; }
    """
    expected = Program([
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StringType(), "s", StringLiteral("\\n \\t \\r \\\" \\\\ \\b \\f"))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_99():
    source = """
    struct CPUConfig { int coreCount; float clockSpeed; };
    struct SystemState { CPUConfig cpu; bool isSecureBoot; string kernelVersion; };
    void initializeHardware(int cores, float speed) { return; }
    void main() {
        SystemState sys;
        sys.cpu.coreCount = 8; sys.cpu.clockSpeed = 3.5;
        sys.isSecureBoot = true; sys.kernelVersion = "TyC-OS v1.0.26";

        if (sys.isSecureBoot) {
            initializeHardware(sys.cpu.coreCount, sys.cpu.clockSpeed);
            printString(sys.kernelVersion);
        } else {
            printString("Warning: Insecure Boot");
        }

        int retry = 0;
        while (retry < 3) { { retry = retry + 1; } }
        printString("System Ready.");
    }
    """
    expected = Program([
        StructDecl("CPUConfig", [MemberDecl(IntType(), "coreCount"), MemberDecl(FloatType(), "clockSpeed")]),
        StructDecl("SystemState", [MemberDecl(StructType("CPUConfig"), "cpu"), MemberDecl(StructType("bool"), "isSecureBoot"), MemberDecl(StringType(), "kernelVersion")]),
        FuncDecl(VoidType(), "initializeHardware", [Param(IntType(), "cores"), Param(FloatType(), "speed")], BlockStmt([ReturnStmt()])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("SystemState"), "sys"),
            ExprStmt(AssignExpr(MemberAccess(MemberAccess(Identifier("sys"), "cpu"), "coreCount"), IntLiteral(8))),
            ExprStmt(AssignExpr(MemberAccess(MemberAccess(Identifier("sys"), "cpu"), "clockSpeed"), FloatLiteral(3.5))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("sys"), "isSecureBoot"), Identifier("true"))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("sys"), "kernelVersion"), StringLiteral("TyC-OS v1.0.26"))),
            IfStmt(
                MemberAccess(Identifier("sys"), "isSecureBoot"),
                BlockStmt([
                    ExprStmt(FuncCall("initializeHardware", [MemberAccess(MemberAccess(Identifier("sys"), "cpu"), "coreCount"), MemberAccess(MemberAccess(Identifier("sys"), "cpu"), "clockSpeed")])),
                    ExprStmt(FuncCall("printString", [MemberAccess(Identifier("sys"), "kernelVersion")]))
                ]),
                BlockStmt([
                    ExprStmt(FuncCall("printString", [StringLiteral("Warning: Insecure Boot")]))
                ])
            ),
            VarDecl(IntType(), "retry", IntLiteral(0)),
            WhileStmt(BinaryOp(Identifier("retry"), "<", IntLiteral(3)), BlockStmt([
                BlockStmt([ExprStmt(AssignExpr(Identifier("retry"), BinaryOp(Identifier("retry"), "+", IntLiteral(1))))])
            ])),
            ExprStmt(FuncCall("printString", [StringLiteral("System Ready.")]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def testcase_100():
    source = """
    struct Point { float x; float y; float z; };
    struct Physics { Point velocity; float mass; float friction; };
    struct Entity { int id; Physics properties; bool isActive; string tag; };
    struct Galaxy { Entity ship100; int shipCount; float gravityConstant; };

    int logEvent(string msg, int level) { printString(msg); return level * 10; }
    float calculateOrbit(float r, float m1, float m2) { return (r * r) + (m1 - m2) / 2.0; }

    void main() {
        Galaxy milkyWay;
        milkyWay.shipCount = 2; milkyWay.gravityConstant = 6.67e-11;
        milkyWay.ship = {1, {{0.0, 0.0, 0.0}, 500.0, 0.01}, true, "Flagship"};
        milkyWay.ship = {2, {{10.5, -5.0, 2.2}, 150.0, 0.05}, true, "Scout"};

        auto totalEnergy = 0.0; int systemStatus = 0;

        while (systemStatus >= 0) {
            for (auto i = 0; i < milkyWay.shipCount; i = i + 1) {
                {
                    Entity s = milkyWay.ship;
                    float force = -calculateOrbit(s.properties.velocity.x, s.properties.mass, 1000.0) 
                                  + (milkyWay.gravityConstant * 5.0) / !(s.isActive);

                    for (auto j = 0; j < 3; j++) {
                        if (force > 500.0 || !!s.isActive && (i != j)) {
                            switch (s.id) {
                                case 1: s.properties.velocity.z = s.properties.velocity.z + 0.1; break;
                                case 2: { s.isActive = false; logEvent("Ship Disabled", 3); } break;
                                default: continue;
                            }
                        } else {}
                    }
                    totalEnergy = totalEnergy + force;
                }
                if (totalEnergy > 1000000.0) { systemStatus = -1; }
            }
            if (systemStatus == -1) break;
            logEvent("Cycle Complete", 1);
            if (logEvent("Wait", 0) == 0) { systemStatus = -1; }
        }
        printString("Simulation Ended Successfully.");
    }
    """
    
    expected = Program([
        StructDecl("Point", [MemberDecl(FloatType(), "x"), MemberDecl(FloatType(), "y"), MemberDecl(FloatType(), "z")]),
        StructDecl("Physics", [MemberDecl(StructType("Point"), "velocity"), MemberDecl(FloatType(), "mass"), MemberDecl(FloatType(), "friction")]),
        StructDecl("Entity", [MemberDecl(IntType(), "id"), MemberDecl(StructType("Physics"), "properties"), MemberDecl(StructType("bool"), "isActive"), MemberDecl(StringType(), "tag")]),
        StructDecl("Galaxy", [MemberDecl(StructType("Entity"), "ship100"), MemberDecl(IntType(), "shipCount"), MemberDecl(FloatType(), "gravityConstant")]),
        FuncDecl(IntType(), "logEvent", [Param(StringType(), "msg"), Param(IntType(), "level")], BlockStmt([ExprStmt(FuncCall("printString", [Identifier("msg")])), ReturnStmt(BinaryOp(Identifier("level"), "*", IntLiteral(10)))])),
        FuncDecl(FloatType(), "calculateOrbit", [Param(FloatType(), "r"), Param(FloatType(), "m1"), Param(FloatType(), "m2")], BlockStmt([ReturnStmt(BinaryOp(BinaryOp(Identifier("r"), "*", Identifier("r")), "+", BinaryOp(BinaryOp(Identifier("m1"), "-", Identifier("m2")), "/", FloatLiteral(2.0))))])),
        FuncDecl(VoidType(), "main", [], BlockStmt([
            VarDecl(StructType("Galaxy"), "milkyWay"),
            ExprStmt(AssignExpr(MemberAccess(Identifier("milkyWay"), "shipCount"), IntLiteral(2))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("milkyWay"), "gravityConstant"), FloatLiteral(6.67e-11))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("milkyWay"), "ship"), StructLiteral([IntLiteral(1), StructLiteral([StructLiteral([FloatLiteral(0.0), FloatLiteral(0.0), FloatLiteral(0.0)]), FloatLiteral(500.0), FloatLiteral(0.01)]), Identifier("true"), StringLiteral("Flagship")]))),
            ExprStmt(AssignExpr(MemberAccess(Identifier("milkyWay"), "ship"), StructLiteral([IntLiteral(2), StructLiteral([StructLiteral([FloatLiteral(10.5), PrefixOp("-", FloatLiteral(5.0)), FloatLiteral(2.2)]), FloatLiteral(150.0), FloatLiteral(0.05)]), Identifier("true"), StringLiteral("Scout")]))),
            VarDecl(None, "totalEnergy", FloatLiteral(0.0)),
            VarDecl(IntType(), "systemStatus", IntLiteral(0)),
            WhileStmt(BinaryOp(Identifier("systemStatus"), ">=", IntLiteral(0)), BlockStmt([
                ForStmt(
                    VarDecl(None, "i", IntLiteral(0)),
                    BinaryOp(Identifier("i"), "<", MemberAccess(Identifier("milkyWay"), "shipCount")),
                    AssignExpr(Identifier("i"), BinaryOp(Identifier("i"), "+", IntLiteral(1))),
                    BlockStmt([
                        BlockStmt([
                            VarDecl(StructType("Entity"), "s", MemberAccess(Identifier("milkyWay"), "ship")),
                            VarDecl(FloatType(), "force", BinaryOp(PrefixOp("-", FuncCall("calculateOrbit", [MemberAccess(MemberAccess(MemberAccess(Identifier("s"), "properties"), "velocity"), "x"), MemberAccess(MemberAccess(Identifier("s"), "properties"), "mass"), FloatLiteral(1000.0)])), "+", BinaryOp(BinaryOp(MemberAccess(Identifier("milkyWay"), "gravityConstant"), "*", FloatLiteral(5.0)), "/", PrefixOp("!", MemberAccess(Identifier("s"), "isActive"))))),
                            ForStmt(
                                VarDecl(None, "j", IntLiteral(0)),
                                BinaryOp(Identifier("j"), "<", IntLiteral(3)),
                                PostfixOp("++", Identifier("j")),
                                BlockStmt([
                                    IfStmt(
                                        BinaryOp(BinaryOp(Identifier("force"), ">", FloatLiteral(500.0)), "||", BinaryOp(PrefixOp("!", PrefixOp("!", MemberAccess(Identifier("s"), "isActive"))), "&&", BinaryOp(Identifier("i"), "!=", Identifier("j")))),
                                        BlockStmt([
                                            SwitchStmt(MemberAccess(Identifier("s"), "id"), [
                                                CaseStmt(IntLiteral(1), [ExprStmt(AssignExpr(MemberAccess(MemberAccess(MemberAccess(Identifier("s"), "properties"), "velocity"), "z"), BinaryOp(MemberAccess(MemberAccess(MemberAccess(Identifier("s"), "properties"), "velocity"), "z"), "+", FloatLiteral(0.1)))), BreakStmt()]),
                                                CaseStmt(IntLiteral(2), [BlockStmt([ExprStmt(AssignExpr(MemberAccess(Identifier("s"), "isActive"), Identifier("false"))), ExprStmt(FuncCall("logEvent", [StringLiteral("Ship Disabled"), IntLiteral(3)]))]), BreakStmt()])
                                            ], DefaultStmt([ContinueStmt()]))
                                        ]),
                                        BlockStmt([])
                                    )
                                ])
                            ),
                            ExprStmt(AssignExpr(Identifier("totalEnergy"), BinaryOp(Identifier("totalEnergy"), "+", Identifier("force"))))
                        ]),
                        IfStmt(BinaryOp(Identifier("totalEnergy"), ">", FloatLiteral(1000000.0)), BlockStmt([ExprStmt(AssignExpr(Identifier("systemStatus"), PrefixOp("-", IntLiteral(1))))]))
                    ])
                ),
                # Chỗ này đã được sửa thành BreakStmt() trực tiếp thay vì bọc trong ExprStmt
                IfStmt(BinaryOp(Identifier("systemStatus"), "==", PrefixOp("-", IntLiteral(1))), BreakStmt()),
                ExprStmt(FuncCall("logEvent", [StringLiteral("Cycle Complete"), IntLiteral(1)])),
                IfStmt(BinaryOp(FuncCall("logEvent", [StringLiteral("Wait"), IntLiteral(0)]), "==", IntLiteral(0)), BlockStmt([ExprStmt(AssignExpr(Identifier("systemStatus"), PrefixOp("-", IntLiteral(1))))]))
            ])),
            ExprStmt(FuncCall("printString", [StringLiteral("Simulation Ended Successfully.")]))
        ]))
    ])
    assert str(ASTGenerator(source).generate()) == str(expected)