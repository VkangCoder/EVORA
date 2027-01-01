import { Route, Routes } from 'react-router';

import DashboardLayout from '@/layouts/DashboardLayout';
import MainLayout from '@/layouts/MainLayout';
import LoginPage from '@/pages/auth/LoginPage';
import RegisterPage from '@/pages/auth/RegisterPage';
import CheckoutPage from '@/pages/customer/CheckoutPage';
import EventDetailPage from '@/pages/customer/EventDetailPage';
import EventSeatsPage from '@/pages/customer/EventSeatsPage';
import HomePage from '@/pages/customer/HomePage';
import MyTicketsPage from '@/pages/customer/MyTicketsPage';
import ApprovalsPage from '@/pages/dashboard/ApprovalsPage';
import CheckInPage from '@/pages/dashboard/CheckInPage';
import EventCreatePage from '@/pages/dashboard/EventCreatePage';
import EventManagePage from '@/pages/dashboard/EventManagePage';
import OrdersPage from '@/pages/dashboard/OrdersPage';
import OverviewPage from '@/pages/dashboard/OverviewPage';
import VenueCreatePage from '@/pages/dashboard/VenueCreatePage';
import VenueManagePage from '@/pages/dashboard/VenueManagePage';
import NotFoundPage from '@/pages/NotFoundPage';

function App() {
  return (
    <Routes>
      {/* Khu vực khách hàng - có Header + Footer */}
      <Route element={<MainLayout />}>
        <Route path="/" element={<HomePage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/my-tickets" element={<MyTicketsPage />} />
        <Route path="/events/:id" element={<EventDetailPage />} />
        <Route path="/events/:id/seats" element={<EventSeatsPage />} />
        <Route path="/checkout/:orderId" element={<CheckoutPage />} />
      </Route>

      {/* Khu vực doanh nghiệp - có Sidebar + Topbar */}
      <Route path="/cms" element={<DashboardLayout />}>
        <Route index element={<OverviewPage />} />
        <Route path="events/new" element={<EventCreatePage />} />
        <Route path="events/:id" element={<EventManagePage />} />
        <Route path="venues/new" element={<VenueCreatePage />} />
        <Route path="venues/:id" element={<VenueManagePage />} />
        <Route path="approvals" element={<ApprovalsPage />} />
        <Route path="orders" element={<OrdersPage />} />
        <Route path="checkin" element={<CheckInPage />} />
      </Route>

      {/* Không khớp route nào */}
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
}

export default App;
