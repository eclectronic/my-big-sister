
import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, of } from 'rxjs';
import { Task } from '../app.component';

@Injectable({
  providedIn: 'root'
})
export class TaskService {
  private apiUrl = 'https://35f52ae2-3d11-4cf5-bd59-38154d0bb167-00-3kncx32u932ff.worf.replit.dev/api'; // Django backend URL

  constructor(private http: HttpClient) {}

  private getHttpOptions() {
    return {
      headers: new HttpHeaders({
        'Content-Type': 'application/json',
        'X-CSRFToken': this.getCsrfToken()
      }),
      withCredentials: true
    };
  }

  private getCsrfToken(): string {
    if (typeof document === 'undefined') {
      return ''; // Return empty string during SSR
    }
    const value = `; ${document.cookie}`;
    const parts = value.split(`; csrftoken=`);
    if (parts.length === 2) {
      return parts.pop()?.split(';').shift() || '';
    }
    return '';
  }

  getTasks(): Observable<Task[]> {
    return this.http.get<Task[]>(`${this.apiUrl}/tasks/`, this.getHttpOptions());
  }

  createTask(task: Partial<Task>): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}/tasks/`, task, this.getHttpOptions());
  }

  updateTask(taskId: number, task: Partial<Task>): Observable<Task> {
    return this.http.put<Task>(`${this.apiUrl}/tasks/${taskId}/`, task, this.getHttpOptions());
  }

  deleteTask(taskId: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/tasks/${taskId}/`, this.getHttpOptions());
  }

  toggleTask(taskId: number): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}/toggle-task/${taskId}/`, {}, this.getHttpOptions());
  }
}
