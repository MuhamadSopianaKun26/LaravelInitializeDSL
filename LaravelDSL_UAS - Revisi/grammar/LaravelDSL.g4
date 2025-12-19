// ==========================================================================
// LARAVEL DSL GRAMMAR (FINAL FIXED)
// ==========================================================================
//
// Mendefinisikan DSL untuk mendeskripsikan resource Laravel
// yang menghasilkan entitas: model, controller, migration, route,
// request, factory, seeder, view, service, dll.
//
// ==========================================================================

grammar LaravelDSL;

/* ==========================================================================
   PARSER RULES
   ========================================================================== */

// --------------------------------------------------------------------------
// ENTRY POINT
// --------------------------------------------------------------------------

start_rule
    : resource_block* EOF
    ;

// --------------------------------------------------------------------------
// RESOURCE
// --------------------------------------------------------------------------

resource_block
    : RESOURCE STRING LBRACE resource_body* RBRACE
    ;

resource_body
    : model_block
    | controller_block
    | migration_block
    | request_block
    | route_block
    | factory_block
    | seeder_block
    | service_block
    | view_block
    ;

/* ==========================================================================
   MODEL BLOCK
   ========================================================================== */

model_block
    : MODEL LBRACE model_body* RBRACE
    ;

model_body
    : FILLABLE COLON list_value
    | RELATIONS LBRACE relation_def* RBRACE
    ;

relation_def
    : relation_type COLON STRING
    ;

relation_type
    : BELONGSTO
    | HASMANY
    | HASONE
    | BELONGSTOMANY
    ;

/* ==========================================================================
   CONTROLLER BLOCK
   ========================================================================== */

controller_block
    : CONTROLLER LBRACE controller_body* RBRACE
    ;

controller_body
    : METHODS COLON list_value
    ;

/* ==========================================================================
   MIGRATION BLOCK
   ========================================================================== */

migration_block
    : MIGRATION LBRACE migration_body* RBRACE
    ;

migration_body
    : FIELDS LBRACE migration_field* RBRACE
    ;

migration_field
    : IDENT COLON STRING field_options?
    ;

field_options
    : LPAREN option_item (COMMA option_item)* RPAREN
    ;

option_item
    : NUMBER
    | STRING
    | UNIQUE
    | NULLABLE
    | DEFAULT EQ (STRING | NUMBER | BOOL)
    ;

/* ==========================================================================
   REQUEST BLOCK
   ========================================================================== */

request_block
    : REQUEST LBRACE request_body* RBRACE
    ;

request_body
    : IDENT COLON list_value
    ;

/* ==========================================================================
   ROUTE BLOCK
   ========================================================================== */

route_block
    : ROUTE LBRACE route_body* RBRACE
    ;

route_body
    : RESOURCE COLON BOOL
    | API COLON BOOL
    | WEB COLON BOOL
    ;

/* ==========================================================================
   FACTORY BLOCK
   ========================================================================== */

factory_block
    : FACTORY LBRACE factory_body* RBRACE
    ;

factory_body
    : IDENT COLON (NUMBER | STRING)
    ;

/* ==========================================================================
   SEEDER BLOCK
   ========================================================================== */

seeder_block
    : SEEDER LBRACE seeder_body* RBRACE
    ;

seeder_body
    : IDENT COLON (STRING | NUMBER)
    ;

/* ==========================================================================
   SERVICE BLOCK
   ========================================================================== */

service_block
    : SERVICE LBRACE service_body* RBRACE
    ;

service_body
    : IDENT COLON STRING
    ;

/* ==========================================================================
   VIEW BLOCK
   ========================================================================== */

view_block
    : VIEW LBRACE view_body* RBRACE
    ;

view_body
    : IDENT COLON (BOOL | STRING)
    ;

/* ==========================================================================
   LIST & VALUE
   ========================================================================== */

list_value
    : LBRACK value (COMMA value)* RBRACK
    ;

value
    : STRING
    | NUMBER
    | BOOL
    | IDENT
    ;

/* ==========================================================================
   LEXER RULES (TOKENS)
   ========================================================================== */

// KEYWORDS
RESOURCE        : 'resource' ;
MODEL           : 'model' ;
CONTROLLER      : 'controller' ;
MIGRATION       : 'migration' ;
REQUEST         : 'request' ;
ROUTE           : 'route' ;
FACTORY         : 'factory' ;
SEEDER          : 'seeder' ;
SERVICE         : 'service' ;
VIEW            : 'view' ;
FILLABLE        : 'fillable' ;
RELATIONS       : 'relations' ;
METHODS         : 'methods' ;
FIELDS          : 'fields' ;
BELONGSTO       : 'belongsTo' ;
HASMANY         : 'hasMany' ;
HASONE          : 'hasOne' ;
BELONGSTOMANY   : 'belongsToMany' ;
API             : 'api' ;
WEB             : 'web' ;
UNIQUE          : 'unique' ;
NULLABLE        : 'nullable' ;
DEFAULT         : 'default' ;

// SYMBOL TOKENS
COLON           : ':' ;
COMMA           : ',' ;
EQ              : '=' ;
LBRACE          : '{' ;
RBRACE          : '}' ;
LPAREN          : '(' ;
RPAREN          : ')' ;
LBRACK          : '[' ;
RBRACK          : ']' ;

// BASIC VALUES
BOOL
    : 'true'
    | 'false'
    ;

STRING
    : '"' (~["\r\n])* '"'
    ;

NUMBER
    : [0-9]+
    ;

IDENT
    : [a-zA-Z_][a-zA-Z0-9_]*
    ;

// SKIP
WS
    : [ \t\r\n]+ -> skip
    ;

COMMENT
    : '//' ~[\r\n]* -> skip
    ;
