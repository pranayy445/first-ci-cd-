pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Repository already checked out by Jenkins SCM.'
                sh 'ls -la'
            }
        }

        stage('Build') {
            steps {
                echo 'Building...'
            }
        }

        stage('Test') {
            steps {
                echo 'Testing...'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying...'
            }
        }
    }
}
