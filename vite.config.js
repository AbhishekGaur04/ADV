import { defineConfig } from 'vite';
import { readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

const root = fileURLToPath(new URL('.', import.meta.url));
// Discover every page, so adding HTML never requires another routing rule.
const input = readdirSync(root)
  .filter((file) => file.endsWith('.html'))
  .map((file) => resolve(root, file));

export default defineConfig({
  root,
  appType: 'mpa',
  input,
  server: { host: '127.0.0.1', port: 5173, strictPort: true },
  preview: { host: '127.0.0.1', port: 4173, strictPort: true },
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    target: ['chrome107', 'edge107', 'firefox104', 'safari16'],
  },
});
