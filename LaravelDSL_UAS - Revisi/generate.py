#!/usr/bin/env python3
"""
generate.py
Membaca DSL (test.dsl) → jalankan run_dsl.run_file()
→ generate struktur proyek Laravel (versi sederhana) ke folder ./output
"""

import os
import sys
from datetime import datetime

# pastikan bisa import antlr & run_dsl
sys.path.append(os.getcwd())
sys.path.append(r"C:\Users\msofi\AppData\Local\Programs\Python\Python313\Lib\site-packages")

from run_dsl import run_file

import subprocess
import os

import shutil
import subprocess
import sys


# ============================================================
# COMPOSER / LARAVEL PROJECT SETU
# ===========================================================

def find_composer():
    """
    Cari composer executable secara portable.
    Return path composer jika ditemukan, else None
    """
    # 1. Cek di PATH (Linux / macOS / Windows)
    composer = shutil.which("composer")
    if composer:
        return composer

    # 2. Windows fallback
    composer = shutil.which("composer.bat")
    if composer:
        return composer

    return None


def ensure_laravel_project(project_dir, version="10.*"):
    if os.path.exists(os.path.join(project_dir, "artisan")):
        print("[✓] Laravel project already exists")
        return

    composer = find_composer()
    if not composer:
        print("\n[✗] Composer tidak ditemukan.")
        print("➡ Pastikan Composer sudah terinstall dan ada di PATH.")
        print("➡ Download: https://getcomposer.org/")
        sys.exit(1)

    print(f"[*] Using composer at: {composer}")
    print("[*] Creating Laravel project...")

    subprocess.run(
        [
            composer,
            "create-project",
            "laravel/laravel",
            project_dir,
            version
        ],
        check=True,
        shell=os.name == "nt"  # shell=True hanya untuk Windows
    )

    print("[✓] Laravel project created")



# ============================================================
# UTIL
# ============================================================

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)

def write_file(path: str, content: str):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[+] Wrote {path}")

def append_file(path: str, content: str):
    ensure_dir(os.path.dirname(path))
    exists = os.path.exists(path)
    with open(path, "a", encoding="utf-8") as f:
        # kalau file baru & belum ada tag php, tambahkan
        if not exists:
            f.write("<?php\n\n")
        f.write(content + "\n")
    print(f"[+] Appended {path}")

def php_array(arr):
    # ["a","b"] → ['a','b']
    inner = ", ".join(f"'{x}'" for x in arr)
    return f"[{inner}]"

def lcfirst(s: str) -> str:
    return s[0].lower() + s[1:] if s else s

def plural_basic(name: str) -> str:
    # plural versi sederhana
    if name.endswith("y") and len(name) > 1 and name[-2] not in "aeiou":
        return name[:-1] + "ies"
    if name.endswith("s"):
        return name + "es"
    return name + "s"

# ============================================================
# MODEL GENERATOR
# ============================================================

def generate_model(name: str, data: dict, root: str):
    fill = data.get("fillable", [])
    relations = data.get("relations", [])

    # fillable
    fill_lines = ""
    for f in fill:
        fill_lines += f'        "{f}",\n'

    # relasi
    relation_imports = set()
    relation_methods = ""

    target_models = set()

    for rel in relations:
        rtype = rel["type"]      # belongsTo / hasMany / ...
        target = rel["target"]   # "User", "OrderItem"
        target_models.add(target)

        method_name = ""
        return_type = ""
        call = ""

        if rtype == "belongsTo":
            relation_imports.add("use Illuminate\\Database\\Eloquent\\Relations\\BelongsTo;")
            method_name = lcfirst(target)
            return_type = "BelongsTo"
            call = "belongsTo"
        elif rtype == "hasMany":
            relation_imports.add("use Illuminate\\Database\\Eloquent\\Relations\\HasMany;")
            method_name = lcfirst(plural_basic(target))
            return_type = "HasMany"
            call = "hasMany"
        elif rtype == "hasOne":
            relation_imports.add("use Illuminate\\Database\\Eloquent\\Relations\\HasOne;")
            method_name = lcfirst(target)
            return_type = "HasOne"
            call = "hasOne"
        else:
            # fallback generic
            method_name = lcfirst(target)
            return_type = "mixed"
            call = rtype

        relation_methods += f"""
    public function {method_name}(): {return_type}
    {{
        return $this->{call}({target}::class);
    }}
"""

    # import relasi
    imports_str = ""
    if relation_imports:
        imports_str += "\n" + "\n".join(sorted(relation_imports))

    # import target model
    for tm in sorted(target_models):
        imports_str += f"\nuse App\\Models\\{tm};"

    code = f"""<?php

namespace App\\Models;

use Illuminate\\Database\\Eloquent\\Factories\\HasFactory;
use Illuminate\\Database\\Eloquent\\Model;{imports_str}

class {name} extends Model
{{
    use HasFactory;

    protected $fillable = [
{fill_lines}    ];{relation_methods}
}}
"""

    path = os.path.join(root, "app", "Models", f"{name}.php")
    write_file(path, code)

