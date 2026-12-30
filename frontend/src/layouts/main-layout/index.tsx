
import { Outlet } from 'react-router';

import AppHeader from '@/components/organisms/app-header';
import AppFooter from '@/components/organisms/app-footer';

export default function MainLayout() {
  return (
    <div className="flex min-h-screen flex-col">
      <AppHeader />

      <main className="flex-1">
        <Outlet />
      </main>

      <AppFooter />
    </div>
  );
}
