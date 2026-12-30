
export const paths = {
  // Trang khách hàng
  home: '/',
  register: '/register',
  login: '/login',
  myTickets: '/my-tickets',

  // Sự kiện công khai
  eventDetail: (id: string | number) => `/events/${id}`,
  eventSeats: (id: string | number) => `/events/${id}/seats`,

  // Thanh toán
  checkout: (orderId: string | number) => `/checkout/${orderId}`,

  // CMS - Địa điểm
  cmsVenueNew: '/cms/venues/new',
  cmsVenueDetail: (id: string | number) => `/cms/venues/${id}`,

  // CMS - Sự kiện
  cmsEventNew: '/cms/events/new',
  cmsEventDetail: (id: string | number) => `/cms/events/${id}`,

  // CMS - Quản lý
  cmsApprovals: '/cms/approvals',
  cmsOrders: '/cms/orders',
  cmsCheckin: '/cms/checkin',
};