# ============================================================
# CONTROLLER GENERATOR
# ============================================================

def generate_controller(name: str, data: dict, root: str):
    methods = data.get("methods", [])
    model_class = name
    var = lcfirst(name)
    resource = plural_basic(var)

    method_blocks = ""

    # index
    if "index" in methods:
        method_blocks += f"""
    public function index()
    {{
        ${resource} = {model_class}::query()->latest()->paginate();
        return view('{resource}.index', compact('{resource}'));
    }}
"""

    # show
    if "show" in methods:
        method_blocks += f"""
    public function show({model_class} ${var})
    {{
        return view('{resource}.show', compact('{var}'));
    }}
"""

    # create (kalau kamu tambahkan di DSL nanti)
    if "create" in methods:
        method_blocks += f"""
    public function create()
    {{
        return view('{resource}.create');
    }}
"""

    # store
    if "store" in methods:
        method_blocks += f"""
    public function store(\\App\\Http\\Requests\\{name}Request $request)
    {{
        {model_class}::create($request->validated());
        return redirect()->route('{resource}.index');
    }}
"""

    # edit
    if "edit" in methods:
        method_blocks += f"""
    public function edit({model_class} ${var})
    {{
        return view('{resource}.edit', compact('{var}'));
    }}
"""

    # update
    if "update" in methods:
        method_blocks += f"""
    public function update(\\App\\Http\\Requests\\{name}Request $request, {model_class} ${var})
    {{
        ${var}->update($request->validated());
        return redirect()->route('{resource}.index');
    }}
"""

    # destroy
    if "destroy" in methods:
        method_blocks += f"""
    public function destroy({model_class} ${var})
    {{
        ${var}->delete();
        return redirect()->route('{resource}.index');
    }}
"""

    code = f"""<?php

namespace App\\Http\\Controllers;

use App\\Models\\{model_class};
use App\\Http\\Requests\\{name}Request;

class {name}Controller extends Controller
{{
{method_blocks}
}}
"""

    path = os.path.join(root, "app", "Http", "Controllers", f"{name}Controller.php")
    write_file(path, code)

# ============================================================
# REQUEST GENERATOR
# ============================================================

def generate_request(name: str, rules_dict: dict, root: str):
    rules_lines = []

    for key, val in rules_dict.items():
        # LOGIKA PERBAIKAN:
        # Cek apakah key-nya bernama "rules". 
        # Jika YA, berarti "val" berisi daftar nama field (['name', 'email']).
        # Kita harus loop isi "val" tersebut.
        if key == "rules":
            for field_name in val:
                rules_lines.append(f'            "{field_name}" => ["required"],')
        
        # Jika key BUKAN "rules" (misalnya sudah "name" atau "email"),
        # maka key itu sendiri adalah nama field-nya.
        else:
            rules_lines.append(f'            "{key}" => ["required"],')

    rules_str = "\n".join(rules_lines)

    code = f"""<?php

namespace App\\Http\\Requests;

use Illuminate\\Foundation\\Http\\FormRequest;

class {name}Request extends FormRequest
{{
    /**
     * Determine if the user is authorized to make this request.
     */
    public function authorize(): bool
    {{
        return true;
    }}

    /**
     * Get the validation rules that apply to the request.
     *
     * @return array<string, \\Illuminate\\Contracts\\Validation\\ValidationRule|array<mixed>|string>
     */
    public function rules(): array
    {{
        return [
{rules_str}
        ];
    }}
}}
"""
    path = os.path.join(root, "app", "Http", "Requests", f"{name}Request.php")
    write_file(path, code)

