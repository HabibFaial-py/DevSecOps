import os
import re

# Regex pattern matching os.getenv("KEY") or process.env.KEY
ENV_PATTERN = re.compile(r'(?:os\.getenv|process\.env|process\.env\.\[)\(["\']([A-Z0-9_]+)["\']\)?')

def scan_project_for_env_vars(target_dir: str) -> list[str]:
    """Scans all Python/JavaScript files to collect referenced environment variable names."""
    found_vars = set()
    
    for root, _, files in os.walk(target_dir):
        if "venv" in root or "node_modules" in root or ".git" in root:
            continue
            
        for file in files:
            if file.endswith((".py", ".js", ".ts", ".jsx", ".tsx")):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        matches = ENV_PATTERN.findall(content)
                        found_vars.update(matches)
                except Exception:
                    pass

    return list(found_vars)