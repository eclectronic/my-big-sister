
import { Routes } from '@angular/router';
import { EditTasksComponent } from './components/edit-tasks/edit-tasks.component';
import { AppComponent } from './app.component';

export const routes: Routes = [
  { path: '', component: AppComponent },
  { path: 'edit-tasks', component: EditTasksComponent },
  { path: '**', redirectTo: '' }
];
