#!/bin/bash
# Скрипт для инициализации Git-репозитория, создания удалённого репозитория на GitHub и пуша.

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

# Инициализируем Git
git init

# Добавляем все файлы
git add .

# Делаем первый коммит
git commit -m "Initial commit: Поиск дублирующихся файлов"

# Создаём репозиторий на GitHub (публичный)
# Если нужен приватный, замените --public на --private
REPO_NAME="dedupe-scanner-cli"
gh repo create "$REPO_NAME" --public --source=. --remote=origin --push

# Если репозиторий уже существует, можно пропустить создание и добавить remote вручную:
# git remote add origin https://github.com/<username>/$REPO_NAME.git
# git push -u origin main

echo "✅ Репозиторий успешно создан и залит на GitHub: https://github.com/$(gh api user -q .login)/$REPO_NAME"