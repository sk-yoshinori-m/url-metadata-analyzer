import * as cheerio from 'cheerio';

export interface MetadataResult {
  url: string;
  title: string;
  metaDescription: string;
  ogTitle: string;
  ogDescription: string;
  ogImage: string;
  canonical: string;
  charset: string;
  robots: string;
  h1: string;
  fetchedAt: string;
}

export async function fetchMetadata(url: string): Promise<MetadataResult> {
  const response = await fetch(url, {
    headers: {
      'User-Agent': 'Mozilla/5.0 (compatible; URLMetadataAnalyzer/1.0)',
    },
    redirect: 'follow',
    signal: AbortSignal.timeout(10000),
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
  }

  const html = await response.text();
  const $ = cheerio.load(html);

  const title = $('title').first().text().trim();
  const metaDescription =
    $('meta[name="description"]').attr('content')?.trim() ?? '';
  const ogTitle =
    $('meta[property="og:title"]').attr('content')?.trim() ?? '';
  const ogDescription =
    $('meta[property="og:description"]').attr('content')?.trim() ?? '';
  const ogImage =
    $('meta[property="og:image"]').attr('content')?.trim() ?? '';
  const canonical =
    $('link[rel="canonical"]').attr('href')?.trim() ?? '';
  const charset =
    $('meta[charset]').attr('charset')?.trim() ??
    $('meta[http-equiv="Content-Type"]').attr('content')?.match(/charset=([^\s;]+)/i)?.[1] ??
    '';
  const robots =
    $('meta[name="robots"]').attr('content')?.trim() ?? '';
  const h1 = $('h1').first().text().trim();

  return {
    url,
    title,
    metaDescription,
    ogTitle,
    ogDescription,
    ogImage,
    canonical,
    charset,
    robots,
    h1,
    fetchedAt: new Date().toISOString(),
  };
}

export function toCSVRow(result: MetadataResult): string {
  const fields = [
    result.url,
    result.title,
    result.metaDescription,
    result.ogTitle,
    result.ogDescription,
    result.ogImage,
    result.canonical,
    result.charset,
    result.robots,
    result.h1,
    result.fetchedAt,
  ];
  return fields.map(escapeCSV).join(',');
}

export const CSV_HEADER =
  'URL,Title,Meta Description,OG Title,OG Description,OG Image,Canonical,Charset,Robots,H1,Fetched At';

function escapeCSV(value: string): string {
  if (value.includes(',') || value.includes('"') || value.includes('\n')) {
    return `"${value.replace(/"/g, '""')}"`;
  }
  return value;
}
