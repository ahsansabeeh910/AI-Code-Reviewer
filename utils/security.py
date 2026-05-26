import tempfile
import subprocess


def security_scan(code):

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".py",
        mode="w"
    ) as f:

        f.write(code)

        temp_path = f.name

    result = subprocess.run(
        ["bandit", "-r", temp_path],
        capture_output=True,
        text=True
    )

    return result.stdout