import time
import sys
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import shutil

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, vault_path):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / "Inbox"
        self.needs_action = self.vault_path / "Needs_Action"
        # Ensure folders exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)

    def on_created(self, event):
        if event.is_directory:
            return
        
        source = Path(event.src_path)
        # Wait a second for the file to be fully written
        time.sleep(1)
        
        print(f"🔥 New file detected: {source.name}")
        
        dest_file = self.needs_action / f"FILE_{source.name}"
        shutil.copy2(source, dest_file)
        
        # Create the metadata .md file for Claude
        meta_path = dest_file.with_suffix('.md')
        meta_path.write_text(f"---\ntype: file_drop\noriginal_name: {source.name}\nstatus: pending\n---\n\nNew file dropped for processing.")
        
        print(f"✅ Created task in Needs_Action for: {source.name}")

if __name__ == "__main__":
    VAULT_PATH = "./AI_Employee_Vault"
    event_handler = DropFolderHandler(VAULT_PATH)
    observer = Observer()
    # Watch the Inbox folder
    observer.schedule(event_handler, path=str(Path(VAULT_PATH)/"Inbox"), recursive=False)
    
    print(f"🚀 Watcher is RUNNING on {VAULT_PATH}/Inbox...")
    print("Press Ctrl+C to stop.")
    
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()