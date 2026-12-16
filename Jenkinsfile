pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/pranay445/first-ci-cd-.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Setting up Python environment...'
                sh '''
                    python3 --version
                    python3 -m pip install --break-system-packages -r requirements.txt
                    python3 -m py_compile app.py test_app.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running pytest...'
                sh 'pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Running app entry point...'
                sh 'python3 app.py'
            }
        }
    }
}
