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
                sh 'rm -rf allure-results'
                sh 'mkdir -p allure-results'
                sh 'chmod 777 allure-results'

                sh """
                    docker run \
                    -u root \
                    -v "\$(pwd)/allure-results:/app/allure-results" \
                    --name aqa_tests_container \
                    aqa_project_tests
                """
        // Копируем результаты из контейнера на хост
                sh 'docker cp aqa_tests_container:/app/allure-results/. allure-results/ || true'
        // Удаляем контейнер
                sh 'docker rm -f aqa_tests_container || true'
            }
        }
    }

    post {
        always {
            sh 'chmod -R 777 allure-results || true'
            sh 'rm -rf ALLURE-RESULTS || true'
            sh 'mv allure-results ALLURE-RESULTS || true'
            allure includeProperties: false, jdk: '', results: [[path: 'ALLURE-RESULTS']]
        }
    }
}
