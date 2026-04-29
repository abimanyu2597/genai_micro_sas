import './globals.css';
import type { Metadata } from 'next';
export const metadata: Metadata = { title: 'GenAI Agentic SaaS', description: 'Interactive GenAI, RAG and Agentic AI platform' };
export default function RootLayout({ children }: { children: React.ReactNode }) { return <html lang="en"><body>{children}</body></html>; }
