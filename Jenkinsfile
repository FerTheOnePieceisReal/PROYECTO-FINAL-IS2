pipeline {
    agent any

    stages {
        stage('Descargar proyecto') {
            steps {
                git branch: 'development',
                    url: 'https://github.com/FerTheOnePieceisReal/PROYECTO-FINAL-IS2.git'
            }
        }

        stage('Instalar dependencias') {
            steps {
                bat '''
                    python -m pip install poetry
                    poetry install --with dev
                '''
            }
        }

        stage('Ejecutar pruebas') {
            steps {
                bat '''
                    powershell -ExecutionPolicy Bypass -File scripts\\run_ci_tests.ps1
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true,
                          testResults: 'reports/resultados.xml'
                }
            }
        }

        stage('Analisis SonarQube') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQube') {
                        bat """
                            "${scannerHome}\\bin\\sonar-scanner.bat" ^
                            -Dsonar.projectKey=proyecto-final-is2 ^
                            -Dsonar.projectName=PROYECTO-FINAL-IS2 ^
                            -Dsonar.sources=app ^
                            -Dsonar.tests=tests ^
                            -Dsonar.python.coverage.reportPaths=coverage.xml ^
                            -Dsonar.exclusions=**/.venv/**,**/venv/**,**/__pycache__/**,**/.git/**,**/reports/**
                        """
                    }
                }
            }
        }


        stage('Construir imagen Docker') {
            steps {
                bat '''
                    where.exe docker
                    if errorlevel 1 exit /b 1

                    docker info --format "{{.ServerVersion}}"
                    if errorlevel 1 exit /b 1

                    docker build -t microblog-is2:jenkins .
                '''
            }
        }
        stage('Desplegar con Docker') {
            steps {
                bat '''
                    docker rm -f microblog-is2-jenkins >NUL 2>&1

                    docker volume create microblog-is2-jenkins-data
                    if errorlevel 1 exit /b 1

                    docker run -d --name microblog-is2-jenkins -p 5002:5000 -e DATABASE_URL=sqlite:////data/app.db -v microblog-is2-jenkins-data:/data microblog-is2:jenkins
                    if errorlevel 1 exit /b 1
                '''

                bat '''
                    powershell -NoProfile -Command "$ok=$false; for ($i=0; $i -lt 12; $i++) { try { $r=Invoke-WebRequest http://localhost:5002 -UseBasicParsing; if ($r.StatusCode -eq 200) { $ok=$true; break } } catch {}; Start-Sleep -Seconds 5 }; if (-not $ok) { docker logs microblog-is2-jenkins; exit 1 }"
                '''
            }
        }

        stage('Pruebas de rendimiento con JMeter') {
            steps {
                withCredentials([string(credentialsId: 'jmeter-basic-auth', variable: 'JMETER_BASIC_AUTH')]) {
                    bat '''
                        if not exist reports\\performance mkdir reports\\performance

                        "C:\\Users\\LUCIANA\\Downloads\\apache-jmeter-5.6.3\\apache-jmeter-5.6.3\\bin\\jmeter.bat" -n -t jmeter_ci.jmx -Jsut_basic_auth=%JMETER_BASIC_AUTH% -l reports\\performance\\jmeter_ci_results.jtl -j reports\\performance\\jmeter_ci.log

                        if errorlevel 1 exit /b 1

                        powershell -NoProfile -Command "$rows=Import-Csv 'reports/performance/jmeter_ci_results.jtl'; if (-not $rows -or @($rows | Where-Object { $_.success -ne 'true' }).Count -gt 0) { Write-Error 'JMeter detectó solicitudes fallidas'; exit 1 }"
                    '''
                }
            }
            post {
                always {
                    archiveArtifacts artifacts: 'reports/performance/jmeter_ci_results.jtl,reports/performance/jmeter_ci.log', allowEmptyArchive: true
                }
            }
        }

        stage('Analisis de seguridad con OWASP ZAP') {
            steps {
                bat '''
                    if not exist reports\\security mkdir reports\\security

                    pushd "C:\\Program Files\\ZAP\\Zed Attack Proxy"

                    call zap.bat -cmd -dir "C:\\Users\\LUCIANA\\ZAP-Jenkins" -port 8091 -autorun "%WORKSPACE%\\zap-automation.yaml"

                    set "ZAP_EXIT=%ERRORLEVEL%"
                    popd

                    if not "%ZAP_EXIT%"=="0" exit /b %ZAP_EXIT%
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'reports/security/zap-jenkins-baseline.html', allowEmptyArchive: true
                }
            }
        }
    }
}
