import type { Key, ReactNode } from 'react';

import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';

export interface DataTableColumn<T> {
  id: string;
  header: string;
  cell: (row: T) => ReactNode;
}

interface DataTableProps<T> {
  columns: DataTableColumn<T>[];
  rows?: T[];
  getRowKey: (row: T) => Key;
  isPending?: boolean;
  errorMessage?: string;
  emptyMessage?: string;
}

export default function DataTable<T>({
  columns,
  rows = [],
  getRowKey,
  isPending = false,
  errorMessage,
  emptyMessage = 'Chưa có dữ liệu',
}: DataTableProps<T>) {
  let message = '';
  if (errorMessage) message = errorMessage;
  else if (isPending) message = 'Đang tải...';
  else if (rows.length === 0) message = emptyMessage;

  return (
    <div className="dark rounded-2xl border bg-card p-5 text-card-foreground">
      <Table>
        <TableHeader>
          <TableRow>
            {columns.map((column) => (
              <TableHead key={column.id}>{column.header}</TableHead>
            ))}
          </TableRow>
        </TableHeader>

        <TableBody>
          {message ? (
            <TableRow>
              <TableCell colSpan={columns.length} className="h-32 text-center">
                {message}
              </TableCell>
            </TableRow>
          ) : (
            rows.map((row) => (
              <TableRow key={getRowKey(row)}>
                {columns.map((column) => (
                  <TableCell key={column.id}>{column.cell(row)}</TableCell>
                ))}
              </TableRow>
            ))
          )}
        </TableBody>
      </Table>
    </div>
  );
}
