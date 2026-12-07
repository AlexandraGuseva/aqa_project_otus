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
                sh 'mkdir -p allure-results'
                // Запускаем контейнер, пробрасывая папку для отчетов
                sh """
                    docker run --rm \
                    -v "\$(pwd)/allure-results:/app/allure-results" \
                    aqa_project_tests
                """
            }
        }
    }

    post {
        always {
            // Даем права на папку, чтобы Jenkins мог прочитать отчет
            sh 'chmod -R 777 allure-results || true'
            // Генерируем отчет Allure
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
        }
    }
}
