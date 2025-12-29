#!/usr/bin/env python3
"""
Генератор дерева файлов с эмодзи для README.md
Автор: ChatGPT / Ассистент
"""

import os
import argparse
from pathlib import Path
from typing import List, Dict, Optional

# ============================================================================
# КОНФИГУРАЦИЯ ЭМОДЗИ
# ============================================================================

FILE_EMOJIS: Dict[str, str] = {
    # Веб-разработка
    '.html': '🌐', '.htm': '🌐', '.xhtml': '🌐',
    '.css': '🎨', '.scss': '🎨', '.sass': '🎨', '.less': '🎨',
    '.js': '📜', '.jsx': '⚛️', '.mjs': '📜',
    '.ts': '📘', '.tsx': '⚛️',
    '.vue': '🟢', '.svelte': '✨',
    '.astro': '🚀',
    
    # Backend языки
    '.py': '🐍', '.pyc': '🐍', '.pyo': '🐍', '.pyw': '🐍',
    '.php': '🐘', '.phtml': '🐘', '.php3': '🐘', '.php4': '🐘',
    '.java': '☕', '.class': '☕', '.jar': '☕',
    '.rb': '💎', '.erb': '💎',
    '.go': '🐹',
    '.rs': '🦀',
    '.cpp': '🐯', '.c': '🐯', '.h': '📘', '.hpp': '🐯', '.hxx': '🐯',
    '.cs': '♯', '.csx': '♯',
    '.swift': '🐦',
    '.kt': '🔷', '.kts': '🔷',
    '.scala': '⚡',
    '.pl': '🐪', '.pm': '🐪',
    
    # Базы данных и данные
    '.sql': '🗄️', '.sqlite': '🗄️', '.sqlite3': '🗄️', '.db': '🗄️',
    '.json': '📋', '.jsonl': '📋', '.ndjson': '📋',
    '.yaml': '📋', '.yml': '📋',
    '.xml': '📋', '.xsd': '📋', '.xsl': '📋',
    '.csv': '📊', '.tsv': '📊', '.xlsx': '📊', '.xls': '📊',
    '.toml': '⚙️',
    '.ini': '⚙️', '.cfg': '⚙️', '.conf': '⚙️', '.properties': '⚙️',
    
    # Документация
    '.md': '📖', '.markdown': '📖',
    '.txt': '📄', '.text': '📄',
    '.rst': '📖',
    '.tex': '📘', '.bib': '📘',
    '.pdf': '📕',
    '.doc': '📘', '.docx': '📘', '.odt': '📘',
    '.ppt': '📽️', '.pptx': '📽️',
    
    # Изображения
    '.jpg': '🖼️', '.jpeg': '🖼️', '.jfif': '🖼️',
    '.png': '🖼️', '.webp': '🖼️', '.bmp': '🖼️', '.tiff': '🖼️',
    '.gif': '🖼️', '.ico': '🖼️', '.icns': '🖼️',
    '.svg': '🎨', '.ai': '🎨', '.eps': '🎨',
    '.psd': '🎨', '.xd': '🎨', '.fig': '🎨', '.sketch': '🎨',
    
    # Шрифты
    '.ttf': '🔤', '.otf': '🔤', '.woff': '🔤', '.woff2': '🔤', '.eot': '🔤',
    
    # Медиа
    '.mp3': '🎵', '.wav': '🎵', '.flac': '🎵', '.aac': '🎵', '.ogg': '🎵',
    '.mp4': '🎬', '.avi': '🎬', '.mov': '🎬', '.mkv': '🎬', '.webm': '🎬',
    '.flv': '🎬', '.wmv': '🎬',
    
    # Архивы
    '.zip': '📦', '.tar': '📦', '.gz': '📦', '.bz2': '📦', '.xz': '📦',
    '.rar': '📦', '.7z': '📦', '.dmg': '📦',
    
    # Исполняемые файлы
    '.exe': '⚙️', '.msi': '⚙️',
    '.dll': '🔧', '.so': '🔧', '.dylib': '🔧',
    '.bin': '🔧', '.app': '🔧',
    
    # Скрипты и shell
    '.sh': '🐚', '.bash': '🐚', '.zsh': '🐚', '.fish': '🐚',
    '.ps1': '💻', '.psm1': '💻', '.bat': '💻', '.cmd': '💻',
    '.vbs': '💻',
    
    # Виртуальные машины и контейнеры
    '.vmx': '🖥️', '.vmdk': '🖥️', '.ova': '🖥️',
    '.iso': '💿',
    
    # Прочие
    '.log': '📝', '.tmp': '🗑️', '.cache': '🗑️',
    '.bak': '💾', '.backup': '💾',
    '.lock': '🔒',
}

