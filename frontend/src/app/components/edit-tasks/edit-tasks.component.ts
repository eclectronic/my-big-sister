
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { TaskService } from '../../services/task.service';
import { Task } from '../../app.component';

@Component({
  selector: 'app-edit-tasks',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="edit-container">
      <h1>Edit Tasks</h1>
      
      <div class="add-task">
        <input 
          type="text" 
          [(ngModel)]="newTaskTitle" 
          placeholder="Add new task"
          class="task-input"
          (keyup.enter)="addTask()">
        <label>
          <input type="checkbox" [(ngModel)]="newTaskRecurring"> Recurring
        </label>
        <button (click)="addTask()" class="add-button">Add Task</button>
      </div>

      <ul class="task-list">
        <li *ngFor="let task of tasks" class="task-item">
          <input 
            type="text" 
            [(ngModel)]="task.title" 
            (blur)="updateTask(task)"
            class="editable-text">
          <label>
            <input 
              type="checkbox" 
              [(ngModel)]="task.is_recurring"
              (change)="updateTask(task)"> Recurring
          </label>
          <button (click)="deleteTask(task.id)" class="delete-button">Delete</button>
        </li>
      </ul>

      <button (click)="goBack()" class="back-button">Back to Dashboard</button>
    </div>
  `,
  styles: [`
    .edit-container {
      max-width: 800px;
      margin: 20px auto;
      padding: 20px;
      background: white;
      border-radius: 8px;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .add-task {
      display: flex;
      gap: 10px;
      align-items: center;
      margin-bottom: 20px;
      padding: 15px;
      background: #f8f9fa;
      border-radius: 8px;
    }

    .task-input {
      flex: 1;
      padding: 8px 12px;
      border: 1px solid #ddd;
      border-radius: 4px;
      font-size: 16px;
    }

    .add-button, .back-button {
      background: #4CAF50;
      color: white;
      border: none;
      padding: 8px 16px;
      border-radius: 4px;
      cursor: pointer;
    }

    .back-button {
      background: #2196F3;
      margin-top: 20px;
    }

    .task-list {
      list-style: none;
      padding: 0;
    }

    .task-item {
      display: flex;
      gap: 10px;
      align-items: center;
      padding: 10px;
      border-bottom: 1px solid #eee;
    }

    .editable-text {
      flex: 1;
      padding: 5px;
      border: 1px solid #ddd;
      border-radius: 4px;
    }

    .delete-button {
      background: #f44336;
      color: white;
      border: none;
      padding: 5px 10px;
      border-radius: 4px;
      cursor: pointer;
    }
  `]
})
export class EditTasksComponent implements OnInit {
  tasks: Task[] = [];
  newTaskTitle: string = '';
  newTaskRecurring: boolean = false;

  constructor(private taskService: TaskService, private router: Router) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.taskService.getTasks().subscribe({
      next: (tasks) => this.tasks = tasks,
      error: (error) => console.error('Error loading tasks:', error)
    });
  }

  addTask() {
    if (this.newTaskTitle.trim()) {
      const newTask = {
        title: this.newTaskTitle.trim(),
        is_recurring: this.newTaskRecurring,
        completed: false
      };

      this.taskService.createTask(newTask).subscribe({
        next: (task) => {
          this.tasks.push(task);
          this.newTaskTitle = '';
          this.newTaskRecurring = false;
        },
        error: (error) => console.error('Error creating task:', error)
      });
    }
  }

  updateTask(task: Task) {
    this.taskService.updateTask(task.id, task).subscribe({
      next: (updatedTask) => {
        const index = this.tasks.findIndex(t => t.id === task.id);
        if (index !== -1) {
          this.tasks[index] = updatedTask;
        }
      },
      error: (error) => console.error('Error updating task:', error)
    });
  }

  deleteTask(taskId: number) {
    this.taskService.deleteTask(taskId).subscribe({
      next: () => {
        this.tasks = this.tasks.filter(t => t.id !== taskId);
      },
      error: (error) => console.error('Error deleting task:', error)
    });
  }

  goBack() {
    // Navigate back to dashboard
    this.router.navigate(['/']);
  }
}
