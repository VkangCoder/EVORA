
export type EventCardType = 'default' | 'featured' | 'compact';

export interface Event {
  id: number;
  category: string;
  type: string;
  title: string;
  date: string;
  city: string;
  price: string;
  color: string;
  artwork: 'circle' | 'music' | 'pottery' | 'chat';
  status: string;
}

export interface EventCardProps {
  event: Event;
  type?: EventCardType;
  className?: string;
}
