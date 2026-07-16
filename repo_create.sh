#!/bin/bash
# Скрипт для отправки файлов в уже существующий пустой репозиторий на GitHub.
# Предполагается, что GitHub CLI (gh) установлен и авторизован.

set -e

# Проверяем, установлен ли gh (GitHub CLI)
if ! command -v gh &> /dev/null; then
    echo "Ошибка: GitHub CLI (gh) не установлен."
    echo "Установите его с https://cli.github.com/ или используйте ручной способ."
    exit 1
fi

# Проверяем авторизацию
if ! gh auth status &> /dev/null; then
    echo "Вы не авторизованы в gh. Запустите 'gh auth login'."
    exit 1
fi

# Имя репозитория (уже создан пустой)
REPO_NAME="dedupe-scanner-cli"
GITHUB_USER=$(gh api user -q .login)

# Инициализируем Git (если не инициализирован)
if [ ! -d .git ]; then
    git init
fi

# Добавляем все файлы
git add .

# Делаем коммит, если есть изменения
if git diff --staged --quiet; then
    echo "Нет изменений для коммита. Пропускаем коммит."
else
    git commit -m "Initial commit: Поиск дублирующихся файлов"
fi

# Добавляем remote origin, если его нет
if ! git remote get-url origin > /dev/null 2>&1; then
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
else
    echo "Remote origin уже существует."
fi

# Убеждаемся, что ветка main существует
if ! git show-ref --verify --quiet refs/heads/main; then
    # Если ветки main нет, создаём её из текущей ветки
    CURRENT_BRANCH=$(git branch --show-current)
    if [ -z "$CURRENT_BRANCH" ]; then
        # Нет коммитов? Тогда создаём пустую ветку main
        git checkout -b main
    else
        git branch -m "$CURRENT_BRANCH" main
    fi
fi

# Переключаемся на main (если не на ней)
if [ "$(git branch --show-current)" != "main" ]; then
    git checkout main
fi

# Отправляем в репозиторий
git push -u origin main

echo "✅ Код успешно отправлен в репозиторий: https://github.com/$GITHUB_USER/$REPO_NAME"