SPECIAL_FILES: Dict[str, str] = {
    # Конфигурационные файлы
    '.gitignore': '👁️',
    '.gitattributes': '👁️',
    '.gitmodules': '👁️',
    '.gitkeep': '👁️',
    '.env': '🔑',
    '.env.local': '🔑',
    '.env.development': '🔑',
    '.env.production': '🔑',
    '.env.test': '🔑',
    '.env.example': '🔑',
    'dockerfile': '🐳',
    'docker-compose': '🐳',
    '.dockerignore': '🐳',
    'makefile': '🔨',
    'cmakelists.txt': '🔨',
    
    # Файлы проектов
    'package.json': '📦',
    'package-lock.json': '📦',
    'yarn.lock': '📦',
    'pnpm-lock.yaml': '📦',
    'composer.json': '🎻',
    'composer.lock': '🎻',
    'pom.xml': '📦',
    'build.gradle': '📦',
    'build.gradle.kts': '📦',
    'cargo.toml': '🦀',
    'go.mod': '🐹',
    'requirements.txt': '📋',
    'pipfile': '📋',
    'pipfile.lock': '📋',
    'poetry.lock': '📋',
    
    # Документация проекта
    'readme': '📖',
    'readme.md': '📖',
    'readme.txt': '📖',
    'license': '⚖️',
    'license.txt': '⚖️',
    'license.md': '⚖️',
    'changelog': '📋',
    'changelog.md': '📋',
    'contributing': '👥',
    'contributing.md': '👥',
    'code_of_conduct': '🤝',
    'code_of_conduct.md': '🤝',
    
    # Конфигурации IDE/редакторов
    '.editorconfig': '⚙️',
    '.prettierrc': '🎨',
    '.eslintrc': '🔍',
    '.eslintignore': '🔍',
    '.stylelintrc': '🎨',
    '.babelrc': '🔄',
    'tsconfig.json': '📘',
    'webpack.config': '📦',
    'vite.config': '⚡',
    'rollup.config': '📦',
    
    # Тестирование
    'jest.config': '🃏',
    '.coveragerc': '📊',
    '.travis.yml': '👷',
    '.github': '🐙',
    'github': '🐙',
}

# ============================================================================
# ОСНОВНЫЕ ФУНКЦИИ
# ============================================================================

def get_file_emoji(filename: str) -> str:
    """
    Возвращает соответствующий эмодзи для файла.
    
    Args:
        filename: Имя файла
        
    Returns:
        Эмодзи для отображения
    """
    filename_lower = filename.lower()
    
    # Проверяем специальные файлы по имени
    for special_name, emoji in SPECIAL_FILES.items():
        if special_name in filename_lower:
            return emoji
    
    # Проверяем по расширению
    file_ext = Path(filename).suffix.lower()
    if file_ext in FILE_EMOJIS:
        return FILE_EMOJIS[file_ext]
    
    # Проверяем скрытые файлы (начинающиеся с точки)
    if filename.startswith('.'):
        return '👁️'
    
    # Файлы без расширения
    if '.' not in filename:
        return '📝'
    
    # Дефолтный эмодзи для неизвестных расширений
    return '📄'


def should_ignore(item: str, ignore_patterns: List[str]) -> bool:
    """
    Проверяет, нужно ли игнорировать файл/папку.
    
    Args:
        item: Имя файла/папки
        ignore_patterns: Список паттернов для игнорирования
        
    Returns:
        True если нужно игнорировать, иначе False
    """
    for pattern in ignore_patterns:
        # Проверка полного совпадения
        if item == pattern:
            return True
        # Проверка на начало (для .git, .idea и т.д.)
        if pattern.startswith('.') and item.startswith(pattern):
            return True
        # Проверка содержания
        if pattern in item:
            return True
        # Проверка по расширению (например, *.pyc)
        if pattern.startswith('*') and item.endswith(pattern[1:]):
            return True
    return False