# ============================================================
# MIGRATION GENERATOR
# ============================================================

def parse_option(o):
    # menerima string: "unique", "nullable", "default=true", "10", "2"
    if isinstance(o, (int, float)):
        return o
    if not isinstance(o, str):
        return o
    if o.isdigit():
        return int(o)
    return o

def generate_migration(name: str, migration: dict, root: str):
    fields = migration.get("fields", [])
    table = plural_basic(name.lower())
    ts = datetime.now().strftime("%Y_%m_%d_%H%M%S")

    lines = []

    for f in fields:
        ftype = f["type"]
        fname = f["name"]
        opts_raw = f.get("options", [])
        opts = [parse_option(o) for o in opts_raw]

        if ftype == "id":
            lines.append("$table->id();")
            continue

        if ftype == "foreignId":
            line = f"$table->foreignId('{fname}')->constrained();"
            lines.append(line)
            continue

        # tipe umum
        if ftype == "decimal":
            # cari 2 angka dari opts
            nums = [o for o in opts if isinstance(o, int)]
            if len(nums) >= 2:
                line = f"$table->decimal('{fname}', {nums[0]}, {nums[1]})"
            else:
                line = f"$table->decimal('{fname}')"
        else:
            line = f"$table->{ftype}('{fname}')"

        # opsi
        for o in opts:
            if isinstance(o, str):
                if o == "unique":
                    line += "->unique()"
                elif o == "nullable":
                    line += "->nullable()"
                elif o.startswith("default="):
                    val = o.split("=", 1)[1]
                    if val in ("true", "false"):
                        line += f"->default({val})"
                    elif val.isdigit():
                        line += f"->default({val})"
                    else:
                        line += f"->default('{val}')"

        line += ";"
        lines.append(line)

    lines.append("$table->timestamps();")

    cols_str = "\n            ".join(lines)

    code = f"""<?php

use Illuminate\\Database\\Migrations\\Migration;
use Illuminate\\Database\\Schema\\Blueprint;
use Illuminate\\Support\\Facades\\Schema;

return new class extends Migration
{{
    public function up(): void
    {{
        Schema::create('{table}', function (Blueprint $table) {{
            {cols_str}
        }});
    }}

    public function down(): void
    {{
        Schema::dropIfExists('{table}');
    }}
}};
"""
    path = os.path.join(root, "database", "migrations", f"{ts}_create_{table}_table.php")
    write_file(path, code)

# ============================================================
# ROUTE GENERATOR
# ============================================================

def generate_route(name: str, route_block: dict, root: str):
    resource_flag = route_block.get("resource", False)
    web_flag = route_block.get("web", False)
    api_flag = route_block.get("api", False)

    res = plural_basic(name.lower())

    if resource_flag and web_flag:
        line = f"use App\\Http\\Controllers\\{name}Controller;\n\nRoute::resource('{res}', {name}Controller::class);"
        append_file(os.path.join(root, "routes", "web.php"), line)

    if resource_flag and api_flag:
        line = f"use App\\Http\\Controllers\\{name}Controller;\n\nRoute::apiResource('{res}', {name}Controller::class);"
        append_file(os.path.join(root, "routes", "api.php"), line)

# ============================================================
# FACTORY GENERATOR
# ============================================================

def guess_factory_value(ftype: str, fname: str):
    if ftype in ("string",):
        if "name" in fname:
            return "fake()->word()"
        if "slug" in fname:
            return "fake()->slug()"
        return "fake()->word()"
    if ftype in ("text",):
        return "fake()->paragraph()"
    if ftype in ("decimal", "integer", "int"):
        return "fake()->randomFloat(2, 0, 999)"
    if ftype == "boolean":
        return "fake()->boolean()"
    if ftype == "foreignId":
        return "1"
    return "null"

