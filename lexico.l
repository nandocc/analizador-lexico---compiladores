%{
#include <stdio.h>
FILE *salida;
%}

%%

"si"            { fprintf(salida, "RESERVADA,%s\n", yytext); }
"sino"          { fprintf(salida, "RESERVADA,%s\n", yytext); }
"mientras"      { fprintf(salida, "RESERVADA,%s\n", yytext); }
"funcion"       { fprintf(salida, "RESERVADA,%s\n", yytext); }
"retorna"       { fprintf(salida, "RESERVADA,%s\n", yytext); }
"entero"        { fprintf(salida, "TIPO,%s\n", yytext); }
"decimal"       { fprintf(salida, "TIPO,%s\n", yytext); }
"texto"         { fprintf(salida, "TIPO,%s\n", yytext); }

[0-9]+\.[0-9]+  { fprintf(salida, "NUM_DECIMAL,%s\n", yytext); }
[0-9]+          { fprintf(salida, "NUM_ENTERO,%s\n", yytext); }

\"[^\"]*\"      { fprintf(salida, "CADENA,%s\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]*  { fprintf(salida, "IDENTIFICADOR,%s\n", yytext); }

"=="            { fprintf(salida, "OPERADOR,%s\n", yytext); }
[+\-*/=<>]      { fprintf(salida, "OPERADOR,%s\n", yytext); }

[(){};]         { fprintf(salida, "SIMBOLO,%s\n", yytext); }

[ \t\n\r]+      { }
.               { fprintf(salida, "ERROR,%s\n", yytext); }

%%

int yywrap() { return 1; }

int main(int argc, char *argv[]) {
    if (argc < 3) return 1;
    yyin   = fopen(argv[1], "r");
    salida = fopen(argv[2], "w");
    yylex();
    fclose(yyin);
    fclose(salida);
    return 0;
}