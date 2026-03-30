"""
Lexer test cases for TyC compiler
TODO: Implement 100 test cases for lexer
"""

import pytest
from tests.utils import Tokenizer

# # ========== Simple Test Cases (10 types) ==========
# def test_keyword_auto():
#     """1. Keyword"""
#     tokenizer = Tokenizer("auto")
#     assert tokenizer.get_tokens_as_string() == "auto,<EOF>"


# def test_operator_assign():
#     """2. Operator"""
#     tokenizer = Tokenizer("=")
#     assert tokenizer.get_tokens_as_string() == "=,<EOF>"


# def test_separator_semi():
#     """3. Separator"""
#     tokenizer = Tokenizer(";")
#     assert tokenizer.get_tokens_as_string() == ";,<EOF>"


# def test_integer_single_digit():
#     """4. Integer literal"""
#     tokenizer = Tokenizer("5")
#     assert tokenizer.get_tokens_as_string() == "5,<EOF>"


# def test_float_decimal():
#     """5. Float literal"""
#     tokenizer = Tokenizer("3.14")
#     assert tokenizer.get_tokens_as_string() == "3.14,<EOF>"


# def test_string_simple():
#     """6. String literal"""
#     tokenizer = Tokenizer('"hello"')
#     assert tokenizer.get_tokens_as_string() == "hello,<EOF>"


# def test_identifier_simple():
#     """7. Identifier"""
#     tokenizer = Tokenizer("x")
#     assert tokenizer.get_tokens_as_string() == "x,<EOF>"


# def test_line_comment():
#     """8. Line comment"""
#     tokenizer = Tokenizer("// This is a comment")
#     assert tokenizer.get_tokens_as_string() == "<EOF>"


# def test_integer_in_expression():
#     """9. Mixed: integers and operator"""
#     tokenizer = Tokenizer("5+10")
#     assert tokenizer.get_tokens_as_string() == "5,+,10,<EOF>"


# def test_complex_expression():
#     """10. Complex: variable declaration"""
#     tokenizer = Tokenizer("auto x = 5 + 3 * 2;")
#     assert tokenizer.get_tokens_as_string() == "auto,x,=,5,+,3,*,2,;,<EOF>"      


# ========== 100 TESTCASE ==========

