import datetime
import json
import os


class TaskManager:
    """A lightweight task manager for tracking project items."""

    def __init__(self, storage_file="tasks.json"):
        self.storage_file = storage_file
        self.tasks = self._load_tasks()

    def _load_tasks(self):
        if not os.path.exists(self.storage_file):
            return []
        try:
            with open(self.storage_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def _save_tasks(self):
        with open(self.storage_file, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, title, priority="medium"):
        task = {
            "id": len(self.tasks) + 1,
            "title": title.strip(),
            "priority": priority.lower(),
            "completed": False,
            "created_at": datetime.datetime.now().isoformat(),
        }
        self.tasks.append(task)
        self._save_tasks()
        return task

    def complete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                task["completed_at"] = datetime.datetime.now().isoformat()
                self._save_tasks()
                return True
        return False

    def list_tasks(self, show_completed=True):
        if show_completed:
            return self.tasks
        return [t for t in self.tasks if not t["completed"]]

    def get_summary(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t["completed"])
        return {"total": total, "completed": done, "pending": total - done}


if __name__ == "__main__":
    manager = TaskManager()
    manager.add_task("Initialize project structure", priority="high")
    print(manager.get_summary())fef
    ferfSfssFerf
    4Ew
    3f
    ewf
    ewfEWgr
    e
    g%
    y
    gT
    gr
    yh
    t
    56hGR4tgy
    4hju546t4gfbty4h564y4thty
    hg
    th

    rgt

    h
    rh
    yt
    r
    hyt
    gh
    t
