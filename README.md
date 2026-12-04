
## Практическая работа № 10: CI и публикация образа

Учебное Flask-приложение для проверки CI-конвейера.

CI: Pylint → pytest → Docker build → smoke-test → GHCR.

Публикация образа выполняется только из `main`. В Pull Request выполняются проверки без push.

- health endpoint: `/health`;
- образ: `ghcr.io/followtate/devops-ci-app`;
- основной workflow: `.github/workflows/ci.yml`.
