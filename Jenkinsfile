
pipeline {
    agent any
    
    environment {
    GITHUB_CREDENTIALS = credentials('github-token')
    GITHUB_REPO = 'Asmi-Bhandekar/application-source'
}

    stages {

        stage('Fetch Evaluation Script') {
            steps {
                dir('evaluator') {
                    git branch: 'main',
                        credentialsId: 'github-pr-token',
                        url: 'https://github.com/Asmi-Bhandekar/evaluation-script.git'
                }
            }
        }

        stage('Run Evaluation') {
            steps {
                dir('evaluator') {
                    sh 'python3 evaluate.py ..'
                }
            }
        }

        stage('Display Report') {
            steps {
                sh 'cat evaluator/reports/evaluation-report.txt'
            }
        }
    }
}
