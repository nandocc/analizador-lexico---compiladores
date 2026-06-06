@echo off
echo Compilando analizador lexico...
win_flex lexico.l
gcc lex.yy.c -o analizador.exe
echo Listo! analizador.exe generado.
pause