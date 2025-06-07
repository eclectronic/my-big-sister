import { Component, OnInit } from '@angular/core';
import { RouterOutlet, Router } from '@angular/router';
import { CommonModule } from '@angular/common';
import { TaskService } from './services/task.service';

export interface Task {
  id: number;
  title: string;
  completed: boolean;
  is_recurring: boolean;
  created_at: string;
  last_reset: string;
}

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, CommonModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent implements OnInit {
  title = 'Task Manager';
  tasks: Task[] = [];
  newTask = '';
  newTaskRecurring = false;

  constructor(private taskService: TaskService, private router: Router) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.taskService.getTasks().subscribe({
      next: (response: any) => {
        this.tasks = response.tasks || [];
      },
      error: (error) => {
        console.error('Error loading tasks:', error);
      }
    });
  }

  toggleTask(taskId: number, event: any) {
    const isChecked = event.target.checked;
    this.taskService.toggleTask(taskId).subscribe({
      next: (updatedTask) => {
        const taskIndex = this.tasks.findIndex(t => t.id === taskId);
        if (taskIndex !== -1) {
          this.tasks[taskIndex] = updatedTask;
        }
      },
      error: (error) => {
        console.error('Error toggling task:', error);
        // Fallback: update locally
        const task = this.tasks.find(t => t.id === taskId);
        if (task) {
          task.completed = isChecked;
        }
      }
    });
  }

  editTasks() {
    // Navigate to edit tasks view
    this.router.navigate(['/edit-tasks']);
  }

  editEvents() {
    // Navigate to edit events view
    console.log('Navigate to edit events');
  }
}