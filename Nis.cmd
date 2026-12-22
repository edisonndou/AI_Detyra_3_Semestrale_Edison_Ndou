@echo off
setlocal
set "PYTHONPATH=%~dp0.deps"
"%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -B "%~dp0main.py"
pause
