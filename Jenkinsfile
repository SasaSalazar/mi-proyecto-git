pipeline {
    agent any

    tools {
        python 'Python3'
    }

    stages {

        stage('Checkout') {
            steps {
                git 'https://github.com/TU_USUARIO/TU_REPO.git'
            }
        }

        stage('Instalar dependencias') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Tests') {
            steps {
                sh 'python manage.py test'
            }
        }

        stage('SonarQube') {
            environment {
                SONARQUBE = credentials('sonar-token')
                SONAR_SCANNER = tool 'SonarScanner'
            }
            steps {
                withSonarQubeEnv('sonar') {
                    sh """
                    $SONAR_SCANNER \
                    -Dsonar.projectKey=crud \
                    -Dsonar.sources=. \
                    -Dsonar.python.version=3
                    """
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t crud-backend .'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh 'kubectl apply -f k8s/deployment.yaml'
                sh 'kubectl apply -f k8s/service.yaml'
            }
        }
    }
}
