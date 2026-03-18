@echo off
REM build.bat all|gen|clean
SETLOCAL

REM Variables equivalentes al Makefile
set ANTLR4=antlr4
set LANG=Python3
set GRAMMAR=g.g4

if "%~1"=="" goto all
if /I "%~1"=="all" goto gen
if /I "%~1"=="gen" goto gen
if /I "%~1"=="clean" goto clean

echo Uso: build.bat ^(all^|gen^|clean^)
goto :eof

:gen
echo Generando lexer/parser con ANTLR4...
%ANTLR4% -Dlanguage=%LANG% -visitor %GRAMMAR%
goto :eof

:clean
echo Limpiando archivos generados...
del /Q gLexer.py gParser.py gVisitor.py gListener.py 2>nul
del /Q *.interp *.tokens 2>nul
goto :eof

:all
goto gen
