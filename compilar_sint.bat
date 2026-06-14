@echo off
echo Compilando analizador sintactico...
win_bison -d sintaxis.y
win_flex -o lexico_sint.c lexico_sint.l
gcc sintaxis.tab.c lexico_sint.c -o analizador_sint.exe
echo Listo! analizador_sint.exe generado.
pause