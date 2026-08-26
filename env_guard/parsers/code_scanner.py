import os
import re

# File extensions mapped to their environment variable regex patterns
LANGUAGE_PATTERNS = {
    ".py": [
        r"os\.getenv\(['\"]([A-Za-z0-9_]+)['\"]",
        r"os\.environ\[['\"]([A-Za-z0-9_]+)['\"]",
        r"os\.environ\.get\(['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".js": [
        r"process\.env\.([A-Za-z0-9_]+)",
        r"process\.env\[['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".jsx": [
        r"process\.env\.([A-Za-z0-9_]+)",
        r"process\.env\[['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".ts": [
        r"process\.env\.([A-Za-z0-9_]+)",
        r"process\.env\[['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".tsx": [
        r"process\.env\.([A-Za-z0-9_]+)",
        r"process\.env\[['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".go": [
        r"os\.Getenv\(['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".rs": [
        r"env::var\(['\"]([A-Za-z0-9_]+)['\"]"
    ],
    ".php": [
        r"\$_ENV\['([A-Za-z0-9_]+)'\]",
        r"getenv\(['\"]([A-Za-z0-9_]+)['\"]"
    ]
}

IGNORE_DIRS = {".venv", "venv", ".git", "__pycache__", "node_modules", "dist", "build"}

def scan_project_for_env_vars(target_dir: str):
    referenced_vars = set()

    for root, dirs, files in os.walk(target_dir):
        # Skip ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]

        for file in files:
            ext = os.path.splitext(file)[1].lower()
            
            # If the file type is supported in our language map
            if ext in LANGUAGE_PATTERNS:
                file_path = os.path.join(root, file)
                
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        
                        # Run each regex pattern for that specific language
                        for pattern in LANGUAGE_PATTERNS[ext]:
                            matches = re.findall(pattern, content)
                            referenced_vars.update(matches)
                except Exception:
                    continue

    return list(referenced_vars)