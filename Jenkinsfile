pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking repository...'
                sh 'git log -1 --oneline'
            }
        }

        stage('Validate') {
            steps {
                sh '''
                    test -f Dockerfile
                    test -f compose.yaml
                    test -f app/main.py
                    test -f app/test_main.py
                    test -f scripts/deploy.sh
                '''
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

        stage('Deploy') {
            steps {
                echo 'Starting deployment via SSH...'

                sshagent(credentials: ['homelab-deploy-ssh']) {
                    sh '''
                        ssh -o BatchMode=yes \
                            -o StrictHostKeyChecking=yes \
                            greg@192.168.1.250 \
                            'cd /home/greg/homelab-devops && git pull --ff-only origin main && bash scripts/deploy.sh'
                    '''
                }
            }
        }

        stage('Verify') {
            steps {
                echo 'Checking deployed FastAPI...'

                sshagent(credentials: ['homelab-deploy-ssh']) {
                    sh '''
                        ssh -o BatchMode=yes \
                            -o StrictHostKeyChecking=yes \
                            greg@192.168.1.250 \
                            'curl --fail --silent --show-error http://192.168.1.250:8000/health'
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'CI/CD PIPELINE SUCCESSFUL!'
        }

        failure {
            echo 'CI/CD PIPELINE FAILED!'
        }
    }
}
