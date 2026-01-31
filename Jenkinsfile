pipeline {
    agent any

    stages {
        stage('Clone Repo') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Jatin-0812/daily-tracker.git'
      
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t daily-tracker:latest .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                docker rm -f daily-tracker || true
                docker run -d \
                  -p 80:5000 \
                  -v tracker_data:/app/data \
                  --name daily-tracker \
                  daily-tracker:latest
                '''
            }
        }
    }
}

