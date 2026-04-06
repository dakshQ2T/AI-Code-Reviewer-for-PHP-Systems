import subprocess

def run_phpstan(file_path):
    try:
        result = subprocess.run(
            ["vendor\\bin\\phpstan.bat", "analyse", file_path, "--level=max"],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        return f"PHPStan error: {e}"