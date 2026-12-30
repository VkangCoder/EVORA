export const paths = {
  home: '/',

  // Customer
  login: '/login',
  register: '/register',
  myTickets: '/my-tickets',

  // Events
  events: {
    detail: (id: string | number) => `/events/${id}`,
    seats: (id: string | number) => `/events/${id}/seats`,
  },

  // Checkout
  checkout: (orderId: string | number) => `/checkout/${orderId}`,

  // CMS
  cms: {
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
