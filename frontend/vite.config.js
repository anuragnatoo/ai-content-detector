import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    proxy: {
      // dev proxy: /analyze -> http://localhost:8000/analyze
      '/analyze': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
      },
    },
  },
})
