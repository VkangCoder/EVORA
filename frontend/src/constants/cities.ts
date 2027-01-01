export const CITIES = [
  { code: 'hcm', name: 'TP.HCM' },
  { code: 'da-nang', name: 'Đà Nẵng' },
  { code: 'nha-trang', name: 'Nha Trang' },
] as const;

export type CityCode = (typeof CITIES)[number]['code'];

export function getCityName(code: string): string {
  return CITIES.find((city) => city.code === code)?.name ?? code;
}
