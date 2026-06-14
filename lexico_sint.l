%{
#include <stdio.h>
#include "sintaxis.tab.h"
int linea = 1;
%}

%%

"si"            { return SI; }
"sino"          { return SINO; }
"mientras"      { return MIENTRAS; }
"funcion"       { return FUNCION; }
"retorna"       { return RETORNA; }
"entero"        { return ENTERO; }
"decimal"       { return DECIMAL; }
"texto"         { return TEXTO; }

[0-9]+\.[0-9]+  { return NUM_DECIMAL; }
[0-9]+          { return NUM_ENTERO; }

\"[^\"]*\"      { return CADENA; }

[a-zA-Z_][a-zA-Z0-9_]*  { return IDENTIFICADOR; }

"=="            { return IGUALDAD; }
[+\-*/=<>]      { return *yytext; }
[(){};]         { return *yytext; }

\n              { linea++; }
[ \t\r]+        { }
.               { return *yytext; }

%%

int yywrap() { return 1; }