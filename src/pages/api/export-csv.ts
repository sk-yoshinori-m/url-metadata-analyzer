import type { APIRoute } from 'astro';
import { writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { CSV_HEADER, toCSVRow } from '../../lib/metadata';
import type { MetadataResult } from '../../lib/metadata';

export const POST: APIRoute = async ({ request }) => {
  let rows: MetadataResult[];
  try {
    const body = await request.json() as { rows?: unknown };
    if (!Array.isArray(body.rows)) {
      return Response.json({ error: 'rows must be an array' }, { status: 400 });
    }
    rows = body.rows as MetadataResult[];
  } catch {
    return Response.json({ error: 'Invalid request body' }, { status: 400 });
  }

  if (rows.length === 0) {
    return Response.json({ error: 'No data to export' }, { status: 400 });
  }

  const csvContent =
    [CSV_HEADER, ...rows.map(toCSVRow)].join('\n') + '\n';

  const outputDir = join(process.cwd(), 'output');
  await mkdir(outputDir, { recursive: true });

  const timestamp = new Date()
    .toISOString()
    .replace(/[:.]/g, '-')
    .slice(0, 19);
  const filename = `metadata_${timestamp}.csv`;
  const filepath = join(outputDir, filename);

  await writeFile(filepath, '\uFEFF' + csvContent, 'utf-8');

  return Response.json({ filename, path: filepath });
};
