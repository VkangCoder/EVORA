
import { Outlet } from 'react-router';

import AppFooter from '@/components/organisms/app-footer';
import AppHeader from '@/components/organisms/app-header';

export default function MainLayout() {
  return (
    <div className="bg-background flex min-h-dvh flex-col">
      <AppHeader />

      <main className="flex-1">
        <Outlet />
      </main>

      <AppFooter />
    </div>
  );
}
