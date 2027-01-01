export const paths = {
  home: '/',

  // Auth
  login: '/login',
  register: '/register',

  // Customer
  myTickets: '/my-tickets',

  events: {
    detail: (id: string | number) => `/events/${id}`,
    seats: (id: string | number) => `/events/${id}/seats`,
  },

  checkout: (orderId: string | number) => `/checkout/${orderId}`,

  // Dashboard (doanh nghiệp)
  cms: {
    overview: '/cms',
    venues: {
      new: '/cms/venues/new',
      detail: (id: string | number) => `/cms/venues/${id}`,
    },
    events: {
      new: '/cms/events/new',
      detail: (id: string | number) => `/cms/events/${id}`,
    },
    approvals: '/cms/approvals',
    orders: '/cms/orders',
    checkin: '/cms/checkin',
  },
};
