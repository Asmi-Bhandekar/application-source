
pipeline {
    agent any

    stages {

        stage('Fetch Application Code') {
            steps {
                dir('application') {
                    git branch: 'main',
                        url: 'https://github.com/Asmi-Bhandekar/application-source.git'
                }
            }
        }

        stage('Fetch Evaluation Script') {
            steps {
                dir('evaluator') {
                    git branch: 'main',
                        url: 'https://github.com/Asmi-Bhandekar/evaluation-script.git'
                }
            }
        }

        stage('Run Evaluation') {
            steps {
                dir('evaluator') {
                   bat '"C:\\Users\\shwet\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" evaluate.py ..\\application'
        }
    }
}

        stage('Display Report') {
            steps {
                bat 'type evaluator\\reports\\evaluation-report.txt'
            }
        }
    }
}
