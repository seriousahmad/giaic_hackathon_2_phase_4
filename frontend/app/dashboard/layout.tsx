'use client';

import { ReactNode, useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { apiService } from '@/lib/api';

export default function DashboardLayout({
  children,
}: {
  children: ReactNode;
}) {
  const router = useRouter();
  const [user, setUser] = useState<{ name?: string; email?: string } | null>(null);

  // Load user data on component mount
  useEffect(() => {
    // Try to get user info from localStorage or make an API call
    // For now, we'll just check if there's a token
    const token = localStorage.getItem('access_token');
    if (!token) {
      // Redirect to login if no token
      router.push('/login');
    } else {
      // In a real app, you might fetch user profile here
      // For now, we'll just use a placeholder
      setUser({
        name: localStorage.getItem('user_name') || 'User',
        email: localStorage.getItem('user_email') || 'user@example.com'
      });
    }
  }, [router]);

  const handleLogout = async () => {
    try {
      // Call the logout API service
      await apiService.auth.logout();

      // Clear any remaining user data from localStorage
      localStorage.removeItem('user_name');
      localStorage.removeItem('user_email');

      // Redirect to login page
      router.push('/login');
      router.refresh();
    } catch (error) {
      console.error('Logout error:', error);
      // Even if the API call fails, clear local storage and redirect
      localStorage.removeItem('access_token');
      localStorage.removeItem('user_name');
      localStorage.removeItem('user_email');
      router.push('/login');
      router.refresh();
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <header className="bg-white/80 backdrop-blur-sm shadow-sm border-b border-white/20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-semibold text-gray-900 bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                Todo Dashboard
              </h1>
            </div>
            <div className="flex items-center space-x-4">
              <div className="hidden md:block text-sm text-gray-600">
                Welcome, {user?.name || user?.email || 'User'}
              </div>
              <Button
                variant="outline"
                size="sm"
                onClick={handleLogout}
              >
                Logout
              </Button>
            </div>
          </div>
        </div>
      </header>
      <main>
        {children}
      </main>
    </div>
  );
}