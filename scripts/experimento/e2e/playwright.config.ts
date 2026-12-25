import { defineConfig } from '@playwright/test';

// Usado pelo executar.py para a suíte E2E de regressão e para os testes de tela ocultos.
export default defineConfig({
  testDir: process.env.TESTDIR || './tests',
  fullyParallel: false,
  workers: 1,
  retries: 0,
  timeout: 15_000,
  outputDir: process.env.SAIDA || '/tmp/pw-saida',
  reporter: [['json', { outputFile: process.env.RELATORIO || 'relatorio.json' }]],
  use: {
    baseURL: process.env.WEB_URL || 'http://localhost:8080',
    actionTimeout: 5_000,
    navigationTimeout: 10_000,
  },
});
