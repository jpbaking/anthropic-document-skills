@echo off
rem anthropic-document-skills launcher: runs markitdown from the toolkit's Python environment.
setlocal
"%LOCALAPPDATA%\anthropic-document-skills\venv\Scripts\markitdown.exe" %*
exit /b %ERRORLEVEL%
