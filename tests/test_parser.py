"""
Parser test cases for TyC compiler
TODO: Implement 100 test cases for parser
"""

import pytest
from tests.utils import Parser


# ========== Simple Test Cases (10 types) ==========
# def test_empty_program():
#     """1. Empty program"""
#     assert Parser("").parse() == "success"


# def test_program_with_only_main():
#     """2. Program with only main function"""
#     assert Parser("void main() {}").parse() == "success"


# def test_struct_simple():
#     """3. Struct declaration"""
#     source = "struct Point { int x; int y; };"
#     assert Parser(source).parse() == "success"


# def test_function_no_params():
#     """4. Function with no parameters"""
#     source = "void greet() { printString(\"Hello\"); }"
#     assert Parser(source).parse() == "success"


# def test_var_decl_auto_with_init():
#     """5. Variable declaration"""
#     source = "void main() { auto x = 5; }"
#     assert Parser(source).parse() == "success"


# def test_if_simple():
#     """6. If statement"""
#     source = "void main() { if (1) printInt(1); }"
#     assert Parser(source).parse() == "success"


# def test_while_simple():
#     """7. While statement"""
#     source = "void main() { while (1) printInt(1); }"
#     assert Parser(source).parse() == "success"


# def test_for_simple():
#     """8. For statement"""
#     source = "void main() { for (auto i = 0; i < 10; ++i) printInt(i); }"
#     assert Parser(source).parse() == "success"


# def test_switch_simple():
#     """9. Switch statement"""
#     source = "void main() { switch (1) { case 1: printInt(1); break; } }"
#     assert Parser(source).parse() == "success"


# def test_assignment_simple():
#     """10. Assignment statement"""
#     source = "void main() { int x; x = 5; }"
#     assert Parser(source).parse() == "success"


def testcase_01():
    source = """
    void 
      main  (   ) 
    {       }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_02():
    source = """
    /* Header comment */
    struct /* This is an inline comment */ A { 
        int x; // This is a line comment
    }; 
    // Comment between decls
    void main() { /* empty */ }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_03():
    """
    Struct rỗng.
    """
    source = """
    struct Empty {}; 
    void main() {}
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_04():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_05():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_06():
    """
    Khai báo struct lồng nhau.
    """
    source = """
    struct Outer {
        int x;
        struct Inner { int y; }; // Invalid
    };
    void main() {
    }
    """
    expected = "Error on line 4 col 8: struct"
    assert Parser(source).parse() == expected

def testcase_07():
    """
    Thành viên struct dùng kiểu 'auto'.
    """
    source = """
    struct Data {
        auto val; // Invalid
        int val1;
        float a, b, c;
    };
    void main() {
    }
    """
    expected = "Error on line 3 col 8: auto"
    assert Parser(source).parse() == expected

def testcase_08():
    """
    Thiếu dấu chấm phẩy sau thành viên.
    """
    source = """
    struct Fail {
        int x
        int y;
        string thisStr;
        float f;
    };
    void main() {}
    """
    expected = "Error on line 4 col 8: int"
    assert Parser(source).parse() == expected

def testcase_09():
    """
    Thiếu dấu chấm phẩy kết thúc struct.
    """
    source = """
    struct NoEnd { int x; } 
    void main() {}
    """
    expected = "Error on line 3 col 4: void"
    assert Parser(source).parse() == expected

def testcase_10():
    """
    Khai báo biến toàn cục (Global variable).
    """
    source = """
    int globalVar = 10; 
    void main() {
    }
    """
    expected = "Error on line 2 col 18: =" 
    assert Parser(source).parse() == expected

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
    expected = "success"
    assert Parser(source).parse() == expected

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

    struct Entity {
        int id;
        string name;
        Transform transform;
        bool isActive;
    };

    void processGameEntity(
        int frameIndex, 
        float deltaTime, 
        string sessionKey, 
        Entity targetEntity, 
        Point spawnOffset, 
        bool debugMode,
        float sensitivity
    ) {
        int internalId = frameIndex;
        bool status = debugMode;
    }

    struct Metadata {
        string author;
        int version;
    };

    void initializeSystem(Metadata meta, int bufferSize) {
        return;
    }

    void main() {
        int startSignal = 1;
    }
    """
    
    expected = "success"
    assert Parser(source).parse() == expected
    
    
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_14():
    """
    Tham số hàm dùng kiểu 'auto'.
    """
    source = """
    struct Data {
        int id;
    };

    void processValid(int x, float y) {
        return;
    }

    /* Lỗi sẽ xảy ra ở hàm dưới đây vì 'auto' không được phép 
       làm kiểu dữ liệu cho tham số đầu vào. */
    void invalidParam(auto x) {
        int internal = 10;
    }

    void main() {
        processValid(1, 1.5);
    }
    """
    expected = "Error on line 12 col 22: auto"
    assert Parser(source).parse() == expected