def generate_factory(name: str, factory_block: dict, migration: dict, root: str):
    fields = migration.get("fields", [])
    body_lines = []

    for f in fields:
        t = f["type"]
        n = f["name"]
        if t == "id":
            continue
        val = guess_factory_value(t, n)
        body_lines.append(f"            '{n}' => {val},")

    body_str = "\n".join(body_lines)

    code = f"""<?php

namespace Database\\Factories;

use Illuminate\\Database\\Eloquent\\Factories\\Factory;
use App\\Models\\{name};

class {name}Factory extends Factory
{{
    protected $model = {name}::class;

    public function definition(): array
    {{
        return [
{body_str}
        ];
    }}
}}
"""
    path = os.path.join(root, "database", "factories", f"{name}Factory.php")
    write_file(path, code)

# ============================================================
# SEEDER GENERATOR
# ============================================================

def generate_seeder(name: str, seeder_block: dict, factory_block: dict, root: str):
    seeder_name = seeder_block.get("name", f"{name}Seeder")
    count = factory_block.get("count", 10)

    code = f"""<?php

namespace Database\\Seeders;

use Illuminate\\Database\\Seeder;
use App\\Models\\{name};

class {seeder_name} extends Seeder
{{
    public function run(): void
    {{
        {name}::factory({count})->create();
    }}
}}
"""
    path = os.path.join(root, "database", "seeders", f"{seeder_name}.php")
    write_file(path, code)

# ============================================================
# SERVICE GENERATOR
# ============================================================

def generate_service(name: str, service_block: dict, root: str):
    logic = service_block.get("logic", f"{name}Service")

    code = f"""<?php

namespace App\\Services;

use App\\Models\\{name};

class {logic}
{{
    public function getAll()
    {{
        return {name}::all();
    }}
}}
"""
    path = os.path.join(root, "app", "Services", f"{logic}.php")
    write_file(path, code)

# ============================================================
# VIEW GENERATOR
# ============================================================

