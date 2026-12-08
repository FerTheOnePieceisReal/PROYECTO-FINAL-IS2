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



    }
}
