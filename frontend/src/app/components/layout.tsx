"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';

const navLinks = [
  { name: 'Overview', href: '/' },
  { name: 'News Feed', href: '/news' },
  { name: 'Ticker Explorer', href: '/ticker' },
  { name: 'Model Insights', href: '/model' },
];

export default function Layout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="flex h-screen bg-gray-100 dark:bg-gray-900">
      <aside className="w-64 bg-white dark:bg-gray-800 shadow-md">
        <div className="p-4">
          <h1 className="text-2xl font-bold text-gray-800 dark:text-white">Finance App</h1>
        </div>
        <nav>
          <ul>
            {navLinks.map((link) => {
              const isActive = pathname === link.href;
              return (
                <li key={link.name}>
                  <Link href={link.href} className={`block p-4 text-lg ${isActive ? 'bg-gray-200 dark:bg-gray-700' : ''} hover:bg-gray-100 dark:hover:bg-gray-600`}>
                      {link.name}
                  </Link>
                </li>
              );
            })}
          </ul>
        </nav>
      </aside>
      <main className="flex-1 p-8 overflow-y-auto">
        {children}
      </main>
    </div>
  );
}