def generate_tree(
    path: str,
    prefix: str = "",
    ignore_patterns: Optional[List[str]] = None,
    max_depth: int = 5,
    current_depth: int = 0,
    show_hidden: bool = False
) -> List[str]:
    """
    Рекурсивно генерирует дерево файловой структуры.
    
    Args:
        path: Путь к директории
        prefix: Префикс для отступов
        ignore_patterns: Паттерны для игнорирования
        max_depth: Максимальная глубина рекурсии
        current_depth: Текущая глубина рекурсии
        show_hidden: Показывать скрытые файлы/папки
        
    Returns:
        Список строк дерева
    """
    if ignore_patterns is None:
        ignore_patterns = [
            ".git", "__pycache__", "node_modules", ".idea", ".vscode",
            "venv", "env", ".env", "dist", "build",
            "*.pyc", "*.pyo", ".pytest_cache", ".coverage",
            ".mypy_cache", ".ruff_cache", "__pycache__",
            "target", ".next", ".nuxt", ".output", "out",
            "coverage", ".nyc_output", ".sass-cache",
        ]
    
    # Проверка максимальной глубины
    if current_depth >= max_depth:
        return [f"{prefix}└── 📁 ... (depth limit: {max_depth})"]
    
    try:
        items = os.listdir(path)
    except PermissionError:
        return [f"{prefix}└── 🔒 [Permission Denied]"]
    except FileNotFoundError:
        return [f"{prefix}└── ❌ [Path Not Found: {path}]"]
    
    # Фильтрация элементов
    filtered_items = []
    for item in items:
        # Пропускаем скрытые файлы если не включен флаг
        if not show_hidden and item.startswith('.'):
            continue
        
        # Проверяем игнорируемые паттерны
        if should_ignore(item, ignore_patterns):
            continue
        
        filtered_items.append(item)
    
    # Сортировка: сначала директории, потом файлы, всё по алфавиту
    dirs = sorted([
        d for d in filtered_items 
        if os.path.isdir(os.path.join(path, d))
    ])
    files = sorted([
        f for f in filtered_items 
        if os.path.isfile(os.path.join(path, f))
    ])
    sorted_items = dirs + files
    
    tree_lines = []
    for i, item in enumerate(sorted_items):
        full_path = os.path.join(path, item)
        is_last = (i == len(sorted_items) - 1)
        
        if os.path.isdir(full_path):
            # Выбираем эмодзи для папки
            if item.startswith('.'):
                folder_emoji = '📂'  # Скрытая папка
            elif item in ['src', 'source', 'sources']:
                folder_emoji = '📁'  # Исходный код
            elif item in ['tests', 'test', '__tests__', '__test__']:
                folder_emoji = '🧪'  # Тесты
            elif item in ['docs', 'documentation']:
                folder_emoji = '📚'  # Документация
            elif item in ['assets', 'static', 'public', 'media']:
                folder_emoji = '🖼️'  # Ресурсы
            elif item in ['config', 'configuration', 'conf']:
                folder_emoji = '⚙️'  # Конфигурация
            elif item in ['scripts', 'bin']:
                folder_emoji = '📜'  # Скрипты
            elif item in ['logs', 'tmp', 'temp', 'cache']:
                folder_emoji = '🗑️'  # Временные файлы
            else:
                folder_emoji = '📁'  # Обычная папка
            
            tree_lines.append(
                f"{prefix}{'└── ' if is_last else '├── '}{folder_emoji} {item}"
            )
            
            # Рекурсивный вызов для поддиректорий
            extension = "    " if is_last else "│   "
            tree_lines.extend(
                generate_tree(
                    full_path,
                    prefix + extension,
                    ignore_patterns,
                    max_depth,
                    current_depth + 1,
                    show_hidden
                )
            )
        else:
            # Файл
            emoji = get_file_emoji(item)
            tree_lines.append(
                f"{prefix}{'└── ' if is_last else '├── '}{emoji} {item}"
            )
    
    return tree_lines


