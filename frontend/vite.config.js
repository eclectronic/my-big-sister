
import { defineConfig } from 'vite';

export default defineConfig({
  server: {
    allowedHosts: [
      '35f52ae2-3d11-4cf5-bd59-38154d0bb167-00-3kncx32u932ff.worf.replit.dev',
      '.replit.dev'
    ],
    host: '0.0.0.0',
    port: 4200
  }
});
