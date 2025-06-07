
import { Routes } from '@angular/router';
import { EditTasksComponent } from './components/edit-tasks/edit-tasks.component';

export const routes: Routes = [
  { path: '', redirectTo: '/dashboard', pathMatch: 'full' },
  { path: 'dashboard', loadComponent: () => import('./app.component').then(m => m.AppComponent) },
  { path: 'edit-tasks', component: EditTasksComponent },
  { path: '**', redirectTo: '/dashboard' }
];
