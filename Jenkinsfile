
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code downloaded'
                sh 'git log -1 --oneline'
            }
        }

        stage('Validate') {
            steps {
                sh 'test -f Dockerfile'
                sh 'test -f app/main.py'
                sh 'test -f app/test_main.py'
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate

                    python -m pip install \
                      -r app/requirements.txt
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pytest -q app/
                '''
            }
        }
    }

    post {
        success {
            echo 'All tests passed!'
        }

        failure {
            echo 'Tests failed. Pipeline stopped.'
        }
    }
}

