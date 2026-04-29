import type { Config } from 'tailwindcss';
const config: Config = { content: ['./app/**/*.{js,ts,jsx,tsx}', './components/**/*.{js,ts,jsx,tsx}'], theme: { extend: { boxShadow: { neu: '12px 12px 24px rgba(163,177,198,.45), -12px -12px 24px rgba(255,255,255,.9)', neon: '0 0 28px rgba(56,189,248,.38)' } } }, plugins: [] };
export default config;
