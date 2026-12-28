import subprocess
import time
import os
import sys
import signal
from pathlib import Path

# Selenium imports will be available after pip install

def start_streamlit(project_root: Path):
    env = os.environ.copy()
    env["STREAMLIT_SERVER_RUN_ON_SAVE"] = "false"
    process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py"],
        cwd=str(project_root),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
    )
    return process

def wait_for_server(url: str = "http://localhost:8501", timeout: int = 60):
    import requests
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            r = requests.get(url)
            if r.status_code == 200:
                return True
        except Exception:
            pass
        time.sleep(1)
    return False

def capture_screenshots(output_dir: Path):
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service as ChromeService
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.chrome.options import Options

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1280,720")
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

    driver.get("http://localhost:8501")
    time.sleep(2)  # allow page load

    pages = [
        ("Home", "home.png"),
        ("Emotion Analysis", "emotion_analysis.png"),
        ("Emotion Analysis Result", "analysis_result.png"),
        ("Emotion Distribution", "donut_chart.png"),
        ("Emotion Comparison", "bar_chart.png"),
        ("Emotion Radar", "radar_chart.png"),
        ("Emotion Intensity", "intensity_gauge.png"),
        ("Emotion Timeline", "timeline.png"),
        ("Safety Assessment", "safety_assessment.png"),
        ("Model Evaluation", "model_evaluation.png"),
        ("Confusion Matrix", "confusion_matrix.png"),
        ("About", "about.png"),
        ("Technical Data", "technical_data.png"),
    ]

    for label, filename in pages:
        try:
            # Find the sidebar button containing the label text
            btn = driver.find_element(By.XPATH, f"//button[contains(., '{label}')]")
            btn.click()
            time.sleep(1.5)
            driver.save_screenshot(str(output_dir / filename))
            print(f"Captured {filename}")
        except Exception as e:
            err_path = output_dir / f"MISSING_{filename}.txt"
            err_path.write_text(f"Failed to capture '{label}': {e}")
            print(f"Missing {filename}: {e}")
    driver.quit()

def main():
    project_root = Path(__file__).resolve().parents[2]
    assets_dir = project_root / "docs" / "Report_Assets" / "screenshots"
    assets_dir.mkdir(parents=True, exist_ok=True)
    proc = start_streamlit(project_root)
    try:
        if not wait_for_server():
            print("Streamlit server did not start.")
            return
        print("Server ready, capturing screenshots...")
        capture_screenshots(assets_dir)
    finally:
        if proc.poll() is None:
            os.kill(proc.pid, signal.SIGTERM)
            proc.wait(timeout=10)
        print("Streamlit stopped.")

if __name__ == "__main__":
    main()
