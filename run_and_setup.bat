\
        @echo off
        setlocal

        python -V >nul 2>&1
        if errorlevel 1 (
          echo Python پیدا نشد. لطفا نصب کنید.
          pause
          exit /b 1
        )

        if not exist venv (
          python -m venv venv
        )

        call venv\Scripts\activate.bat

        pip install --upgrade pip
        pip install -r requirements.txt

        python main.py

        pause
        endlocal