def generate_statistics(path: str, ignore_patterns: List[str]) -> Dict:
    """
    Собирает статистику по файлам в директории.
    
    Args:
        path: Путь к директории
        ignore_patterns: Паттерны для игнорирования
        
    Returns:
        Словарь со статистикой
    """
    stats = {
        'total_dirs': 0,
        'total_files': 0,
        'extensions': {},
        'largest_files': [],
        'by_type': {}
    }
    
    try:
        for root, dirs, files in os.walk(path):
            # Фильтрация директорий
            dirs[:] = [d for d in dirs if not should_ignore(d, ignore_patterns)]
            files = [f for f in files if not should_ignore(f, ignore_patterns)]
            
            stats['total_dirs'] += len(dirs)
            stats['total_files'] += len(files)
            
            # Статистика по расширениям
            for file in files:
                ext = Path(file).suffix.lower()
                if ext:
                    stats['extensions'][ext] = stats['extensions'].get(ext, 0) + 1
                
                # Тип файла по эмодзи
                emoji_type = get_file_emoji(file)
                if emoji_type in stats['by_type']:
                    stats['by_type'][emoji_type].append(file)
                else:
                    stats['by_type'][emoji_type] = [file]
                
                # Поиск крупных файлов (упрощенно)
                try:
                    file_path = os.path.join(root, file)
                    size = os.path.getsize(file_path)
                    if size > 1024 * 1024:  # > 1MB
                        stats['largest_files'].append((file, size))
                except (OSError, PermissionError):
                    pass
                    
    except Exception as e:
        stats['error'] = str(e)
    
    # Сортируем расширения по количеству файлов
    stats['extensions'] = dict(
        sorted(stats['extensions'].items(), key=lambda x: x[1], reverse=True)
    )
    
    # Сортируем крупные файлы по размеру
    stats['largest_files'].sort(key=lambda x: x[1], reverse=True)
    
    return stats


def format_statistics(stats: Dict, project_name: str) -> str:
    """
    Форматирует статистику в читаемый вид.
    
    Args:
        stats: Словарь со статистикой
        project_name: Имя проекта
        
    Returns:
        Отформатированная строка со статистикой
    """
    lines = [
        f"\n📊 **Статистика проекта `{project_name}`**:",
        f"```",
        f"├── 📁 Папок: {stats['total_dirs']:,}",
        f"├── 📄 Файлов: {stats['total_files']:,}",
        f"├── 📏 Всего: {stats['total_dirs'] + stats['total_files']:,} элементов",
    ]
    
    # Топ расширений
    if stats['extensions']:
        lines.append(f"└── 📈 Распределение по расширениям:")
        
        top_exts = list(stats['extensions'].items())[:8]
        for i, (ext, count) in enumerate(top_exts):
            ext_display = ext if ext else "(без расширения)"
            prefix = "    └──" if i == len(top_exts) - 1 else "    ├──"
            lines.append(f"{prefix} {ext_display}: {count:,}")
    
    # Крупные файлы
    if stats['largest_files'][:3]:
        lines.append(f"\n🏋️  **Самые крупные файлы:**")
        for file, size in stats['largest_files'][:3]:
            size_mb = size / (1024 * 1024)
            lines.append(f"  • {file} ({size_mb:.1f} MB)")
    
    lines.append("```")
    
    return "\n".join(lines)


