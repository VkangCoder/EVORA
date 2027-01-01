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
