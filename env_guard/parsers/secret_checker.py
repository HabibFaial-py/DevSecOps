import os
import re

# Simple regex patterns for accidental secret exposure
SECRET_PATTERNS = {
    "AWS Access Key": r'AKIA[0-9A-Z]{16}',
    "OpenAI Secret Key": r'sk-proj-[a-zA-Z0-9_-]{32,}',
    "Generic Hardcoded Key": r'(?i)(api[_-]?key|secret)\s*=\s*["\'][a-zA-Z0-9_\-]{20,}["\']'
}

def scan_for_secrets(target_dir: str) -> list[dict]:
    """Finds potential API keys accidentally written directly inside source code."""
    vulnerabilities = []

    for root, _, files in os.walk(target_dir):
        if "venv" in root or "node_modules" in root or ".git" in root:
            continue

        for file in files:
            if file.endswith((".py", ".js", ".ts")):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        lines = f.readlines()
                        for line_num, line in enumerate(lines, 1):
                            for key_type, pattern in SECRET_PATTERNS.items():
                                if re.search(pattern, line):
                                    vulnerabilities.append({
                                        "file": os.path.relpath(file_path, target_dir),
                                        "line": line_num,
                                        "type": key_type
                                    })
                except Exception:
                    pass

    return vulnerabilities