def create_readme_content(
    tree_lines: List[str],
    project_name: str,
    stats: Optional[Dict] = None,
    include_legend: bool = True
) -> str:
    """
    Создает полное содержимое для README.md.
    
    Args:
        tree_lines: Строки дерева
        project_name: Имя проекта
        stats: Статистика проекта
        include_legend: Включать ли легенду
        
    Returns:
        Полное содержимое для README.md
    """
    # Заголовок
    content = [
        f"# 📁 Структура проекта `{project_name}`",
        "",
        "## 🗂️ Дерево файлов",
        "```",
        f"📦 {project_name}/",
    ]
    
    # Добавляем дерево
    content.extend(tree_lines)
    content.append("```")
    
    # Добавляем статистику
    if stats and 'total_files' in stats:
        content.append("")
        content.append(format_statistics(stats, project_name))
    
    # Добавляем легенду
    if include_legend:
        content.extend([
            "",
            "## 📋 Легенда эмодзи",
            "",
            "### 📁 Папки",
            "| Эмодзи | Описание |",
            "|--------|----------|",
            "| 📁 | Обычная папка |",
            "| 📂 | Скрытая папка (начинается с `.`) |",
            "| 🧪 | Папка с тестами |",
            "| 📚 | Документация |",
            "| 🖼️ | Ресурсы (изображения, медиа) |",
            "| ⚙️ | Конфигурация |",
            "",
            "### 📄 Файлы",
            "| Эмодзи | Тип файла | Примеры |",
            "|--------|-----------|---------|",
            "| 🐍 | Python | `.py`, `.pyc` |",
            "| 📜 | JavaScript | `.js`, `.mjs` |",
            "| 📘 | TypeScript / C++ / Java | `.ts`, `.cpp`, `.java` |",
            "| 🐘 | PHP | `.php`, `.phtml` |",
            "| 🌐 | HTML | `.html`, `.htm` |",
            "| 🎨 | Стили | `.css`, `.scss`, `.sass` |",
            "| ⚛️ | Компоненты | `.jsx`, `.tsx`, `.vue` |",
            "| 📦 | Пакеты / Архивы | `.zip`, `package.json` |",
            "| 🗄️ | Базы данных | `.sql`, `.sqlite` |",
            "| 📋 | Конфигурации / Данные | `.json`, `.yaml`, `.xml` |",
            "| 🔑 | Файлы окружения | `.env`, `.env.local` |",
            "| 🐳 | Docker | `Dockerfile`, `docker-compose.yml` |",
            "| 🐚 | Shell скрипты | `.sh`, `.bash` |",
            "| 👁️ | Git / Скрытые файлы | `.gitignore`, `.gitattributes` |",
            "| 📖 | Документация | `.md`, `README` |",
            "| 🖼️ | Изображения | `.jpg`, `.png`, `.svg` |",
            "| 🎵 | Аудио | `.mp3`, `.wav` |",
            "| 🎬 | Видео | `.mp4`, `.avi` |",
            "| ⚖️ | Лицензии | `LICENSE`, `LICENSE.md` |",
            "| 🔒 | Защищенные / Lock файлы | `.lock` |",
            "",
            "> 💡 **Примечание:** Некоторые файлы могут иметь специальные эмодзи, ",
            "> основанные на их имени (например, `README.md` → 📖, `.env` → 🔑).",
        ])
    
    return "\n".join(content)


