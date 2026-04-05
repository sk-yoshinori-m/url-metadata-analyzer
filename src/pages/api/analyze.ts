import type { APIRoute } from 'astro';
import { fetchMetadata } from '../../lib/metadata';

export const POST: APIRoute = async ({ request }) => {
  let url: string;
  try {
    const body = await request.json() as { url?: unknown };
    url = String(body.url ?? '').trim();
  } catch {
    return Response.json({ error: 'Invalid request body' }, { status: 400 });
  }

  if (!url) {
    return Response.json({ error: 'URL is required' }, { status: 400 });
  }

  try {
    new URL(url);
  } catch {
    return Response.json({ error: 'Invalid URL format' }, { status: 400 });
  }

  try {
    const metadata = await fetchMetadata(url);
    return Response.json(metadata);
  } catch (err) {
    const message = err instanceof Error ? err.message : 'Failed to fetch URL';
    return Response.json({ error: message }, { status: 502 });
  }
};
