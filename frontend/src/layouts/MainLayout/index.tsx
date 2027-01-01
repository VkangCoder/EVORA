import { Outlet } from 'react-router';

import Footer from '@/layouts/MainLayout/Footer';
import Header from '@/layouts/MainLayout/Header';

export default function MainLayout() {
  return (
    <div className="flex min-h-screen flex-col">
      <Header />

      <main className="flex-1">
        <Outlet />
      </main>

      <Footer />
    </div>
  );
}
