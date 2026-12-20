@echo off
cd /d "%~dp0"
if not exist libraries\net\minecraftforge\forge\1.20.1-47.4.28\win_args.txt (echo Run install.bat first & pause & exit /b 1)
java @user_jvm_args.txt @libraries/net/minecraftforge/forge/1.20.1-47.4.28/win_args.txt nogui %*
pause
