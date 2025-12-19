from antlr4 import FileStream, CommonTokenStream
from grammar.generated.LaravelDSLLexer import LaravelDSLLexer
from grammar.generated.LaravelDSLParser import LaravelDSLParser

from LaravelDSLVisitor import ASTVisitor


def run_file(filename):
    # ============================================================
    # 1. MEMBACA FILE DSL (TAHAP INPUT)
    # ============================================================

    input_stream = FileStream(filename, encoding="utf-8")
    """
    - File DSL dibaca PER KARAKTER, bukan per baris
    - ANTLR membutuhkan input dalam bentuk character stream
    - Pada tahap ini, BELUM ADA grammar, token, atau struktur
    
    Contoh isi internal (konseptual):
    'r' 'e' 's' 'o' 'u' 'r' 'c' 'e' ' '
    'u' 's' 'e' 'r' 's' ' '
    'U' 's' 'e' 'r' 'C' 'o' 'n' 't' 'r' 'o' 'l' 'l' 'e' 'r'
    
    - Input masih berupa teks mentah
    - Tidak tahu mana keyword, identifier, atau aturan bahasa
    """

    # ============================================================
    # 2. LEXER: KARAKTER → TOKEN
    # ============================================================

    lexer = LaravelDSLLexer(input_stream)
    """
    - Lexer dihasilkan otomatis oleh ANTLR dari file .g4
    - Lexer membaca character stream dari FileStream
    - Lexer mencocokkan karakter dengan aturan LEXER RULES
    
    Contoh hasil token (konseptual):
    RESOURCE("resource")
    ID("users")
    ID("UserController")
    
    - Lexer TIDAK tahu struktur kalimat
    - Lexer HANYA mengenali pola kata
    """

    token_stream = CommonTokenStream(lexer)
    """
    - CommonTokenStream adalah penampung token
    - Token disimpan agar bisa dibaca maju-mundur oleh parser
    - Parser TIDAK membaca lexer langsung, tapi melalui token stream
    """

    # ============================================================
    # 3. PARSER: TOKEN → PARSE TREE
    # ============================================================

    parser = LaravelDSLParser(token_stream)
    """
    - Parser juga dihasilkan otomatis dari file .g4
    - Parser menggunakan PARSER RULES (huruf kecil di grammar)
    - Parser memastikan urutan token VALID sesuai grammar
    """

    tree = parser.start_rule()
    """
    - start_rule() adalah entry point grammar
    - Parser membangun PARSE TREE (pohon sintaks)
    
    Contoh parse tree (konseptual):
    
    start_rule
     ├── resource_block
     │    ├── 'resource'
     │    ├── ID(users)
     │    └── ID(UserController)
     └── resource_block
          ├── 'resource'
          ├── ID(posts)
          └── ID(PostController)
    
    - Parse tree sangat terikat grammar
    - Banyak node teknis (keyword, simbol, dll)
    - BELUM cocok untuk generator
    """

    # ============================================================
    # 4. VISITOR: PARSE TREE → AST
    # ============================================================

    visitor = ASTVisitor()
    """
    - ASTVisitor adalah visitor buatan sendiri (custom)
    - Visitor berjalan di atas parse tree
    - Visitor mengekstrak MAKNA, bukan struktur grammar
    - Detail seperti keyword 'resource' dibuang
    """

    ast = [ visitor.visit(r) for r in tree.resource_block() ]
    """
    - tree.resource_block() mengambil SEMUA node resource_block
    - Setiap resource_block dikunjungi visitor satu per satu
    - visitor.visit(r) akan:
        • Membaca isi node parse tree
        • Mengambil data penting (nama, controller, dll)
        • Mengembalikan AST node (dict Python)
    
    Contoh return visitor:
    {
      "type": "resource",
      "name": "users",
      "controller": "UserController"
    }
    
    - ast adalah LIST dari AST node
    - Urutan AST sesuai urutan di file DSL
    """

    # ============================================================
    # 5. HASIL AKHIR: AST
    # ============================================================

    return ast
    """
    - AST adalah REPRESENTASI MAKNA PROGRAM DSL
    - AST TIDAK mengandung grammar atau token
    - AST inilah yang akan digunakan oleh generate.py
    """


def run_and_print(filename):
    """
    Menjalankan DSL dan MENAMPILKAN seluruh AST ke layar
    Digunakan untuk DEBUG dan VERIFIKASI struktur AST
    """
    import json

    ast = run_file(filename)

    print("========== HASIL AST ==========")
    print(json.dumps(ast, indent=2))
    print("========== END AST ==========")


if __name__ == "__main__":
    """
    - Jika file ini dijalankan langsung:
        python run_dsl.py
    - Maka DSL akan diparse dan AST ditampilkan
    - Bagian ini TIDAK dipakai oleh generate.py
    """
    run_and_print("test.dsl")