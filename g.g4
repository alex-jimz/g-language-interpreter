grammar g;

prog: line+ EOF;

line
    : assignment comment? NEWLINE    # AssignLine
    | expr? comment? NEWLINE         # ExprLine
    ;

assignment
    : ID '=:' expr                    # ExprAssignment
    | ID '=:' function                # FunctionAssignment
    ;

expr
    : listLiteral
    | '(' expr ')'
    | <assoc=right> expr binOp expr
    | function expr
    | ID
    ;

// Functions: take a list and return a list
function
    : listLiteral 
    | function '@:' function
    | ']'
    | '#'
    | 'i.'
    | binOp ':'
    | binOp '/'
    | ID
    | listLiteral binOp ']'
    | ID binOp ']'
    ;

binOp
    : ('+' | '-' | '*' | '%' | '|' | '^'
    | '>' | '<' | '>=' | '<=' | '=' | '<>'
    | ',' | '#' | '{') '~'?
    ;

listLiteral: SCALAR+;

SCALAR: NEG_INT | INT;
INT   : [0-9]+;
NEG_INT: '_' [0-9]+;

ID: [a-zA-Z_] [a-zA-Z0-9_]* ;

COMMENT: 'NB.' ~[\r\n]*;
comment: COMMENT;

WS     : [ \t]+ -> skip;
NEWLINE: [\r\n]+;