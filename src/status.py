# Убедитесь, что вы в нужной ветке
git checkout fix/status-message

# Перезаписываем файл с дефектом
cat > src/status.py << 'EOF'
"""Формирование строки состояния для учебного репозитория."""

def format_status(version: str, deployed: bool) -> str:
    """Возвращает человекочитаемое состояние публикации."""
    details = "temporary"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"

if __name__ == "__main__":
    print(format_status("1.0", deployed=True))
