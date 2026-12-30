
import { Link } from 'react-router';

import { paths } from '@/routes/paths';

export function Component() {
  return (
    <main className="flex min-h-[60vh] flex-col items-center justify-center gap-4 px-4 text-center">
      <h1 className="text-8xl font-bold text-primary">404</h1>

      <h2 className="text-2xl font-semibold">
        Không tìm thấy trang
      </h2>

      <p className="text-muted-foreground">
        Trang bạn đang tìm kiếm không tồn tại hoặc đã được di chuyển.
      </p>

      <Link
        to={paths.home}
        className="rounded-md bg-primary px-6 py-3 text-primary-foreground hover:opacity-90"
      >
        Quay về trang chủ
      </Link>
    </main>
  );
}

Component.displayName = 'NotFoundPage';
