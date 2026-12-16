
pipeline {
    agent any

    stages {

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

        stage('Install Application Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r src/requirements.txt
                '''
            }
        }

        stage('Live Application Testing') {
            steps {
                sh '''
                    set -eu

                    venv/bin/python src/app.py > app.log 2>&1 &
                    APP_PID=$!

                    cleanup() {
                        kill "$APP_PID" 2>/dev/null || true
                        wait "$APP_PID" 2>/dev/null || true
                    }

                    trap cleanup EXIT

                    echo "Waiting for Flask application..."

                    for i in $(seq 1 30); do
                        if curl -fsS http://127.0.0.1:5000/health > /dev/null; then
                            echo "Application is running!"
                            break
                        fi

                        if ! kill -0 "$APP_PID" 2>/dev/null; then
                            echo "Application failed to start:"
                            cat app.log
                            exit 1
                        fi

                        if [ "$i" -eq 30 ]; then
                            echo "Application startup timed out"
                            cat app.log
                            exit 1
                        fi

                        sleep 1
                    done

                    venv/bin/python src/test_app.py
                '''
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
