- python3 -m venv {name}
- source {name}/bin/activate

# Selenium CI/CD
1. docker-compose up --build
2. docker-compose run --rm test-runner
3. open reports/report.html