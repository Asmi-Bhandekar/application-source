
pipeline {
    agent any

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
        dir('evaluator') {
            sh 'cat reports/evaluation-report.txt'
        }
    }
}
    }
}
