%{
#include <stdio.h>
#include <stdlib.h>

extern FILE *yyin;
extern int linea;
FILE *salida;

int yylex();
void yyerror(const char *s);
%}

%token SI SINO MIENTRAS FUNCION RETORNA
%token ENTERO DECIMAL TEXTO
%token IDENTIFICADOR NUM_ENTERO NUM_DECIMAL CADENA
%token IGUALDAD

%left IGUALDAD
%left '>' '<'
%left '+' '-'
%left '*' '/'

%%

programa: sentencias ;

sentencias: sentencia
          | sentencias sentencia
          ;

sentencia: declaracion
         | condicional
         | ciclo
         | retorno
         | asignacion
         ;

declaracion: tipo IDENTIFICADOR '=' expresion ';' ;

tipo: ENTERO | DECIMAL | TEXTO ;

condicional: SI '(' expresion ')' '{' sentencias '}'
           | SI '(' expresion ')' '{' sentencias '}' SINO '{' sentencias '}'
           ;

ciclo: MIENTRAS '(' expresion ')' '{' sentencias '}' ;

retorno: RETORNA expresion ';' ;

asignacion: IDENTIFICADOR '=' expresion ';' ;

expresion: expresion '+' expresion
         | expresion '-' expresion
         | expresion '*' expresion
         | expresion '/' expresion
         | expresion IGUALDAD expresion
         | expresion '>' expresion
         | expresion '<' expresion
         | '(' expresion ')'
         | NUM_ENTERO
         | NUM_DECIMAL
         | IDENTIFICADOR
         | CADENA
         ;

%%

void yyerror(const char *s) {
    fprintf(salida, "ERROR,%s en linea %d\n", s, linea);
}

int main(int argc, char *argv[]) {
    if (argc < 3) return 1;
    yyin = fopen(argv[1], "r");
    salida = fopen(argv[2], "w");
    if (yyparse() == 0) {
        fprintf(salida, "OK,Sintaxis correcta\n");
    }
    fclose(yyin);
    fclose(salida);
    return 0;
}