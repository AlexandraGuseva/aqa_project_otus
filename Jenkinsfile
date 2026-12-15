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
                // Удаляем старый контейнер, если он остался от прошлой сборки
                sh 'docker rm -f aqa_tests_container || true'

                // Подготавливаем чистую папку для результатов
                sh 'rm -rf allure-results ALLURE-RESULTS'
                sh 'mkdir -p allure-results'
                sh 'chmod 777 allure-results'

                // Запускаем контейнер (без --rm, чтобы потом скопировать файлы)
                sh """
                    docker run \
                    -u root \
                    -v "\$(pwd)/allure-results:/app/allure-results" \
                    --name aqa_tests_container \
                    aqa_project_tests
                """

                // Копируем результаты из контейнера на хост (без || true, чтобы видеть ошибки)
                sh 'docker cp aqa_tests_container:/app/allure-results/. allure-results/'

                // Удаляем контейнер
                sh 'docker rm -f aqa_tests_container || true'
            }
        }
    }

    post {
        always {
            sh 'chmod -R 777 allure-results || true'

            // Переименовываем папку, так как плагин Allure ищет ALLURE-RESULTS
            sh 'rm -rf ALLURE-RESULTS || true'
            sh 'mv allure-results ALLURE-RESULTS || true'

            // Генерируем отчет
            allure includeProperties: false, jdk: '', results: [[path: 'ALLURE-RESULTS']]
        }
    }
}
