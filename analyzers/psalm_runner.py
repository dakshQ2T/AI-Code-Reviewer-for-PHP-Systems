import subprocess

def run_psalm(file_path):
    try:
        result = subprocess.run(
            ["vendor\\bin\\psalm.bat", file_path],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        return f"Psalm error: {e}"