def test_001():
    source = """\t\r\n
    /* This is a block comment so // has no meaning here */
    // This is a line comment
"""
    expected = "<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_002():
    source = "@"
    expected = "Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_003():
    source = "auto auto1 int int1 float float1 string string1"
    expected = "auto,auto1,int,int1,float,float1,string,string1,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_004():
    source = "+ ++ - --"
    expected = "+,++,-,--,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_005():
    source = "phamtanthanh2005"
    expected = "phamtanthanh2005,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_006():
    source = "0   100   255   2500   -45    600 -300 250 18012005"
    expected = "0,100,255,2500,-,45,600,-,300,250,18012005,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_007():
    source = "0.0   3.14   -2.5   1.23e4   5.67E-2   1.   .5"
    expected = "0.0,3.14,-,2.5,1.23e4,5.67E-2,1.,.5,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_008():
    source = """
    "This is a string containing tab \\t"
    "He asked me: \\"Where is John?\\""
"""
    expected = "This is a string containing tab \\t,He asked me: \\\"Where is John?\\\",<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_009():
    source = """
    "This is a string \n containing tab \\t"
"""
    expected = "Unclosed String: This is a string "
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_010():
    source = """
    "This is a string \\z containing tab \\t"
"""
    expected = "Illegal Escape In String: This is a string \\z"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_011():
    """Test all keywords"""
    source = "auto break case continue default else float for if int return string struct switch void while"
    expected = "auto,break,case,continue,default,else,float,for,if,int,return,string,struct,switch,void,while,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_012():
    """Test identifiers that start with keywords"""
    source = "automated breakable case1 continue_loop default_val elseIf floaty forLoop ifTrue integer returnVal stringify structure switchBoard voided whileLoop"
    expected = "automated,breakable,case1,continue_loop,default_val,elseIf,floaty,forLoop,ifTrue,integer,returnVal,stringify,structure,switchBoard,voided,whileLoop,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_013():
    """Test all identifiers"""
    source = "myVar MyVar MYVAR _myVar my_var myVar2005 _var _123 var_123 ___"
    expected = "myVar,MyVar,MYVAR,_myVar,my_var,myVar2005,_var,_123,var_123,___,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_014():
    """Test invalid identifiers"""
    source = "123var #123var"
    expected = "123,var,Error Token #"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_015():
    """Test various valid float"""
    source = ".5 1. 0.0 10. 99.99 8386."
    expected = ".5,1.,0.0,10.,99.99,8386.,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_016():
    """Test scientific notation"""
    source = "1e4 1.e4 1.2e4 2E5 .3e+56 .1563E-1"
    expected = "1e4,1.e4,1.2e4,2E5,.3e+56,.1563E-1,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_017():
    """Test scientific notation with signed exponents"""
    source = "1e+4 1e-4 5.5E-2"
    expected = "1e+4,1e-4,5.5E-2,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_018():
    """Distinguish between member access dot and float"""
    source = "obj.member .5 1. 1.2 i.loveu oxy.z"
    expected = "obj,.,member,.5,1.,1.2,i,.,loveu,oxy,.,z,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_019():
    """Test empty string"""
    source = '""'
    expected = ",<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_020():
    """Test all valid escape sequences"""
    # \b \f \r \n \t \" \\
    source = r'"\b \f \r \n \t \" \\"'
    expected = r"\b \f \r \n \t \" \\,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_021():
    """Test strings containing keywords"""
    source = '"if while struct" if while struct'
    expected = "if while struct,if,while,struct,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_022():
    """Test two-character operators"""
    source = "== != <= >= || && ++ --"
    expected = "==,!=,<=,>=,||,&&,++,--,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_023():
    """Ensure greedy matching for operators"""
    source = "=== !=== <== >== &&&"
    source = "== = != = <= = >= ="
    expected = "==,=,!=,=,<=,=,>=,=,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_024():
    """Test basic arithmetic"""
    source = "+ - * / %"
    expected = "+,-,*,/,%,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_025():
    """Test all separators"""
    source = "{ } ( ) ; , :"
    expected = "{,},(,),;,,,:,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_026():
    """Test block comments with multiple stars inside"""
    source = "/* This ** comment *** has **** stars */ auto // comment"
    expected = "auto,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_027():
    """Test that comments do not nest and ignore delimiters of other types"""
    source = "/* // ignored */ int float // /* ignored this block */"
    expected = "int,float,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_028():
    """Test illegal characters not in the alphabet"""
    source = "int # var"
    expected = "int,Error Token #"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_029():
    """Test string with illegal escape sequence"""
    source = '"Hello \\a World, I am from VN"'
    expected = "Illegal Escape In String: Hello \\a"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_030():
    """Test illegal escape at the very end of a string"""
    source = '"End with \\"'
    source = '"End with \\k"'
    expected = "Illegal Escape In String: End with \\k"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_031():
    """Test string unclosed due to newline"""
    source = '"Line 1\nLine 2\nLine3\nLine4\nLine5\nLine6\nLine7"'
    expected = "Unclosed String: Line 1"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_032():
    """Test string unclosed at End Of File"""
    source = '"Unclosed at EOF'
    expected = "Unclosed String: Unclosed at EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_033():
    """Test zero as integer literal"""
    source = "0 00"
    source = "0 05 011 099 033 012 033 08386" 
    expected = "0,05,011,099,033,012,033,08386,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_034():
    """Lexing a full struct structure"""
    source = "struct Point { int x; int y; int z; };"
    expected = "struct,Point,{,int,x,;,int,y,;,int,z,;,},;,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_035():
    """Test lexer separation without whitespace"""
    source = "if(a==b){x=1;}"
    expected = "if,(,a,==,b,),{,x,=,1,;,},<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_036():
    """Ensure logical (!) and (!=) are distinct"""
    source = "! !="
    expected = "!,!=,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_037():
    """Test comment indicator at EOF"""
    source = "/ // // // / / / /" # DIV
    expected = "/,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_038():
    """Test div followed by mul vs start of block comment"""
    source = "a / * b * / /* This is comment */"
    expected = "a,/,*,b,*,/,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_039():
    """Test strings with escaped quotes inside"""
    source = r'"Quote: \" inside string"'
    expected = r'Quote: \" inside string,<EOF>'
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_040():
    """Test that mixed case keywords are identifiers"""
    source = "Auto Int Float While auto int float while"
    expected = "Auto,Int,Float,While,auto,int,float,while,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_041():
    """Test whitespace characters including Form Feed and Carriage Return"""
    source = "auto\f\r int \t\n float \t\f\r\n string"
    expected = "auto,int,float,string,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_042():
    """Test Unclosed Block Comment"""
    source = "/* This is an unclosed comment"
    expected = "/,*,This,is,an,unclosed,comment,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_043():
    """Dot without surrounding digits vs Member Access"""
    source = "1. .65 .e2"
    expected = "1.,.65,.,e2,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_044():
    """Exponent without digits"""
    source = "1.e2 1.e 256e"
    expected = "1.e2,1.,e,256,e,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_045():
    """Exponent with sign but no digits"""
    source = "1.e+ 99.e-"
    expected = "1.,e,+,99.,e,-,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_046():
    """Test consecutive dots"""
    source = "1..2 1...2 3....9"
    expected = "1.,.2,1.,.,.2,3.,.,.,.9,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_047():
    """Test Identifier and Integer strict separation"""
    source = "123abc abc123"
    expected = "123,abc,abc123,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_048():
    """Test String with heavy escaping"""
    source = r'"a \\ b \" c"'
    expected = r'a \\ b \" c,<EOF>'
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_049():
    """Test String containing comment delimiters"""
    source = '"/* comment */ // comment"'
    expected = "/* comment */ // comment,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_050():
    """Test Comment containing string delimiters"""
    source = "/* \"string\" */ int float // comment here"
    expected = "int,float,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_051():
    """Test Illegal Escape"""
    source = r'"Hex \x01"'
    expected = r"Illegal Escape In String: Hex \x"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_052():
    """Test Illegal Escape"""
    source = r'"Number \1"'
    expected = r"Illegal Escape In String: Number \1"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_053():
    """Test Illegal Character: Bracket"""
    source = "int a[9999];"
    expected = "int,a,Error Token ["
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_054():
    """Test Illegal Character: ? """
    source = "auto x = (condition) ? 1 : 0;"
    expected = "auto,x,=,(,condition,),Error Token ?"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_055():
    """Test tricky block comment boundaries"""
    source = "/**/ /*/*/"
    expected = "<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_056():
    """Test Decrement vs Minus"""
    source = "---"
    expected = "--,-,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_057():
    """Test Increment vs Plus vs PlusPlus"""
    source = "+++"
    expected = "++,+,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_058():
    """Test identifiers with underscores"""
    source = "_ __ __init__ var_ _"
    expected = "_,__,__init__,var_,_,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_059():
    """Test Float starting with zero vs Zero Int"""
    source = "0.0 0 0. .0"
    expected = "0.0,0,0.,.0,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_060():
    source = "1.2e+2-3 1.2e+2 - 3"
    expected = "1.2e+2,-,3,1.2e+2,-,3,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_061():
    """Test strings with extended ASCII characters"""
    source = '"\xf1 \t\f \xf1"'
    expected = "\xf1 \t\f \xf1,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_062():
    """
    Test characters outside Extended ASCII range
    """
    source = 'Hello 🌎, this is icon'
    expected = "Hello,Error Token 🌎"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_063():
    """
    Test integer literals with leading zeros.
    """
    source = "007 + 0008           "
    expected = "007,+,0008,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_064():
    """
    Test ambiguous float  involving 'e' and signs.
    """
    source = "1.e+2.3"
    expected = "1.e+2,.3,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_065():
    """
    Test comments inserted in the middle of potential float sequences.
    """
    source = "96./*iloveusomuch*/.2e42"
    expected = "96.,.2e42,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_066():
    """
    Test characters valid in C but invalid in TyC
    """
    source = "a & b | c"
    expected = "a,Error Token &"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_067():
    """
    Test illegal hex escape sequence.
    """
    source = '"\\x01"'
    expected = "Illegal Escape In String: \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_068():
    """
    Test illegal unicode escape sequence.
    """
    source = '"\\u123456789"'
    expected = "Illegal Escape In String: \\u"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_069():
    """
    Test that Illegal Escape is detected BEFORE Unclosed String.
    """
    source = '"abc\\y\n'
    expected = "Illegal Escape In String: abc\\y"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_070():
    """
    Test a string containing many valid backslashes.
    """
    source = r'"\\\\ \""'
    expected = r'\\\\ \",<EOF>'
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_071():
    """
    Test unclosed string spanning multiple lines (Error).
    """
    source = '"Start line\nEnd line"'
    expected = "Unclosed String: Start line"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_072():
    """
    Test unclosed string ending with a backslash at EOF.
    """
    source = '"ilu\\'
    expected = "Unclosed String: ilu\\"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_073():
    """
    Test tricky usage of separators often seen in struct init.
    """
    source = "{(a,b):c;}"
    expected = "{,(,a,,,b,),:,c,;,},<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_074():
    """
    Test operators that look like compound assignment (+=)
    """
    source = "a+=b -= c"
    expected = "a,+,=,b,-,=,c,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_075():
    """
    Test distinction between Float starting with dot and Member Access.
    """
    source = "a.b a.1 .1 p.tt"
    expected = "a,.,b,a,.1,.1,p,.,tt,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_076():
    """
    Test sequences that look like chained exponents.
    """
    source = "1e2e3"
    expected = "1e2,e3,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_077():
    """
    Test recovery after multiple error tokens.
    """
    source = "auto | int @ float"
    expected = "auto,Error Token |"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_078():
    """
    Test raw tab in string.
    """
    source = '"Col1\tCol2\tCol2\tCol2\tCol2\tCol2"'
    expected = "Col1\tCol2\tCol2\tCol2\tCol2\tCol2,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_079():
    """
    Test a complex expression with no spaces to ensure maximal munch.
    """
    source = "if(x<=y&&!z){return-1;       }"
    expected = "if,(,x,<=,y,&&,!,z,),{,return,-,1,;,},<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_080():
    """
    Test sequence of different literals with minimal spacing.
    """
    source = '"s"1.2 3 "1.235"'
    expected = "s,1.2,3,1.235,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_081():
    """
    Test Unsupported Character: Tilde (~).
    """
    source = "int x = ~1;"
    expected = "int,x,=,Error Token ~"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_082():
    """
    Test Unsupported Character: Caret (^)
    """
    source = "x = a ^ b;"
    expected = "x,=,a,Error Token ^"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_083():
    """
    Test Unsupported Character: Backtick (`)
    """
    source = "`variable phamtanthanh`"
    expected = "Error Token `"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_084():
    """
    Test Maximal Munch (Longest Match) for Plus.
    """
    source = "+++++"
    expected = "++,++,+,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_085():
    """
    Test Maximal Munch (Longest Match) for Minus.
    """
    source = "-----"
    expected = "--,--,-,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_086():
    """
    Test Maximal Munch for Equals.
    """
    source = "=== ===="
    expected = "==,=,==,==,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_087():
    """
    Test Relational Operators sequences.
    """
    source = "<<<"
    expected = "<,<,<,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_088():
    """
    Test Illegal Escape: \\c
    """
    source = r'"\c"'
    expected = "Illegal Escape In String: \\c"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_089():
    """
    Test Illegal Escape: \0
    """
    source = r'"\0"'
    expected = "Illegal Escape In String: \\0"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_090():
    """
    Test Illegal Escape appearing after valid escapes.
    """
    source = r'"\n\t\z"'
    expected = "Illegal Escape In String: \\n\\t\\z"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_091():
    """
    Test String containing escaped quotes.
    """
    source = r'"\"\"\""'
    expected = r'\"\"\",<EOF>'
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_092():
    """
    Test adjacent string literals (TyC does not auto-concatenate, they are separate tokens).
    """
    source = '"Hello""World""I""FROM""VN"'
    expected = "Hello,World,I,FROM,VN,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_093():
    """
    Test boundary: Integer immediately followed by Identifier.
    """
    source = "123abc123abc"
    expected = "123,abc123abc,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_094():
    """
    Float immediately followed by Identifier.
    """
    source = "1.2abc abc123.4"
    expected = "1.2,abc,abc123,.4,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_095():
    """
    Identifier immediately followed by number.
    """
    source = "abc123e-65"
    expected = "abc123e,-,65,<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_096():
    """
    Test Block comment that looks like it closes early but doesn't.
    """
    source = "/* * / */"
    expected = "<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_097():
    """
    Test Unclosed String that ends with a valid escape character at EOF.
    """
    source = r'"abc\n'
    expected = "Unclosed String: abc\\n"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_098():
    """
    Test Lexing of a compact switch-case block.
    """
    source = "switch(x){case 1:break;default:}"
    expected = "switch,(,x,),{,case,1,:,break,;,default,:,},<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_099():
    """
    Test tightly packed separators.
    """
    source = "{}[];,:"
    expected = "{,},Error Token ["
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_100():
    """
    Test an empty source file.
    """
    source = ""
    expected = "<EOF>"
    assert Tokenizer(source).get_tokens_as_string() == expected


# def testcase_044():
#     source = ">> **"
#     expected = ">,>,*,*,<EOF>"
#     assert Tokenizer(source).get_tokens_as_string() == expected
