"""Cloud-DJ desktop tray supervisor.

Runs under pythonw.exe, so there is never a console window. It:
  * attaches to a Cloud-DJ server already listening on :5050, or starts one hidden,
  * puts a Cloud-DJ icon in the notification area with quick actions,
  * watches the server and restarts it if the port goes away,
  * logs to logs\cloud-dj-tray.log (stdout/stderr are redirected there too).

Menu: Open Cloud-DJ | Restart server | Open data folder | Open logs | Exit tray
Exiting the tray leaves the server running; use "Stop server & exit" to stop both.
"""
import os
import socket
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
LOG_DIR = APP_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_PATH = LOG_DIR / "cloud-dj-tray.log"
APP_LOG = LOG_DIR / "cloud-dj.log"
ICON_PATH = APP_DIR / "static" / "cloud-dj.ico"
PYEXE = APP_DIR / ".venv" / "Scripts" / "python.exe"
PORT = int(os.environ.get("CLOUD_DJ_PORT", "5050"))
CREATE_NO_WINDOW = 0x08000000
NETSTAT = r"C:\Windows\System32\netstat.exe"

_child = None
_stop_event = threading.Event()
_icon = None


class _LogStream:
    """pythonw has no stdout: funnel every write into the tray log."""

    def __init__(self, path):
        self.path = path

    def write(self, s):
        if s and s.strip():
            try:
                with open(self.path, "a", encoding="utf-8", errors="replace") as f:
                    f.write(s)
            except Exception:
                pass
        return len(s)

    def flush(self):
        pass

    def isatty(self):
        return False


def _rotate(path, limit):
    try:
        if path.exists() and path.stat().st_size > limit:
            bak = path.with_name(path.name + ".1")
            if bak.exists():
                bak.unlink()
            path.replace(bak)
    except Exception:
        pass


def log(msg):
    try:
        _rotate(LOG_PATH, 512 * 1024)
        with open(LOG_PATH, "a", encoding="utf-8", errors="replace") as f:
            f.write(time.strftime("[%Y-%m-%d %H:%M:%S] ") + str(msg) + "\n")
    except Exception:
        pass


def port_open():
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.6):
            return True
    except OSError:
        return False


def http_ok():
    try:
        urllib.request.urlopen("http://127.0.0.1:%d/login" % PORT, timeout=5)
        return True
    except urllib.error.HTTPError:
        return True  # a 4xx still proves the app answered
    except Exception:
        return False


def app_env():
    env = os.environ.copy()
    env["PORT"] = str(PORT)
    env["PYTHONUNBUFFERED"] = "1"
    home = Path(os.environ.get("USERPROFILE", r"C:\Users\trackerteer"))
    pinned = [
        str(home / "AppData" / "Local" / "Microsoft" / "WinGet" / "Links"),  # ffmpeg / ffprobe
        str(home / "AppData" / "Local" / "hermes" / "node"),                 # node for yt-dlp
    ]
    env["PATH"] = ";".join(pinned + [env.get("PATH", "")])
    return env


