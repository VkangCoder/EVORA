import type { Event } from '@/types/event.types';

export type EventCardType = 'default' | 'featured' | 'compact';

export interface EventCardProps {
  event: Event;
  type?: EventCardType;
  className?: string;
}