def testcase_15():
    """
    Tham số thiếu kiểu dữ liệu.
    """
    source = """
    struct Engine {
        int power;
    };

    void setupModule(int id, Engine config) {
        return;
    }

    void broken(x, y) {
        int internalValue = 100;
    }

    void main() {
        Engine myEngine;
        setupModule(1, myEngine);
    }
    """
    expected = "Error on line 10 col 17: ,"
    assert Parser(source).parse() == expected

def testcase_16():
    """
    Khai báo hàm lồng nhau
    """
    source = """
    struct GraphicsCard {
        int memory;
        int clockSpeed;
    };

    struct Computer {
        int id;
        GraphicsCard gpu;
    };

    void outer() {
        int systemStatus = 1;
        float temperature = 36.5;
        void inner() { }
    }

    void main() {
        Computer pc;
        outer();
    }
    """
    expected = "Error on line 15 col 8: void"
    assert Parser(source).parse() == expected

def testcase_17():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_18():
    """
    Dấu phẩy thừa trong danh sách tham số.
    """
    source = """
    struct Vector4 {
        float x;
        float y;
        float z;
        float w;
    };

    struct Particle {
        Vector4 position;
        Vector4 velocity;
        int lifeTime;
    };

    void initializeParticleSystem(int count, string name) {
        return;
    }

    void trailing(int a, float b, ) {
        int x = 0;
    }

    void main() {
        Particle p;
        initializeParticleSystem(100, "Smoke");
    }
    """
    expected = "Error on line 19 col 34: )"
    assert Parser(source).parse() == expected

def testcase_19():
    """
    Hàm khai báo nhưng thiếu body.
    """
    source = """
    struct Matrix2x2 {
        float m00;
        float m01;
        float m10;
        float m11;
    };

    struct CalculationResult {
        int statusCode;
        Matrix2x2 data;
    };

    void logAction(string message) {
        int logId = 1;
    }

    int add(int a, int b);

    void processCalculation() {
        CalculationResult res;
    }

    void main() {
        logAction("Starting...");
    }
    """
    expected = "Error on line 18 col 25: ;"
    assert Parser(source).parse() == expected