def start_server():
    global _child
    if port_open():
        log("start: :%d already listening, nothing to do" % PORT)
        return True
    _rotate(APP_LOG, 8 * 1024 * 1024)
    try:
        handle = open(APP_LOG, "a", encoding="utf-8", errors="replace")
        handle.write("\n[launcher] %s starting app (tray)\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
        handle.flush()
        _child = subprocess.Popen(
            [str(PYEXE), "app.py"],
            cwd=str(APP_DIR),
            stdin=subprocess.DEVNULL,
            stdout=handle,
            stderr=subprocess.STDOUT,
            env=app_env(),
            creationflags=CREATE_NO_WINDOW,
        )
        log("start: spawned pid=%d" % _child.pid)
    except Exception:
        log("start FAILED\n" + traceback.format_exc())
        return False
    for _ in range(60):
        if port_open():
            log("start: :%d is up" % PORT)
            return True
        time.sleep(1)
    log("start: timed out waiting for :%d" % PORT)
    return False


def listening_pids():
    pids = set()
    try:
        out = subprocess.run(
            [NETSTAT, "-ano"], capture_output=True, text=True, timeout=20,
            creationflags=CREATE_NO_WINDOW,
        ).stdout
    except Exception:
        return pids
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[0].upper() == "TCP" and parts[3].upper() == "LISTENING":
            if parts[1].endswith(":%d" % PORT):
                pids.add(parts[4])
    return pids


def stop_server():
    ok = True
    for pid in listening_pids():
        r = subprocess.run(["taskkill", "/PID", pid, "/F", "/T"],
                           capture_output=True, text=True,
                           creationflags=CREATE_NO_WINDOW)
        out = ((r.stdout or "") + (r.stderr or "")).strip().replace("\r", "").replace("\n", " ")
        log("stop: pid=%s rc=%d %s" % (pid, r.returncode, out[:160]))
        ok = ok and r.returncode == 0
    for _ in range(20):
        if not port_open():
            return True
        time.sleep(1)
    return ok and not port_open()


def message(title, text):
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, text, title, 0x40)
    except Exception:
        log("message: %s | %s" % (title, text))


def restart_server(icon=None, item=None):
    log("restart: requested")
    if not stop_server():
        message("Cloud-DJ", "Could not stop the running instance.\n"
                           "It was started by a system task, so restarting it needs admin rights.\n"
                           "Ask Regis to restart it, or run restart-cloud-dj.cmd as Administrator.")
        return
    time.sleep(3)
    start_server()


def open_app(icon=None, item=None):
    webbrowser.open("http://localhost:%d" % PORT)


def open_folder(icon=None, item=None):
    os.startfile(str(APP_DIR))


def open_logs(icon=None, item=None):
    os.startfile(str(APP_LOG))


def quit_only(icon=None, item=None):
    log("exit: tray stopping, server left running")
    _stop_event.set()
    if _icon is not None:
        _icon.stop()


def quit_all(icon=None, item=None):
    log("exit: tray stopping and server stopped")
    stop_server()
    quit_only()


def monitor():
    """Socket-level health only: an HTTP poll every cycle would spam the app's request log."""
    fails = 0
    while not _stop_event.wait(10):
        if port_open():
            fails = 0
            continue
        fails += 1
        log("health: port closed (%d)" % fails)
        if fails >= 2:
            log("health: restarting server")
            if start_server():
                fails = 0


def single_instance_guard():
    """Return the locked socket, or None if another tray already owns the slot."""
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", PORT + 9))
        s.listen(1)
        return s
    except OSError:
        return None


def main():
    global _icon
    guard = single_instance_guard()
    if guard is None:
        log("already running: another tray owns :%d, exiting" % (PORT + 9))
        return
    if port_open():
        log("attach: :%d already listening (started elsewhere)" % PORT)
    else:
        start_server()
    log("health: http=%s" % ("ok" if http_ok() else "no-answer"))
    try:
        import pystray
        from PIL import Image
        img = Image.open(str(ICON_PATH))
        img.load()
        menu = pystray.Menu(
            pystray.MenuItem("Open Cloud-DJ", open_app, default=True),
            pystray.MenuItem("Restart server", restart_server),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Open data folder", open_folder),
            pystray.MenuItem("Open logs", open_logs),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Exit tray (keep server)", quit_only),
            pystray.MenuItem("Stop server & exit", quit_all),
        )
        _icon = pystray.Icon("cloud-dj", img, "Cloud-DJ", menu)
        threading.Thread(target=monitor, daemon=True).start()
        log("tray: icon up (port %d)" % PORT)
        _icon.run()
        log("tray: stopped")
    except Exception:
        log("tray FAILED\n" + traceback.format_exc())


if __name__ == "__main__":
    sys.stdout = sys.stderr = _LogStream(LOG_PATH)
    log("=== tray start (pid %d) ===" % os.getpid())
    try:
        main()
    except Exception:
        log("FATAL\n" + traceback.format_exc())
