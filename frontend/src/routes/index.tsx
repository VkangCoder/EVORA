import { createBrowserRouter } from 'react-router';

import MainLayout from '@/layouts/main-layout';
import { paths } from '@/routes/paths';

export const router = createBrowserRouter([
  {
    path: '/',
    Component: MainLayout,
    children: [
      // Trang khách hàng
      {
        index: true,
        lazy: () => import('@/pages/home'),
      },
      {
        path: paths.login.slice(1),
        lazy: () => import('@/pages/auth/login'),
      },
      {
        path: paths.register.slice(1),
        lazy: () => import('@/pages/auth/register'),
      },
      {
        path: paths.myTickets.slice(1),
        lazy: () => import('@/pages/my-tickets'),
      },

      // Sự kiện công khai
      {
        path: paths.eventDetail(':id').slice(1),
        lazy: () => import('@/pages/events/event-detail'),
      },
      {
        path: paths.eventSeats(':id').slice(1),
        lazy: () => import('@/pages/events/event-seats'),
      },

      // Thanh toán
      {
        path: paths.checkout(':orderId').slice(1),
        lazy: () => import('@/pages/checkout'),
      },

      // CMS - Địa điểm
      {
        path: paths.cmsVenueNew.slice(1),
        lazy: () => import('@/pages/cms/venues/new'),
      },
      {
        path: paths.cmsVenueDetail(':id').slice(1),
        lazy: () => import('@/pages/cms/venues/detail'),
      },

      // CMS - Sự kiện
      {
        path: paths.cmsEventNew.slice(1),
        lazy: () => import('@/pages/cms/events/new'),
      },
      {
        path: paths.cmsEventDetail(':id').slice(1),
        lazy: () => import('@/pages/cms/events/detail'),
      },

      // CMS - Quản lý
      {
        path: paths.cmsApprovals.slice(1),
        lazy: () => import('@/pages/cms/approvals'),
      },
      {
        path: paths.cmsOrders.slice(1),
        lazy: () => import('@/pages/cms/orders'),
      },
      {
        path: paths.cmsCheckin.slice(1),
        lazy: () => import('@/pages/cms/checkin'),
      },

      // Không tìm thấy trang
      {
        path: '*',
        lazy: () => import('@/pages/not-found'),
      },
    ],
  },
]);