def testcase_20():
    """
    """
    source = """
    struct MemoryBlock {
        int address;
        int size;
        bool isAllocated;
    };

    struct SystemConfig {
        int priority;
        MemoryBlock ram;
        string kernelVersion;
    };

    void initializeHardware(SystemConfig config) {
        int status = 0;
    }

    void main(int argc, string argv) {
        SystemConfig sys;
        initializeHardware(sys);
    }

    void shutdownService() {
        return;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_21():
    """
    Khai báo biến tường minh với nhiều kiểu dữ liệu và cấu trúc phức tạp.
    """
    source = """
    struct Color {
        float r;
        float g;
        float b;
        float alpha;
    };

    struct Viewport {
        int width;
        int height;
        string title;
        Color background;
    };

    void main() {
        int apiVersion = 2;
        float frameRate = 60.0;
        string engineName = "TyC Render Engine";
        bool isFullscreen = true;

        Color defaultColor;
        Viewport mainScreen;

        int x = 1024;
        int y = 768;
        float aspect = 1.33;
        string status = "Initializing...";
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_22():
    """
    Khai báo biến tường minh KHÔNG khởi tạo.
    """
    source = """
    void main() {
        int a;
        float b;
        string c;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_23():
    """
    Khai báo biến 'auto' có khởi tạo với nhiều kiểu dữ liệu và biểu thức khác nhau.
    """
    source = """
    struct Point3D {
        float x;
        float y;
        float z;
    };

    struct PhysicsObject {
        Point3D position;
        float mass;
        bool isStatic;
    };

    void main() {
        auto globalScale = 100;
        auto gravity = 9.81;
        auto threshold = 2.5e-3;
        auto versionLabel = "v1.0.4-release";
        auto isActive = true;

        Point3D startPos;
        auto initialX = 0.0;
        auto initialY = 0.0;
        
        auto computationResult = 500.5;
        auto description = "Physics Engine Initialized Successfully";
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_24():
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
        bool isEnabled;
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
        finalStatus = true;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_25():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_26():
    """
    Khai báo nhiều biến trên 1 dòng (Comma separated).
    """
    source = """
    struct Point {
        float x;
        float y;
    };

    struct Rect {
        Point topLeft;
        Point bottomRight;
    };

    void render() {
        int width = 1920;
        int height = 1080;
    }

    void main() {
        int mode = 1;
        float scale = 0.5;
        
        int x, y;

        Point p;
        render();
    }
    """
    expected = "Error on line 21 col 13: ,"
    assert Parser(source).parse() == expected

def testcase_27():
    """
    Khai báo biến kiểu mảng (Array).
    """
    source = """
    void main() {
        int arr[10];
    }
    """
    expected = "Error Token ["
    assert Parser(source).parse() == expected

def testcase_28():
    """
    Khai báo biến thiếu dấu chấm phẩy cuối cùng.
    """
    source = """
    void main() {
        int x = 5
        return;
    }
    """
    expected = "Error on line 4 col 8: return"
    assert Parser(source).parse() == expected

def testcase_29():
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
                    bool isActive = true;
                    auto finalMetric = systemStatus + calculatedValue;
                }
            }

            int postNestedVar = 0;
        }

        float exitCode = 0.0;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_30():
    """
    Nested Blocks (Block lồng nhau cực sâu và phức tạp).
    """
    source = """
    struct NestedData {
        int value;
    };

    void processComplexScopes() {
        {
            int level1 = 1;
            {
                int level2 = 2;
                {
                    {
                        {
                            int level5 = 5;
                            auto status = "Deeply Nested";
                        }
                    }
                    {
                        // Khối lệnh song song bên trong level 3
                    }
                }
            }
            {
                // Khối lệnh khác bên trong level 1
                auto retry = true;
            }
        }
    }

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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_31():
    """
    Block rỗng (Empty Block) trong nhiều ngữ cảnh điều khiển.
    """
    source = """
    struct Signal {
        int id;
        bool active;
    };

    void processSignal(Signal s) {
        if (s.active) {
            // Khối rỗng trong IF
        } else {
            {
                // Khối rỗng lồng bên trong khối ELSE
            }
        }
    }

    void main() {
        int timeout = 100;

        while (timeout) {
            {
                // Khối rỗng lồng sâu trong vòng lặp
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_32():
    """
    Dấu chấm phẩy đơn lẻ (Standalone Semicolon).
    """
    source = """
    struct Processor {
        int coreCount;
        float clockSpeed;
    };

    struct System {
        Processor cpu;
        int memorySize;
    };

    void initializeSystem(int mode) {
        int status = 200;
        return;
    }

    void main() {
        int systemFlag = 1;
        float voltage = 1.2;
        
        systemFlag = 10;
        ;
        voltage = 1.4;

        System mySystem;
        initializeSystem(systemFlag);
    }
    """
    expected = "Error on line 22 col 8: ;"
    assert Parser(source).parse() == expected

def testcase_33():
    """
    Khai báo biến với từ khóa không hỗ trợ (const/static).
    """
    source = """
    struct Circle {
        float radius;
        float x;
        float y;
    };

    struct Physics {
        float gravity;
        float airResistance;
    };

    void calculateArea(Circle c) {
        float area = 0.0;
    }

    void main() {
        int version = 1;
        float multiplier = 1.5;

        const int MAX_BUFFER = 1024;

        Circle myCircle;
        Physics world;
    }
    """
    expected = "Error on line 21 col 14: int"
    assert Parser(source).parse() == expected

def testcase_34():
    """
    Khai báo biến với biểu thức khởi tạo phức tạp.
    """
    source = """
    void main() {
        int x = (1 + 2) * 3 % 4;
        auto flag = (x > 0) || (x != 1) && !0;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_35():
    """
    Khai báo biến nhưng thiếu vế phải của phép gán.
    """
    source = """
    struct Transaction {
        int id;
        float amount;
        bool isPending;
    };

    struct Account {
        int accountNumber;
        Transaction history;
        float balance;
    };

    void processLedger(int entries, float rate) {
        float tax = 0.05;
        return;
    }

    void main() {
        int sessionCode = 1024;
        string userName = "Admin";
        
        float f = ;

        Account userAccount;
        processLedger(sessionCode, 1.25);
    }
    """
    expected = "Error on line 23 col 18: ;"
    assert Parser(source).parse() == expected

def testcase_36():
    """
    Struct Initialization sai cú pháp.
    """
    source = """
    struct Point { int x; };
    void main() {
        Point p = 1, 2; // Error, phải là {1, 2}
    }
    """
    expected = "Error on line 4 col 19: ,"
    assert Parser(source).parse() == expected

def testcase_37():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_38():
    """
    Sử dụng 'void' làm kiểu cho biến.
    """
    source = """
    struct MemoryNode {
        int address;
        int size;
    };

    struct ThreadContext {
        int id;
        bool isRunning;
    };

    void initializeKernel(int priority) {
        return;
    }

    void main() {
        int stackSize = 4096;
        float voltage = 3.3;

        void v;

        MemoryNode node;
        initializeKernel(stackSize);
    }
    """
    expected = "Error on line 20 col 8: void"
    assert Parser(source).parse() == expected

def testcase_39():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_40():
    """
    Sử dụng kiểu dữ liệu chưa định nghĩa.
    """
    source = """
    struct NetworkPacket {
        int port;
        float latency;
    };

    struct ConnectionConfig {
        NetworkPacket packet;
        int retryCount;
    };

    void establishLink(int id) {
        return;
    }

    void main() {
        int defaultTimeout = 3000;
        string protocol = "HTTPS";

        // Parser chỉ cần thấy ID followed by ID là khớp luật VarDecl
        ExternalService service;
        UndefinedBuffer buffer;
        
        NetworkPacket myPacket;
        
        {
            CustomHandler handler;
            auto result = 1;
        }

        establishLink(defaultTimeout);
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_41():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_42():
    """
    Cấu trúc If-Else đầy đủ với logic lồng nhau và biểu thức phức tạp.
    """
    source_valid = """
    struct RenderConfig {
        int width;
        int height;
        bool useShadows;
    };

    void main() {
        int x = 0;
        int y = 0;
        float intensity = 0.85;
        bool isRunning = true;

        if (isRunning) {
            if (intensity > 0.5) 
                x = 100;
            else 
                x = 0;
        } else {
            x = -1;
        }

        if (x == 100)
            if (y == 0) y = 1; else y = 2; // Cấu trúc rút gọn không dùng block

        if (intensity < 0.1) {
            intensity = 0.0;
        } else if (intensity < 0.5) {
            intensity = 0.5;
        } else {
            intensity = 1.0;
        }
    }
    """
    expected = "success"
    assert Parser(source_valid).parse() == expected

def testcase_43():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_44():
    """
    If thiếu dấu ngoặc tròn quanh điều kiện.
    """
    source = """
    void main() {
        if x > 0 { }
    }
    """
    expected = "Error on line 3 col 11: x"
    assert Parser(source).parse() == expected

def testcase_45():
    """
    If với câu lệnh rỗng.
    """
    source = """
    struct SensorData {
        int id;
        float value;
        bool isCalibrated;
    };

    struct Controller {
        SensorData sensor;
        int threshold;
    };

    void logError(string msg) {
        return;
    }

    void main() {
        int systemStatus = 1;
        float temperature = 45.5;
        
        Controller master;
        master.threshold = 50;

        if (temperature > 40.0)
            logError("Warning: High temperature");

        if (systemStatus == 1) ;

        master.sensor.value = temperature;
    }
    """
    expected = "Error on line 27 col 31: ;"
    assert Parser(source).parse() == expected

def testcase_46():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_47():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_48():
    """
    While loop thiếu Body (Statement).
    """
    source = """
    struct ThreadControl {
        int priority;
        bool isDaemon;
        int stackSize;
    };

    struct CPUState {
        int registerA;
        int registerB;
        bool interruptMask;
    };

    void kernelPanic(string reason) {
        return;
    }

    void main() {
        int uptime = 1000;
        bool systemReady = true;
        
        ThreadControl mainThread;
        CPUState cpu;

        while (systemReady && (uptime > 0))
    }
    """
    expected = "Error on line 26 col 4: }"
    assert Parser(source).parse() == expected

def testcase_49():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_50():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_51():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_52():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_53():
    """
    For loop sai thành phần Init (Biểu thức thay vì Decl/Assign).
    """
    source = """
    void main() {
        for (1 + 1; i < 10; i++) {}
    }
    """
    expected = "Error on line 3 col 15: +" 
    assert Parser(source).parse() != "success"

def testcase_54():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_55():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_56():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_57():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_58():
    """
    Switch thiếu dấu ngoặc nhọn bao quanh body.
    """
    source = """
    void main() {
        switch (x) 
            case 1: break;
    }
    """
    expected = "Error on line 4 col 12: case"
    assert Parser(source).parse() == expected

def testcase_59():
    """
    Break có giá trị trả về (như return).
    """
    source = """
    struct Agent {
        int id;
        float energy;
        bool isAlive;
    };

    struct Environment {
        int temperature;
        int entityCount;
    };

    void main() {
        Agent bot;
        Environment world;
        bot.energy = 100.0;
        
        while (bot.isAlive) {
            float decay = 0.5;
            
            if (world.temperature > 40) {
                {
                    // Lỗi: break không được phép mang theo giá trị (giống return)
                    break 10;
                }
            }
            
            bot.energy = bot.energy - decay;
            if (bot.energy < 0) {
                bot.isAlive = false;
            }
        }
    }
    """
    expected = "Error on line 24 col 26: 10"
    assert Parser(source).parse() == expected

def testcase_60():
    """
    Continue bên ngoài vòng lặp (Semantic check vs Syntax).
    """
    source = """
    void main() {
        while(1) {
            continue label;
        }
    }
    """
    expected = "Error on line 4 col 21: label"
    assert Parser(source).parse() == expected

def testcase_61():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_62():
    source = """
    void main() {
        int x = -a * !b;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_63():
    source = """
    void main() {
        int x = a + b * c % d - e;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_64():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_65():
    source = """
    void main() {
        auto check = a < b == c >= d;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_66():
    source = """
    void main() {
        while (a == b && c != d) {}
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_67():
    source = """
    void main() {
        if (a || b && c) {}
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_68():
    source = """
    void main() {
        x = a || b;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_69():
    source = """
    void main() {
        int x = a - b - c;
        float y = a / b / c;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_70():
    source = """
    void main() {
        a = b = c = 0;
        bool check = !!x;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_71():
    source = """
    void main() {
        int x = (a + b) * c;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_72():
    source = """
    void main() {
        int val = rect.topLeft.x;
        person.address.street = "Main St";
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_73():
    """
    Function Call trong biểu thức phức tạp.
    """
    source = """
    struct Item {
        int id;
        float price;
        int quantity;
    };

    struct Cart {
        Item product;
        float discountRate;
    };

    float calculateTax(float amount, float rate) {
        return amount * rate;
    }

    float getGlobalServiceFee() {
        return 5.50;
    }

    void main() {
        Cart userCart;
        float baseTax = 0.08;
        float shipping = 15.0;

        float total = calculateTax(userCart.product.price * userCart.product.quantity, baseTax) 
                      + getGlobalServiceFee() * userCart.discountRate 
                      + shipping;

        if (total > 1000.0) {
            {
                applyVoucher(total, "FREESHIP");
            }
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_74():
    """
    Struct Literal trong Argument List.
"""
    source = """
    struct Point2D {
        int x;
        int y;
    };

    struct Color {
        float r;
        float g;
        float b;
    };

    struct Transform {
        Point2D position;
        float rotation;
    };

    void renderSprite(Point2D pos, Color tint, float alpha) {
        return;
    }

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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_75():
    """
    Struct Literal lồng nhau.
    """
    source = """
    struct Point {
        int x;
        int y;
    };

    struct Dimension {
        int width;
        int height;
    };

    struct Margin {
        Point topLeft;
        Point bottomRight;
    };

    struct UIElement {
        Dimension size;
        Margin padding;
        float opacity;
    };

    void main() {
        Point p = {10, 20};
        
        Margin m = {{5, 5}, {5, 5}};
        
        UIElement button = {{200, 50}, {{10, 10}, {10, 10}}, 0.95};
        
        UIElement window = {
            {1024, 768}, 
            {
                {0, 0}, 
                {0, 0}
            }, 
            1.0
        };

        auto windowPos = p;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_76():
    """
    Assignment vào R-value (Giá trị không gán được).
    """
    source = """
    struct Vector {
        float x;
        float y;
    };

    struct Matrix {
        Vector row1;
        Vector row2;
    };

    void main() {
        int x = 50;
        float y = 100.5;
        Vector v = {1.0, 2.0};
        
        v.x = 10.0;
        
        10 = x;

        Matrix m;
        m.row1.x = v.x + y;
    }
    """
    expected = "Error on line 19 col 11: ="
    assert Parser(source).parse() == expected

def testcase_77():
    """
     Missing operand (Toán tử hai ngôi thiếu vế phải hoặc toán tử lặp).
    """
    source = """
    struct Matrix2D {
        float m11;
        float m12;
        float m21;
        float m22;
    };

    struct PhysicsEngine {
        float friction;
        float gravity;
    };

    void main() {
        Matrix2D transform;
        PhysicsEngine world;
        float scale = 1.5;
        float delta = 0.001;

        transform.m11 = 1.0;
        transform.m22 = 1.0;

        float result = scale + * delta;

        float finalVelocity = world.gravity - world.friction;
    }
    """
    expected = "Error on line 23 col 31: *"
    assert Parser(source).parse() == expected

def testcase_78():
    """
    Mismatched Parentheses (Thiếu ngoặc đóng trong biểu thức phức tạp).
 """
    source = """
    struct Loan {
        float principal;
        float annualRate;
        int months;
    };

    struct BankSystem {
        float baseInterest;
        float serviceFee;
    };

    void main() {
        Loan myLoan;
        BankSystem bank;
        
        myLoan.principal = 5000.0;
        myLoan.annualRate = 0.05;
        bank.serviceFee = 10.5;

        float monthlyPayment = (myLoan.principal * (bank.baseInterest + myLoan.annualRate / 12) + bank.serviceFee;

        int status = 1;
    }
    """
    expected = "Error on line 21 col 113: ;"
    assert Parser(source).parse() == expected

def testcase_79():
    """
    Sử dụng toán tử không tồn tại.
    """
    source = """
    struct Resource {
        int id;
        int quantity;
        float weight;
    };

    struct Warehouse {
        Resource items;
        int capacity;
    };

    void main() {
        Warehouse wh;
        wh.capacity = 1000;
        wh.items.quantity = 500;
        
        int incoming = 150;
        float scaleFactor = 1.2;

        wh.items.quantity += incoming;

        wh.items.weight = 10.5 * scaleFactor;
    }
    """
    expected = "Error on line 21 col 27: ="
    assert Parser(source).parse() == expected

def testcase_80():
    source = """
    void main() {
        auto complicated = (a + b * c) > (d / e) && !f || g.h != k;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_81():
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
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_82():
    """
    Struct lồng Struct và truy xuất sâu nhiều cấp.
    """
    source = """
    struct Vector3 {
        float x;
        float y;
        float z;
    };

    struct Transform {
        Vector3 position;
        Vector3 rotation;
        float scale;
    };

    struct Entity {
        int id;
        Transform localTransform;
        bool isActive;
    };

    struct World {
        Entity player;
        Entity camera;
    };

    void main() {
        World gameWorld;
        float offset = 5.5;

        gameWorld.player.localTransform.position.x = 0.0;
        gameWorld.camera.localTransform.position.y = gameWorld.player.localTransform.position.y + offset;

        if (gameWorld.player.isActive) {
            {
                gameWorld.player.localTransform.scale = 1.0;
            }
        }

        float currentZ = gameWorld.camera.localTransform.rotation.z;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_83():
    """
    Function call returning struct used for member access.
    """
    source = """
    struct Point { int x; int y; };
    Point getPoint() { Point p = {1, 2}; return p; }
    void main() {
        int val = getPoint().x;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_84():
    source = """
    struct Point { int x; int y; };
    void draw(Point p) {}
    void main() {
        draw({10, 20});
        draw({5, 5});
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_85():
    """
    Biểu thức điều khiển For loop cực kỳ phức tạp.
    """
    source = """
    struct Sensor {
        int id;
        int battery;
        float signal;
    };

    struct Network {
        int nodeCount;
        float threshold;
    };

    int getNextActiveNode(int currentId, float limit) {
        return currentId + 1;
    }

    void main() {
        Network mesh;
        mesh.nodeCount = 256;
        mesh.threshold = 0.75;
        
        Sensor current;
        int scanCount = 0;

        for (auto i = 0; (current.id = getNextActiveNode(i, mesh.threshold)) < mesh.nodeCount && scanCount != 100; scanCount = scanCount + 1) {
            
            if (current.battery < 10) {
                {
                    // Xử lý logic bên trong vòng lặp
                    logAlert(current.id);
                    break;
                }
            }

            i = current.id;
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_86():
    """
    Switch với Empty Body {}.
    """
    source = """
    struct DeviceStatus {
        int statusCode;
        bool isActive;
    };

    struct Controller {
        DeviceStatus device;
        int firmwareVersion;
    };

    void logSystemReady() {
        return;
    }

    void main() {
        Controller master;
        master.device.statusCode = 200;
        master.device.isActive = true;

        switch (master.device.statusCode) {
        }

        if (master.device.isActive) {
            {
                switch (master.firmwareVersion) {}
            }
        }

        logSystemReady();
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_87():
    """
    Switch với Default nằm ở trên cùng hoặc giữa.
    """
    source = """
    void main() {
        switch (x) {
            default: printInt(0); break;
            case 1: printInt(1); break;
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_88():
    """
    Biểu thức Unary lồng nhau phức tạp.
    """
    source = """
    struct Sensor {
        int threshold;
        bool active;
    };

    int getReading() {
        return 10;
    }

    void main() {
        Sensor s;
        s.threshold = 50;
        s.active = true;

        int x = -(!(-(+5)));

        bool flag = !(-(+s.threshold) > 0);

        int result = -+-+getReading();

        if (!!s.active) {
            {
                s.threshold = -x;
            }
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_89():
    """
    String literal với escape sequences đầy đủ.
    """
    source = """
    void main() {
        string s = "\\n \\t \\r \\\" \\\\ \\b \\f";
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_90():
    """
    Test 90: Error - Illegal Escape Sequence trong chuỗi.
    """
    source = """
    void main() {
    string s = "\\x01";
    }
    """
    expected = r'Illegal Escape In String: \x'
    assert Parser(source).parse() == expected

def testcase_91():
    """
    Nested Struct Definition.
    """
    source = """
    struct A {
        struct B { int x; };
    };
    void main() {}
    """
    expected = "Error on line 3 col 8: struct"
    assert Parser(source).parse() == expected

def testcase_92():
    """
    Function inside Function (Nested Function).
    """
    source = """
    struct DeviceConfig {
        int bufferSize;
        bool interruptEnabled;
    };

    void sendPacket(int id) {
        return;
    }

    void main() {
        DeviceConfig eth0;
        eth0.bufferSize = 1024;
        
        int status = 1;

        if (status == 1) {
            void inner(int x) {
                return;
            }
        }
        
        sendPacket(status);
    }
    """
    expected = "Error on line 18 col 12: void"
    assert Parser(source).parse() == expected

def testcase_93():
    """
    Missing type in parameter list (Trailing comma + missing type).
    """
    source = """
    void func(int a, ) {
    }
    void main() {}
    """
    expected = "Error on line 2 col 21: )"
    assert Parser(source).parse() == expected

def testcase_94():
    """
    Switch missing case expression.
    """
    source = """
    void main() {
        switch (x) {
            case : break;
        }
    }
    """
    expected = "Error on line 4 col 17: :"
    assert Parser(source).parse() == expected

def testcase_95():
    """
    `if` statement missing parentheses around condition.
    """
    source = """
    struct StreamBuffer {
        int capacity;
        int head;
        int tail;
    };

    struct Controller {
        StreamBuffer buffer;
        bool isActive;
    };

    void main() {
        Controller master;
        master.isActive = true;
        master.buffer.capacity = 1024;

        int currentLoad = master.buffer.head - master.buffer.tail;

        if currentLoad > master.buffer.capacity {
            master.isActive = false;
        }

        bool result = master.isActive;
    }
    """
    expected = "Error on line 20 col 11: currentLoad"
    assert Parser(source).parse() == expected

def testcase_96():
    """
    Using 'auto' in struct member declaration.
    """
    source = """
    struct Bad {
        auto x;
    };
    void main() {}
    """
    expected = "Error on line 3 col 8: auto"
    assert Parser(source).parse() == expected

def testcase_97():
    """
    Unclosed string literal spanning multiple lines without escapes.
    """
    source = """
    void main() {
        string s = "This is an unclosed
        string";
    }
    """
    expected = "Unclosed String: This is an unclosed"
    assert Parser(source).parse() == expected

def testcase_98():
    """
    Chained Assignment with function calls.
    """
    source = """
    int f() { return 1; }
    void main() {
        int x; int z;
        (x = f()) = z;
    }
    """
    expected = "Error on line 5 col 18: ="
    assert Parser(source).parse() == expected

def testcase_99():
    """
    Main function as a valid entry point.
    """
    source = """
    struct CPUConfig {
        int coreCount;
        float clockSpeed;
    };

    struct SystemState {
        CPUConfig cpu;
        bool isSecureBoot;
        string kernelVersion;
    };

    void initializeHardware(int cores, float speed) {
        return;
    }

    void main() {
        SystemState sys;
        sys.cpu.coreCount = 8;
        sys.cpu.clockSpeed = 3.5;
        sys.isSecureBoot = true;
        sys.kernelVersion = "TyC-OS v1.0.26";

        if (sys.isSecureBoot) {
            initializeHardware(sys.cpu.coreCount, sys.cpu.clockSpeed);
            printString(sys.kernelVersion);
        } else {
            printString("Warning: Insecure Boot");
        }

        int retry = 0;
        while (retry < 3) {
            {
                retry = retry + 1;
            }
        }

        printString("System Ready.");
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected

def testcase_100():
    """
    The Universe Simulation.
    """
    source = """
    struct Point { float x; float y; float z; };
    struct Physics { Point velocity; float mass; float friction; };
    struct Entity { int id; Physics properties; bool isActive; string tag; };
    struct Galaxy { Entity ship100; int shipCount; float gravityConstant; };

    int logEvent(string msg, int level) {
        printString(msg);
        return level * 10;
    }

    float calculateOrbit(float r, float m1, float m2) {
        return (r * r) + (m1 - m2) / 2.0;
    }

    void main() {
        Galaxy milkyWay;
        milkyWay.shipCount = 2;
        milkyWay.gravityConstant = 6.67e-11;

        milkyWay.ship = {1, {{0.0, 0.0, 0.0}, 500.0, 0.01}, true, "Flagship"};
        milkyWay.ship = {2, {{10.5, -5.0, 2.2}, 150.0, 0.05}, true, "Scout"};

        auto totalEnergy = 0.0;
        int systemStatus = 0;

        while (systemStatus >= 0) {

            for (auto i = 0; i < milkyWay.shipCount; i = i + 1) {
                
                { // Anonymous block 1
                    Entity s = milkyWay.ship;
                    
                    float force = -calculateOrbit(s.properties.velocity.x, s.properties.mass, 1000.0) 
                                  + (milkyWay.gravityConstant * 5.0) / !(s.isActive);

                    for (auto j = 0; j < 3; j++) {
                        if (force > 500.0 || !!s.isActive && (i != j)) {
                            switch (s.id) {
                                case 1: 
                                    s.properties.velocity.z = s.properties.velocity.z + 0.1;
                                    break;
                                case 2: {
                                    s.isActive = false;
                                    logEvent("Ship Disabled", 3);
                                } break;
                                default: 
                                    continue;
                            }
                        } else {
                            // Empty block
                        }
                    }
                    
                    totalEnergy = totalEnergy + force;
                }

                if (totalEnergy > 1000000.0) {
                    systemStatus = -1; // Terminate simulation
                }
            }

            if (systemStatus == -1) break;
            
            logEvent("Cycle Complete", 1);
            if (logEvent("Wait", 0) == 0) { systemStatus = -1; }
        }

        printString("Simulation Ended Successfully.");
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


# def test_022():   
#     source = """
# void main () {
#     return a++--++--;
#     return ++--++--a++--++--;
# }
# """
#     expected = "success"
#     assert Parser(source).parse() == expected
