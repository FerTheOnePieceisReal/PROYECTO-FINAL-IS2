$ErrorActionPreference = "Stop"

$env:PYTHONPATH = (Get-Location).Path
$env:DATABASE_URL = "sqlite:///selenium_test.db"

$server = $null
$exitCode = 0

try {
    Write-Host "Preparando base de datos Selenium..."
    poetry run python tests/prepare_selenium_db.py

    if ($LASTEXITCODE -ne 0) {
        throw "No se pudo preparar la base de datos."
    }

    Write-Host "Iniciando servidor Flask..."

    $server = Start-Process -FilePath "cmd.exe" `
        -ArgumentList "/c", "poetry run python -m flask run --host 127.0.0.1 --port 5000 > flask.log 2>&1" `
        -PassThru

    $ready = $false

    for ($i = 0; $i -lt 30; $i++) {
        Start-Sleep -Seconds 1

        try {
            $response = Invoke-WebRequest `
                -Uri "http://127.0.0.1:5000/auth/login" `
                -UseBasicParsing `
                -TimeoutSec 2

            if ($response.StatusCode -eq 200) {
                $ready = $true
                break
            }
        }
        catch {
            # Flask todavía está iniciando.
        }
    }

    if (-not $ready) {
        throw "Flask no pudo iniciar. Revisa flask.log."
    }

    Write-Host "Flask iniciado correctamente."
    Write-Host "Ejecutando pruebas..."

    Write-Host "Ejecutando pruebas con Coverage..."

poetry run coverage erase

    poetry run coverage run --source=app -m pytest tests -v --junitxml=reports/resultados.xml
    $exitCode = $LASTEXITCODE

    Write-Host "Generando reporte de cobertura..."

    poetry run coverage xml -o coverage.xml

    if ($LASTEXITCODE -ne 0) {
        $exitCode = 1
    }
}
catch {
    Write-Host "ERROR: $_"
    $exitCode = 1
}
finally {
    if ($null -ne $server) {
        Write-Host "Cerrando servidor Flask..."
        & taskkill.exe /PID $server.Id /T /F 2>$null | Out-Null
    }
}

exit $exitCode
