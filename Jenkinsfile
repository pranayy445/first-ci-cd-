pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Workspace files:'
                sh 'cat file.py'
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python syntax...'
                sh '''
                    python3 --version
                    python3 -m py_compile file.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running file.py...'
                sh '''python3 -m pip install --break-system-packages -r requrements.txt
                    python3 file.py'''
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploy stage ready.'
            }
        }
    }

    post {
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed—check Console Output above.'
        }
    }
}
