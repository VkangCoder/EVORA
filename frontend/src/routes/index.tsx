
import { createBrowserRouter } from 'react-router';

import { paths } from './paths';
import MainLayout from '@/layouts/main-layout';

import HomePage from '@/pages/home';
import LoginPage from '@/pages/auth/login';
import RegisterPage from '@/pages/auth/register';
import MyTicketsPage from '@/pages/my-tickets';
import CheckoutPage from '@/pages/checkout';

import EventDetailPage from '@/pages/events/event-detail';
import EventSeatsPage from '@/pages/events/event-seats';

import ApprovalsPage from '@/pages/cms/approvals';
import CheckinPage from '@/pages/cms/checkin';
import OrdersPage from '@/pages/cms/orders';
import EventNewPage from '@/pages/cms/events/new';
import CmsEventDetailPage from '@/pages/cms/events/detail';
import VenueNewPage from '@/pages/cms/venues/new';
import VenueDetailPage from '@/pages/cms/venues/detail';

import NotFoundPage from '@/pages/not-found';

export const router = createBrowserRouter([
  {
    element: <MainLayout />,
    children: [
      {
        path: paths.home,
        element: <HomePage />,
      },
      {
        path: paths.login,
        element: <LoginPage />,
      },
      {
        path: paths.register,
        element: <RegisterPage />,
      },
      {
        path: paths.myTickets,
        element: <MyTicketsPage />,
      },
      {
        path: '/events/:id',
        element: <EventDetailPage />,
      },
      {
        path: '/events/:id/seats',
        element: <EventSeatsPage />,
      },
      {
        path: '/checkout/:orderId',
        element: <CheckoutPage />,
      },
      {
        path: paths.cms.approvals,
        element: <ApprovalsPage />,
      },
      {
        path: paths.cms.checkin,
        element: <CheckinPage />,
      },
      {
        path: paths.cms.orders,
        element: <OrdersPage />,
      },
      {
        path: paths.cms.events.new,
        element: <EventNewPage />,
      },
      {
        path: paths.cms.events.detail(':id'),
        element: <CmsEventDetailPage />,
      },
      {
        path: paths.cms.venues.new,
        element: <VenueNewPage />,
      },
      {
        path: paths.cms.venues.detail(':id'),
        element: <VenueDetailPage />,
      },
      {
        path: '*',
        element: <NotFoundPage />,
      },
    ],
  },
]);
