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
                // Очищаем старую папку и создаем новую
                sh 'rm -rf allure-results'
                sh 'mkdir -p allure-results'
                sh 'chmod 777 allure-results'

                // Запускаем контейнер от root, чтобы он мог писать в папку
                sh """
                    docker run --rm \
                    -u root \
                    -v "\$(pwd)/allure-results:/app/allure-results" \
                    aqa_project_tests
                """
            }
        }
    }

    post {
        always {
            // Даем права на чтение файлов для Jenkins
            sh 'chmod -R 777 allure-results || true'
            // Генерируем отчет Allure
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
        }
    }
}
