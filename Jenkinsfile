pipeline {
    agent any

    stages {
        stage('Clone Repo') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Jatin-0812/daily-tracker.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t daily-tracker:latest .'
            }
        }

        stage('Deploy Container') {
            steps {
                sh '''
                docker rm -f daily-tracker || true
                docker run -d \
                  --restart unless-stopped \
                  -p 80:5000 \
                  -v tracker_data:/app/data \
                  --name daily-tracker \
                  daily-tracker:latest
                '''
            }
        }
    }
}

