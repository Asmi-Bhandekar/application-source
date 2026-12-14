

pipeline {
    agent any

    stages {

        stage('Fetch Evaluation Script') {
            steps {
                dir('evaluator') {
                    git branch: 'main',
                        credentialsId: 'github-token',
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

        stage('Request GitHub Auto-Merge') {
            when {
                changeRequest()
            }
            environment {
                GITHUB_REPO = 'Asmi-Bhandekar/application-source'
            }
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'github-token',
                    usernameVariable: 'GITHUB_USER',
                    passwordVariable: 'GITHUB_TOKEN'
                )]) {
                    sh '''
                        set -eu

                        PR_NODE_ID=$(curl -fsS \
                            -H "Authorization: Bearer $GITHUB_TOKEN" \
                            -H "Accept: application/vnd.github+json" \
                            "https://api.github.com/repos/$GITHUB_REPO/pulls/$CHANGE_ID" \
                            | python3 -c 'import json,sys; print(json.load(sys.stdin)["node_id"])')

                        export PR_NODE_ID

                        PAYLOAD=$(python3 -c '
import json, os
query = """mutation {
  enablePullRequestAutoMerge(input: {
    pullRequestId: "%s",
    mergeMethod: SQUASH
  }) {
    pullRequest {
      number
      autoMergeRequest {
        enabledAt
      }
    }
  }
}""" % os.environ["PR_NODE_ID"]
print(json.dumps({"query": query}))
')

                        RESPONSE=$(curl -fsS \
                            -X POST https://api.github.com/graphql \
                            -H "Authorization: Bearer $GITHUB_TOKEN" \
                            -H "Content-Type: application/json" \
                            --data "$PAYLOAD")

                        printf '%s' "$RESPONSE" | python3 -c '
import json,sys
data = json.load(sys.stdin)
if data.get("errors") or not data.get("data", {}).get("enablePullRequestAutoMerge", {}).get("pullRequest"):
    print(json.dumps(data, indent=2))
    sys.exit(1)
pr = data["data"]["enablePullRequestAutoMerge"]["pullRequest"]
print("Auto-merge enabled for PR #" + str(pr["number"]))
'
                    '''
                }
            }
        }
    }
}