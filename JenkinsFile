
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Repository downloaded from GitHub'
                sh 'git log -1 --oneline'
            }
        }

        stage('Validate files') {
            steps {
                sh 'test -f Dockerfile'
                sh 'test -f compose.yaml'
                sh 'test -f app/main.py'
                sh 'test -f app/requirements.txt'
            }
        }

        stage('System Info') {
            steps {
                sh 'whoami'
                sh 'hostname'
                sh 'pwd'
            }
        }

        stage('Finish') {
            steps {
                echo 'CI pipeline version 2!'
            }
        }
    }

    post {
        success {
            echo 'BUILD SUCCESSFUL'
        }
        failure {
            echo 'BUILD FAILED'
        }
    }
}