def save_to_file(content: str, filename: str, verbose: bool = True):
    """
    Сохраняет содержимое в файл.
    
    Args:
        content: Содержимое для сохранения
        filename: Имя файла
        verbose: Выводить ли информацию в консоль
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        if verbose:
            print(f"✅ Файл успешно сохранен: {filename}")
            print(f"📏 Размер: {len(content):,} символов")
            
    except IOError as e:
        print(f"❌ Ошибка при сохранении файла: {e}")


# ============================================================================
# ТОЧКА ВХОДА
# ============================================================================

def main():
    """Основная функция программы."""
    parser = argparse.ArgumentParser(
        description='Генератор дерева файлов с эмодзи для README.md',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  %(prog)s                        # Генерирует дерево текущей директории
  %(prog)s -p ./src -d 3         # Дерево папки src с глубиной 3
  %(prog)s -o STRUCTURE.md -f    # Полная документация в STRUCTURE.md
  %(prog)s --hidden --depth 10   # Показать скрытые файлы с глубиной 10
  %(prog)s --no-legend --simple  # Только дерево без легенды
        """
    )
    
    parser.add_argument(
        '--path', '-p',
        default='.',
        help='Путь к целевой директории (по умолчанию: текущая)'
    )
    
    parser.add_argument(
        '--output', '-o',
        default='PROJECT_STRUCTURE.md',
        help='Имя выходного файла (по умолчанию: PROJECT_STRUCTURE.md)'
    )
    
    parser.add_argument(
        '--depth', '-d',
        type=int,
        default=5,
        help='Максимальная глубина рекурсии (по умолчанию: 5)'
    )
    
    parser.add_argument(
        '--full', '-f',
        action='store_true',
        help='Сгенерировать полную документацию со статистикой и легендой'
    )
    
    parser.add_argument(
        '--simple', '-s',
        action='store_true',
        help='Простое дерево без дополнительной информации'
    )
    
    parser.add_argument(
        '--no-legend',
        action='store_true',
        help='Не добавлять легенду эмодзи'
    )
    
    parser.add_argument(
        '--hidden',
        action='store_true',
        help='Показывать скрытые файлы и папки'
    )
    
    parser.add_argument(
        '--ignore', '-i',
        nargs='+',
        default=None,
        help='Дополнительные паттерны для игнорирования'
    )
    
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Включить сбор статистики (автоматически включается с --full)'
    )
    
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Тихий режим (меньше вывода в консоль)'
    )
    
    args = parser.parse_args()
    
    # Настройка параметров
    base_ignore = [
        ".git", "__pycache__", "node_modules", ".idea", ".vscode",
        "venv", "env", ".env", "dist", "build", "*.pyc",
        ".pytest_cache", ".coverage", ".mypy_cache",
        "target", ".next", ".nuxt", ".output", "out",
        "coverage", ".nyc_output", "__pycache__",
    ]
    
    if args.ignore:
        ignore_patterns = base_ignore + args.ignore
    else:
        ignore_patterns = base_ignore
    
    # Определяем режимы
    include_stats = args.full or args.stats
    include_legend = not args.no_legend and (args.full or not args.simple)
    
    # Информация о запуске
    if not args.quiet:
        print("🎄 Генератор дерева файлов с эмодзи")
        print("=" * 50)
        print(f"📂 Целевая директория: {os.path.abspath(args.path)}")
        print(f"📝 Выходной файл: {args.output}")
        print(f"📊 Максимальная глубина: {args.depth}")
        print(f"🔍 Показывать скрытые: {'Да' if args.hidden else 'Нет'}")
        print(f"📈 Собирать статистику: {'Да' if include_stats else 'Нет'}")
        print(f"📋 Добавлять легенду: {'Да' if include_legend else 'Нет'}")
        print("=" * 50)
    
    try:
        # Получаем абсолютный путь и имя проекта
        abs_path = os.path.abspath(args.path)
        project_name = os.path.basename(abs_path) if args.path != '.' else os.path.basename(os.getcwd())
        
        if not args.quiet:
            print(f"🔍 Сканирование директории: {project_name}")
        
        # Генерируем дерево
        tree_lines = generate_tree(
            path=abs_path,
            ignore_patterns=ignore_patterns,
            max_depth=args.depth,
            show_hidden=args.hidden
        )
        
        # Собираем статистику если нужно
        stats = None
        if include_stats:
            if not args.quiet:
                print("📊 Сбор статистики...")
            stats = generate_statistics(abs_path, ignore_patterns)
        
        # Формируем содержимое
        if args.simple:
            # Простой режим - только дерево
            content = f"```\n📦 {project_name}/\n" + "\n".join(tree_lines) + "\n```"
        else:
            # Полный режим
            content = create_readme_content(
                tree_lines=tree_lines,
                project_name=project_name,
                stats=stats if include_stats else None,
                include_legend=include_legend
            )
        
        # Сохраняем в файл
        save_to_file(content, args.output, verbose=not args.quiet)
        
        # Дополнительная информация
        if not args.quiet:
            print("\n✅ Готово!")
            print(f"📁 Всего строк в дереве: {len(tree_lines):,}")
            if stats:
                print(f"📈 Файлов найдено: {stats.get('total_files', 0):,}")
                print(f"📂 Папок найдено: {stats.get('total_dirs', 0):,}")
            
            # Показываем превью
            print("\n👀 Превью (первые 15 строк):")
            print("-" * 50)
            for line in content.split('\n')[:15]:
                print(line)
            if len(content.split('\n')) > 15:
                print("...")
            print("-" * 50)
            
    except KeyboardInterrupt:
        print("\n⏹️  Прервано пользователем")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        if not args.quiet:
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()