@echo off
set "P1=C:\Users\Meta Pc\Desktop\TaskAmoz\github"
set "T1=github"
set "P2=C:\Users\Meta Pc\Desktop\TaskAmoz\github\Exercise_from_farkhondeh"
set "T2=github/e"
set "P3=C:\Users\Meta Pc\Desktop\TaskAmoz\gitsa"
set "T3=gitsa"
set "P4=C:\Users\Meta Pc\Desktop\TaskAmoz\gitsa\Exercise_from_farkhondeh"
set "T4=gitsa/e"

rem If Windows Terminal exists, open all 4 paths as tabs in one window
where wt >nul 2>&1
if errorlevel 1 goto separate_cmd_windows
wt --title "%T1%" -d "%P1%" ; new-tab --title "%T2%" -d "%P2%" ; new-tab --title "%T3%" -d "%P3%" ; new-tab --title "%T4%" -d "%P4%"
exit /b

:separate_cmd_windows
rem Fallback: separate CMD windows with titles
start "%T1%" /d "%P1%" cmd /k
start "%T2%" /d "%P2%" cmd /k
start "%T3%" /d "%P3%" cmd /k
start "%T4%" /d "%P4%" cmd /k
exit /b
