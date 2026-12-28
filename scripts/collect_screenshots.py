import subprocess
import time
import os
import sys
import signal
import requests
from pathlib import Path

# -------------------------------------------------------------------
# Helper to start the Streamlit app as a background process
# -------------------------------------------------------------------
def start_streamlit(project_root: Path):
    """Launch `streamlit run app.py` in the given project root.
    Returns the subprocess.Popen object.
    """
    # Ensure the environment variable that disables Streamlit's auto‑reload is set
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

# -------------------------------------------------------------------
# Wait until the local Streamlit server is reachable (http://localhost:8501)
# -------------------------------------------------------------------
def wait_for_server(url: str = "http://localhost:8501", timeout: int = 60):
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

# -------------------------------------------------------------------
# Capture screenshots using Playwright (headless Chromium)
# -------------------------------------------------------------------
def capture_screenshots(output_dir: Path):
    from playwright.sync_api import sync_playwright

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

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        page.goto("http://localhost:8501")
        # Give the sidebar some time to render
        page.wait_for_timeout(2000)
        for label, filename in pages:
            # Click the sidebar navigation button that contains the label text
            try:
                # Streamlit renders navigation items as <button> with the text
                page.click(f"button:has-text('{label}')")
                page.wait_for_timeout(1500)  # wait for content to load
                page.screenshot(path=str(output_dir / filename))
                print(f"Captured {filename}")
            except Exception as e:
                # Write a small text file indicating the failure
                err_path = output_dir / f"MISSING_{filename}.txt"
                err_path.write_text(f"Failed to capture '{label}': {e}")
                print(f"Missing {filename}: {e}")
        browser.close()

# -------------------------------------------------------------------
# Main orchestration
# -------------------------------------------------------------------
def main():
    project_root = Path(__file__).resolve().parents[2]  # ANTARA_REBUILT root
    assets_dir = project_root / "docs" / "Report_Assets" / "screenshots"
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Start Streamlit
    proc = start_streamlit(project_root)
    try:
        if not wait_for_server():
            print("Streamlit server did not start within timeout.")
            return
        print("Streamlit server is up. Capturing screenshots…")
        capture_screenshots(assets_dir)
    finally:
        # Terminate the Streamlit process gracefully
        if proc.poll() is None:
            os.kill(proc.pid, signal.SIGTERM)
            proc.wait(timeout=10)
        print("Streamlit process terminated.")

if __name__ == "__main__":
    main()
