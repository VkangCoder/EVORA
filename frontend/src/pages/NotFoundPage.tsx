import { Link } from 'react-router';

import { Button } from '@/components/ui/button';
import { paths } from '@/routes/paths';

export default function NotFoundPage() {
  return (
    <main className="flex min-h-[60vh] flex-col items-center justify-center gap-4 px-4 text-center">
      <title>Không tìm thấy trang — EVORA</title>
      <meta name="robots" content="noindex" />

      <h1 className="text-8xl font-bold text-primary">404</h1>

      <h2 className="text-2xl font-semibold">Không tìm thấy trang</h2>

      <p className="text-muted-foreground">
        Trang bạn đang tìm kiếm không tồn tại hoặc đã được di chuyển.
      </p>

      <Button asChild size="lg" className="mt-2 h-12 rounded-md px-6">
        <Link to={paths.home}>Quay về trang chủ</Link>
      </Button>
    </main>
  );
}
