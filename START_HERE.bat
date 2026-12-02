@echo off
setlocal
cd /d "%~dp0"
:menu
cls
echo ======================================================================
echo        SkillsHub 4.1 - Discovery, Skills, MCP and AI Ecosystem Hub
echo ======================================================================
echo.
echo  1. Broad discover + download/update skill repositories (no agent install)
echo  2. Update configured Git sources only
echo  3. Install/link skills to selected AI coding agents
echo  4. List imported skills
echo  5. Run security review scan (active + incoming quarantine)
echo  6. Deep scan skills.sh + GitHub/GitLab repository metadata
echo  7. Schedule daily discovery and repository sync
echo  8. Recommend skills for a task
echo  9. Record a 1-5 usefulness rating
echo 10. Check/apply SkillsHub self-update (requires your trusted GitHub repo)
echo 11. List all AI apps, coding agents, frameworks and runtimes
echo 12. Detect selected AI tools installed on this PC
echo 13. Show skills, MCP, plugin and extension source directories
echo 14. Generate native Qwen/OpenCode shared-folder snippets
echo 15. Export skill ZIPs for manual Claude Desktop import
echo 16. Show supported Skills CLI agent IDs
echo 17. Sync skills.sh API + official MCP Registry metadata
echo 18. Download skills.sh skill snapshots into quarantine (default 100)
echo 19. Create shared ~/.agents/skills link (dry-run first)
echo 20. Rebuild offline searchable dashboard.html
echo 21. Promote one reviewed incoming skill (asks for folder name)
echo 22. Exit
echo.
set /p choice=Choose 1-22: 
if "%choice%"=="1" goto discover
if "%choice%"=="2" goto sync
if "%choice%"=="3" goto selectedinstall
if "%choice%"=="4" goto list
if "%choice%"=="5" goto audit
if "%choice%"=="6" goto deepdiscover
if "%choice%"=="7" goto schedule
if "%choice%"=="8" goto recommend
if "%choice%"=="9" goto feedback
if "%choice%"=="10" goto selfupdate
if "%choice%"=="11" goto apps
if "%choice%"=="12" goto doctor
if "%choice%"=="13" goto catalogs
if "%choice%"=="14" goto configs
if "%choice%"=="15" goto claudeexport
if "%choice%"=="16" goto agents
if "%choice%"=="17" goto registrysync
if "%choice%"=="18" goto snapshots
if "%choice%"=="19" goto sharedlink
if "%choice%"=="20" goto dashboard
if "%choice%"=="21" goto promote
if "%choice%"=="22" goto end
goto menu
:discover
call :pythoncmd scripts\skillshub.py auto --discover --pages 20 --github-pages 1 --gitlab-pages 1 --max-repos 250 --max-total-sources 1000 --audit-after --continue-on-discovery-error
goto pausemenu
:deepdiscover
echo Deep discovery can add thousands of candidate repositories and use substantial bandwidth/disk.
set /p confirm=Run exhaustive registry and repository metadata discovery? Type YES: 
if /I not "%confirm%"=="YES" goto pausemenu
call :pythoncmd scripts\skillshub.py discover --exhaustive --max-total-sources 5000
call :pythoncmd scripts\skillshub.py sync
goto pausemenu
:sync
call :pythoncmd scripts\skillshub.py sync
goto pausemenu
:selectedinstall
set /p agentids=Enter IDs e.g. claude-code,codex,qwen-code,opencode,cursor,cline,roo,kilo,gemini-cli: 
if "%agentids%"=="" goto pausemenu
call :pythoncmd scripts\skillshub.py install --agents "%agentids%"
goto pausemenu
:list
call :pythoncmd scripts\skillshub.py list
goto pausemenu
:audit
call :pythoncmd scripts\skillshub.py audit
goto pausemenu
:schedule
call :pythoncmd scripts\skillshub.py schedule --interval daily --time 03:00
goto pausemenu
:recommend
set /p query=Describe task / keywords: 
call :pythoncmd scripts\skillshub.py recommend "%query%" --limit 10
goto pausemenu
:feedback
set /p skillname=Skill name: 
set /p rating=Rating 1-5: 
set /p note=Short note (no secrets): 
call :pythoncmd scripts\skillshub.py feedback "%skillname%" %rating% --note "%note%"
goto pausemenu
:selfupdate
call :pythoncmd scripts\skillshub.py self-update --branch main
echo Review the listed changes first. Type Y only if you want to apply the trusted update from ujjawalkaushik1110/skillhub.
set /p apply=Apply staged updater changes? Type Y: 
if /I not "%apply%"=="Y" goto pausemenu
call :pythoncmd scripts\skillshub.py self-update --branch main --apply
goto pausemenu
:apps
call :pythoncmd scripts\skillshub.py apps
goto pausemenu
:doctor
call :pythoncmd scripts\skillshub.py apps --installed-only
goto pausemenu
:catalogs
call :pythoncmd scripts\skillshub.py catalogs
goto pausemenu
:configs
call :pythoncmd scripts\skillshub.py generate-configs
goto pausemenu
:claudeexport
call :pythoncmd scripts\skillshub.py export-claude
goto pausemenu
:agents
call :pythoncmd scripts\skillshub.py agents
goto pausemenu
:registrysync
call :pythoncmd scripts\skillshub.py registry-sync --skill-pages 20 --mcp-pages 20
goto pausemenu
:snapshots
set /p lim=How many skill records to request? Default 100: 
if "%lim%"=="" set lim=100
call :pythoncmd scripts\skillshub.py download-skill-snapshots --limit %lim%
echo All downloaded API snapshots stay in incoming quarantine until reviewed.
goto pausemenu
:sharedlink
call :pythoncmd scripts\skillshub.py shared-link
echo This command is dry-run by default. It only creates the link when explicitly applied.
set /p apply=Create shared folder link now? Type Y: 
if /I not "%apply%"=="Y" goto pausemenu
call :pythoncmd scripts\skillshub.py shared-link --apply
goto pausemenu
:dashboard
call :pythoncmd scripts\skillshub.py dashboard
start "" "%CD%\dashboard.html"
goto pausemenu
:promote
set /p folder=Exact incoming folder name under incoming\skills-sh: 
if "%folder%"=="" goto pausemenu
call :pythoncmd scripts\skillshub.py promote-incoming "%folder%"
echo Review the skill source, license and files. Run audit first.
set /p apply=Promote into active skills folder? Type Y: 
if /I not "%apply%"=="Y" goto pausemenu
call :pythoncmd scripts\skillshub.py promote-incoming "%folder%" --apply
goto pausemenu
:pythoncmd
py -3 %*
if errorlevel 9009 python %*
exit /b %errorlevel%
:pausemenu
echo.
pause
goto menu
:end
endlocal
