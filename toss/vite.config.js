import { defineConfig } from 'vite';
export default defineConfig({ base: './', publicDir: 'public', build: { outDir: 'dist', target: 'es2020', assetsInlineLimit: 0 } });
