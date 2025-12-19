from antlr4 import *
from grammar.generated.LaravelDSLLexer import LaravelDSLLexer
from grammar.generated.LaravelDSLParser import LaravelDSLParser

with open("test.dsl", "r", encoding="utf-8") as f:
    code = f.read()

input_stream = InputStream(code)
lexer        = LaravelDSLLexer(input_stream)
stream       = CommonTokenStream(lexer)
parser       = LaravelDSLParser(stream)

tree = parser.start_rule()
print(tree.toStringTree(recog=parser))