"""Reminder service for the Todo Console Application."""

import threading
import time
from datetime import datetime
from typing import List, Tuple, Optional
from src.models import TaskList, Task


class ReminderService:
    """Service class to handle reminder notifications for tasks."""

    def __init__(self, task_list: TaskList = None):
        """Initialize the ReminderService with a TaskList."""
        self.task_list = task_list
        self.running = False
        self.check_interval = 60  # Check every minute
        self.reminder_thread = None

    def start_reminder_service(self):
        """Start the background reminder service."""
        if self.running:
            return

        self.running = True
        self.reminder_thread = threading.Thread(target=self._reminder_loop, daemon=True)
        self.reminder_thread.start()

    def stop_reminder_service(self):
        """Stop the background reminder service."""
        self.running = False
        if self.reminder_thread:
            self.reminder_thread.join(timeout=2)  # Wait up to 2 seconds for thread to finish

    def _reminder_loop(self):
        """Main loop for checking and triggering reminders."""
        while self.running:
            try:
                self.check_and_trigger_reminders()
                time.sleep(self.check_interval)
            except Exception as e:
                print(f"Error in reminder service: {e}")
                time.sleep(self.check_interval)  # Continue even if there's an error

    def check_and_trigger_reminders(self):
        """Check all tasks for due reminders and trigger notifications."""
        if not self.task_list:
            return

        current_time = datetime.now()
        all_tasks = self.task_list.get_all_tasks()

        for task in all_tasks:
            if self._is_reminder_due(task, current_time):
                self._trigger_reminder(task)
                # Mark the reminder as triggered to prevent repeated notifications
                if task.reminder_settings:
                    task.reminder_settings.triggered = True

    def _is_reminder_due(self, task: Task, current_time: datetime) -> bool:
        """Check if a task has a reminder that is due."""
        if not task.reminder_settings or not task.due_date:
            return False

        # Don't trigger reminders for completed tasks
        if task.is_complete:
            return False

        # Don't trigger reminders that have already been triggered
        if task.reminder_settings.triggered:
            return False

        reminder_times = task.reminder_settings.reminder_times
        if not reminder_times:
            return False

        # Check if any of the configured reminder times are due now
        for reminder_time in reminder_times:
            reminder_due_time = self._calculate_reminder_time(task.due_date, reminder_time)
            if current_time >= reminder_due_time:
                return True

        return False

    def _calculate_reminder_time(self, due_date: datetime, reminder_time: str) -> datetime:
        """Calculate the time when a reminder should be triggered based on the due date."""
        from datetime import timedelta

        if reminder_time == 'AtDueTime':
            return due_date
        elif reminder_time == '10MinutesBefore':
            return due_date - timedelta(minutes=10)
        elif reminder_time == '1HourBefore':
            return due_date - timedelta(hours=1)
        elif reminder_time == '1DayBefore':
            return due_date - timedelta(days=1)
        else:
            # Default to due time if invalid reminder time
            return due_date

    def _trigger_reminder(self, task: Task):
        """Trigger a reminder notification for a task."""
        print(f"\n🔔 REMINDER: Task '{task.title}' is due soon!")
        if task.due_date:
            print(f"   Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
        print("   Please complete this task soon.\n")

    def get_due_reminders(self) -> List[dict]:
        """
        Get a list of tasks with due reminders that haven't been triggered yet.

        Returns:
            List[dict]: List of dictionaries containing task_id, task_title, and due_time
        """
        if not self.task_list:
            return []

        current_time = datetime.now()
        due_reminders = []

        all_tasks = self.task_list.get_all_tasks()
        for task in all_tasks:
            if self._is_reminder_due(task, current_time):
                due_reminders.append({
                    'task_id': task.id,
                    'task_title': task.title,
                    'due_time': task.due_date
                })

        return due_reminders

    def set_reminder_for_task(self, task_id: int, reminder_times: List[str]) -> Tuple[bool, str]:
        """
        Set reminder times for a specific task.

        Args:
            task_id: The ID of the task
            reminder_times: List of reminder times (e.g., ['AtDueTime', '1HourBefore'])

        Returns:
            Tuple[bool, str]: (success, message)
        """
        if not self.task_list:
            return False, "Task list not available"

        task = self.task_list.get_task_by_id(task_id)
        if not task:
            return False, f"Task with ID {task_id} not found"

        # Validate reminder times
        valid_reminder_times = ['AtDueTime', '10MinutesBefore', '1HourBefore', '1DayBefore']
        invalid_times = [time for time in reminder_times if time not in valid_reminder_times]
        if invalid_times:
            return False, f"Invalid reminder times: {invalid_times}. Valid options are: {valid_reminder_times}"

        # Set the reminder settings
        task.reminder_settings = ReminderSettings(reminder_times=reminder_times, triggered=False)

        return True, f"Reminders set for task '{task.title}'"