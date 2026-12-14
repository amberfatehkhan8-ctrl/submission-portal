pipeline {
    agent { label 'sp23-bcs-062-linux' }
    triggers { pollSCM('* * * * *') }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Environment Check') {
            steps {
                sh 'echo "Job: $JOB_NAME | Build: $BUILD_NUMBER | Agent: $NODE_NAME"'
            }
        }
        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt pytest'
            }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh '. venv/bin/activate && pytest -v --junitxml=test-results.xml'
                }
            }
        }
        stage('Generate Report') {
            steps {
                sh '. venv/bin/activate && python generate_report.py'
            }
        }
        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'test-report.json, test-results.xml', allowEmptyArchive: true
            }
        }
        stage('Send Report') {
            steps {
                sh 'curl -s -X POST -H "Content-Type: application/json" -d @test-report.json http://host.docker.internal:5001/report'
            }
        }
    }
}