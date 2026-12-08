@echo off
cd /d D:\WKP\software\kdp-puzzle-books
set /p AUTHOR=Type the author name exactly as it should print, then press Enter: 
if "%AUTHOR%"=="" goto :eof
python -c "import os; open(\"author.txt\",\"w\",encoding=\"utf-8\").write(os.environ[\"AUTHOR\"].strip())"
echo Rebuilding the three books. This takes about five minutes.
python build_book.py configs\thistle-and-quill.json || goto :failed
python build_book.py configs\tin-whistle.json || goto :failed
python build_book.py configs\brass-key.json || goto :failed
echo.
echo Done. Each book above should say PASS.
pause
goto :eof
:failed
echo.
echo STOPPED. A book did not build, so do not upload. Send Jarvis a picture of this window.
pause
