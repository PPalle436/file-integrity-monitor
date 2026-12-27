"""Real-time watching with Watchdog: hash on filesystem event."""
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from fim import hash_file, log_alert
class Handler(FileSystemEventHandler):
    def __init__(self, baseline): self.baseline=baseline
    def on_modified(self, e):
        if e.is_directory: return
        rel=e.src_path.split("/")[-1]
        if rel in self.baseline and hash_file(e.src_path)!=self.baseline[rel]:
            log_alert(f"MODIFIED {rel}"); print(f"MODIFIED {rel}")
def watch_realtime(root, baseline):
    o=Observer(); o.schedule(Handler(baseline), root, recursive=True); o.start(); o.join()
