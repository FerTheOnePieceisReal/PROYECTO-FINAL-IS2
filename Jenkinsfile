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
    }
}
