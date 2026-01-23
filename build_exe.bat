@echo off
echo Building Snake Game executable...
echo.

REM Install PyInstaller if not already installed
pip install pyinstaller

REM Build the executable
pyinstaller --onefile --windowed --icon=NONE ^
    --add-data "music.mp3;." ^
    --add-data "game_over.mp3;." ^
    --add-data "game_music.py;." ^
    --name "SnakeGame" ^
    snake_game.py

echo.
echo Build complete! 
echo Executable location: dist/SnakeGame.exe
echo MOVE TO ROOT FOLDER BEFORE RUNNING, OTHERWISE IT WILL NOT WORK DUE TO FILE PATH ISSUES WITH MUSIC FILES
echo.
pause
