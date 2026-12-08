@echo off
rem anthropic-document-skills launcher: runs the toolkit's Python environment.
rem No bytecode caches, so installed skill folders stay identical to their source.
setlocal
set "PYTHONDONTWRITEBYTECODE=1"
"%LOCALAPPDATA%\anthropic-document-skills\venv\Scripts\python.exe" %*
exit /b %ERRORLEVEL%
