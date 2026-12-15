pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/AlexandraGuseva/aqa_project_otus.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t aqa_project_tests .'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'docker rm -f aqa_tests_container || true'
                sh 'rm -rf ALLURE-RESULTS'
                sh 'mkdir -p ALLURE-RESULTS'
                sh 'chmod 777 ALLURE-RESULTS'

                sh """
                    docker run \
                    -u root \
                    -v "\$(pwd)/ALLURE-RESULTS:/app/allure-results" \
                    --name aqa_tests_container \
                    aqa_project_tests
                """

                sh 'docker rm -f aqa_tests_container || true'
            }
        }
    }

    post {
        always {
            sh 'chmod -R 777 ALLURE-RESULTS || true'
            allure includeProperties: false, jdk: '', results: [[path: 'ALLURE-RESULTS']]
        }
    }
}