def generate_views(name: str, view_block: dict, migration_block: dict, root: str):
    if not view_block.get("enable", False):
        return

    res = plural_basic(name.lower()) # customers
    var = name.lower()               # customer
    base = os.path.join(root, "resources", "views", res)
    ensure_dir(base)

    # 1. SIAPKAN KOLOM UNTUK TABEL & INPUT FORM
    fields = migration_block.get("fields", [])
    
    # List untuk menampung string HTML
    inputs_create = []
    inputs_edit = []
    table_headers = []
    table_columns = []

    for f in fields:
        fname = f["name"]
        ftype = f["type"]

        # --- LOGIKA UNTUK TABEL INDEX ---
        # Kita masukkan semua field ke tabel kecuali id/foreignId jika ingin rapi
        # Tapi biar lengkap, kita masukkan nama kolomnya ke header
        table_headers.append(f"<th>{fname.capitalize()}</th>")
        
        # Dan datanya ke row
        table_columns.append(f"                    <td>{{{{ ${var}->{fname} }}}}</td>")


        # --- LOGIKA UNTUK FORM CREATE/EDIT (Sama seperti sebelumnya) ---
        if ftype in ["id", "foreignId"]:
            continue # Skip input manual untuk ID

        html_type = "text"
        if "email" in fname:
            html_type = "email"
        elif ftype in ["integer", "decimal", "float"]:
            html_type = "number"
        elif ftype == "date":
            html_type = "date"

        line_create = f'    <div style="margin-bottom: 10px;"><label>{fname.capitalize()}:</label><br><input type="{html_type}" name="{fname}" required></div>'
        inputs_create.append(line_create)

        line_edit = f'    <div style="margin-bottom: 10px;"><label>{fname.capitalize()}:</label><br><input type="{html_type}" name="{fname}" value="{{{{ ${var}->{fname} }}}}" required></div>'
        inputs_edit.append(line_edit)

    # Gabungkan list menjadi string
    str_inputs_create = "\n".join(inputs_create)
    str_inputs_edit = "\n".join(inputs_edit)
    
    str_th = "\n                    ".join(table_headers)
    str_td = "\n".join(table_columns)


    # 2. TEMPLATE STRINGS

    # INDEX: Tabel di tengah, Tombol Create di atas
    index_tpl = f"""<div style="text-align: center; font-family: sans-serif;">
    <h1>{name} Index</h1>

    <a href="{{{{ route('{res}.create') }}}}" style="display: inline-block; padding: 10px; background-color: #eee; text-decoration: none; border: 1px solid #ccc; margin-bottom: 20px;">+ Create New {name}</a>

    <table border="1" cellpadding="10" cellspacing="0" align="center" style="width: 80%; margin: auto;">
        <thead>
            <tr style="background-color: #f2f2f2;">
                {str_th}
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            @foreach(${res} as ${var})
                <tr>
{str_td}
                    <td style="text-align: center;">
                        <a href="{{{{ route('{res}.show', ${var}) }}}}">Show</a> |
                        <a href="{{{{ route('{res}.edit', ${var}) }}}}">Edit</a> |
                        
                        <form action="{{{{ route('{res}.destroy', ${var}) }}}}" method="POST" style="display:inline;" onsubmit="return confirm('Are you sure?');">
                            @csrf
                            @method('DELETE')
                            <button type="submit" style="cursor: pointer; color: red; border: none; background: none; text-decoration: underline;">Delete</button>
                        </form>
                    </td>
                </tr>
            @endforeach
        </tbody>
    </table>
</div>
"""

    show_tpl = f"""<div style="font-family: sans-serif; padding: 20px;">
    <h1>Show {name}</h1>
    <a href="{{{{ route('{res}.index') }}}}">Back to List</a>
    <hr>
    
    <pre>{{{{ json_encode(${var}, JSON_PRETTY_PRINT) }}}}</pre>
</div>
"""

    create_tpl = f"""<div style="font-family: sans-serif; padding: 20px;">
    <h1>Create {name}</h1>
    <a href="{{{{ route('{res}.index') }}}}">Back to List</a>
    <hr>

    <form method="POST" action="{{{{ route('{res}.store') }}}}">
        @csrf
        {str_inputs_create}
        <br>
        <button type="submit" style="padding: 10px 20px;">Save</button>
    </form>
</div>
"""

    edit_tpl = f"""<div style="font-family: sans-serif; padding: 20px;">
    <h1>Edit {name}</h1>
    <a href="{{{{ route('{res}.index') }}}}">Back to List</a>
    <hr>

    <form method="POST" action="{{{{ route('{res}.update', ${var} ) }}}}">
        @csrf
        @method('PUT')
        {str_inputs_edit}
        <br>
        <button type="submit" style="padding: 10px 20px;">Update</button>
    </form>
</div>
"""

    write_file(os.path.join(base, "index.blade.php"), index_tpl)
    write_file(os.path.join(base, "show.blade.php"), show_tpl)
    write_file(os.path.join(base, "create.blade.php"), create_tpl)
    write_file(os.path.join(base, "edit.blade.php"), edit_tpl)

# ============================================================
# MAIN
# ============================================================

def main():
    root = "./output"

    # 1. Pastikan Laravel project valid
    ensure_laravel_project(root)

    # 2. Parse DSL → AST
    ast = run_file("test.dsl")

    # 3. Iterasi setiap resource
    for res in ast:
        name = res["name"]

        model_block      = res.get("model")
        controller_block = res.get("controller")
        request_block    = res.get("request")
        migration_block  = res.get("migration")
        route_block      = res.get("route")
        factory_block    = res.get("factory")
        seeder_block     = res.get("seeder")
        service_block    = res.get("service")
        view_block       = res.get("view")

        # URUTAN BENAR (DEPENDENCY-AWARE)

        if model_block:
            generate_model(name, model_block, root)

        if migration_block:
            generate_migration(name, migration_block, root)

        if request_block:
            generate_request(name, request_block, root)

        if controller_block:
            generate_controller(name, controller_block, root)

        if route_block:
            generate_route(name, route_block, root)

        if factory_block and migration_block:
            generate_factory(name, factory_block, migration_block, root)

        if seeder_block:
            generate_seeder(name, seeder_block, factory_block or {}, root)

        if service_block:
            generate_service(name, service_block, root)

        if view_block:
            generate_views(name, view_block, migration_block or {}, root)

    print("\n=== GENERATION COMPLETE ===\n")


    print("\n=== GENERATION COMPLETE ===\n")



if __name__ == "__main__":
    main()
