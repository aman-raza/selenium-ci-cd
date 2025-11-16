pipeline {
agent any
stages {
stage('Checkout') { steps { checkout scm } }
stage('Start Compose') {
steps {
sh 'docker-compose up -d --build'
sh 'sleep 5'
}
}
stage('Run Tests') {
steps {
// container runs tests and writes to reports/
sh 'docker-compose run --rm test-runner || true'
}
}
stage('Collect Reports') {
steps {
archiveArtifacts artifacts: 'reports/**', fingerprint: true
}
}
}
post {
always {
sh 'docker-compose down -v'
}
}
}