pipeline {
    agent any

    parameters {
        choice (name:"TEST_SUIT", choices:['smoke', 'regression', 'all'], description:"Which test to run?")
    }

    environments {
        VENV = "venv"
        PLAYWRIGHT_BROWSER_PATH=""
        PLAYWRIGHT_SKIP_BROWSER_DOWNALOAD = "1"
    }

    stages {
        stage ('Checkout scm') {
            checkout scm
        }

        stage ('Setup pyton and install dependencies') {
            steps {
                bat """
                python -m venv %VENV%
                call %VENV%\\Scripts\\activate
                pip install --upgrade pip
                pip install -r requirements.txt
                pip install playwright pytest pytest-playwright allure-playwright
                playwright install chromium
                """
            }
        }

        stage ('Run tests') {
            bat """
            call %VENV%\\Scripts\\activate
            if %TEST_SUIT% == "smoke" (pytest -m smoke --junitxmls=results.xml) ^
            else if %TEST_SUIT% == "regression" (pytest -m regression --junitxmls=results.xml) ^
            else (pytest --junitxmls=results.xml)
            """
        }
    }

    post {
        always {
            archieveArtifacts artifact:'results.xml', fingerprint: true
            junit 'results.xml'
        }
    }
}