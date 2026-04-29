'use client';
import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Sidebar } from '@/components/Sidebar';
import { Header } from '@/components/Header';
import { Playground } from '@/components/Playground';
export default function Home(){ const [active,setActive]=useState('genai'); const [dark,setDark]=useState(false); useEffect(()=>{document.documentElement.classList.toggle('dark',dark);},[dark]); return <main className="min-h-screen p-5 md:p-8"><div className="grid grid-cols-1 lg:grid-cols-[290px_1fr] gap-7 max-w-[1500px] mx-auto"><Sidebar active={active} setActive={setActive}/><section><Header dark={dark} setDark={setDark}/><motion.div key={active} initial={{opacity:0,y:16}} animate={{opacity:1,y:0}} transition={{duration:.35}}><Playground mode={active}/></motion.div></section></div></main>; }
