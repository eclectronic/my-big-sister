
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
  title = 'My Big Sister';
  tasks: Task[] = [];

  constructor(private taskService: TaskService, private router: Router) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.taskService.getTasks().subscribe({
      next: (tasks) => {
        this.tasks = tasks;
      },
      error: (error) => {
        console.error('Error loading tasks:', error);
        // For demo purposes, load some sample tasks
        this.tasks = [
          { id: 1, title: 'Brush teeth', completed: false, is_recurring: true, created_at: '2024-01-01', last_reset: '2024-01-01' },
          { id: 2, title: 'Take vitamins', completed: true, is_recurring: true, created_at: '2024-01-01', last_reset: '2024-01-01' },
          { id: 3, title: 'Submit homework', completed: false, is_recurring: false, created_at: '2024-01-01', last_reset: '2024-01-01' }
        ];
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
