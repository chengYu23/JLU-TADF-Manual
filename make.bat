@ECHO OFF
setlocal

set SOURCEDIR=source
set BUILDDIR=build

if "%1" == "" goto help

sphinx-build -M %1 %SOURCEDIR% %BUILDDIR% %SPHINXOPTS% %O%
goto end

:help
sphinx-build -M help %SOURCEDIR% %BUILDDIR% %SPHINXOPTS% %O%

:end
endlocal
