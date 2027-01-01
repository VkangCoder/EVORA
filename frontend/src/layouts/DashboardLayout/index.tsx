import { Outlet } from 'react-router';

import Sidebar from '@/layouts/DashboardLayout/Sidebar';
import Topbar from '@/layouts/DashboardLayout/Topbar';

export default function DashboardLayout() {
  return (
    <div className="flex min-h-screen bg-[#0b0b0d] text-white">
      <Sidebar />

      <div className="flex min-w-0 flex-1 flex-col">
        <Topbar />

        <main className="flex-1 p-6">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
