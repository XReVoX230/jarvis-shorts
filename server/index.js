// Başlatıcı: .env dosyasını yükler, sonra uygulamayı açar.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const envFile = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '.env');
if (process.argv.includes('--demo')) process.env.MOCK = '1'; // Windows'ta da çalışan demo modu
else if (fs.existsSync(envFile)) process.loadEnvFile(envFile);

await import('./app.js');
await import('./jarvis.js');
