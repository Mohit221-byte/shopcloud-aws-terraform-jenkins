pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                echo 'Code fetched from GitHub successfully!'
                sh 'ls -la'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building Backend and Frontend Docker images...'
                sh 'docker build -t shopcloud-backend:latest ./backend'
                sh 'docker build -t shopcloud-frontend:latest ./frontend'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying ShopCloud E-Commerce containers...'
                sh 'docker-compose down || true'
                sh 'docker-compose up -d'
            }
        }

        stage('Health Check') {
            steps {
                sleep 3
                sh 'curl -f http://host.docker.internal:5000/health || exit 1'
                echo 'ShopCloud E-Commerce is LIVE!'
            }
        }
    }
}
