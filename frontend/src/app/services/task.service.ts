import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, of } from 'rxjs';
import { map } from 'rxjs/operators';
import { Task } from '../app.component';

@Injectable({
  providedIn: 'root'
})
export class TaskService {
  private apiUrl = '/api/'; // Relative URL for proxy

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

  // Initialize CSRF token
  initializeCsrf(): Observable<any> {
    return this.http.get(`${this.apiUrl}csrf/`, { withCredentials: true });
  }

  getTasks(): Observable<any> {
    return this.http.get<any>(`${this.apiUrl}home/`, this.getHttpOptions());
  }

  createTask(task: any): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}add-task/`, task, this.getHttpOptions());
  }

  updateTask(taskId: number, task: Partial<Task>): Observable<Task> {
    return this.http.put<Task>(`${this.apiUrl}update-task/${taskId}/`, task, this.getHttpOptions());
  }

  deleteTask(taskId: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}delete-task/${taskId}/`, this.getHttpOptions());
  }

  toggleTask(taskId: number): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}toggle-task/${taskId}/`, {}, this.getHttpOptions());
  }

  toggleRecurring(taskId: number): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}toggle-recurring/${taskId}/`, {}, this.getHttpOptions());
  }
}