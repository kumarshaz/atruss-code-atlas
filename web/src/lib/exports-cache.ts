import fs from 'node:fs';
import path from 'node:path';

export interface CatalogIndexEntry {
  overall_score: number;
  overall_grade: string;
  security_score: number;
  security_grade: string;
  pipeline_score: number;
  technical_debt_score: number;
  ast_engine: string;
  critical_threats: number;
  prod_secrets: number;
  fitness_violations: number;
  vuln_count: number;
  architecture_styles: string[];
  agentic_findings_count: number;
  external_sarif_count: number;
}

export interface CatalogIndexPayload {
  schema_version: string;
  repo_count: number;
  summary: Record<string, any>;
  repositories: Record<string, CatalogIndexEntry>;
}

const jsonCache = new Map<string, any>();
const catalogLowerMapCache = new Map<string, Map<string, CatalogIndexEntry>>();

function candidatePaths(relativePath: string, cwd: string = process.cwd()): string[] {
  return [
    path.resolve(cwd, '../exports/latest', relativePath),
    path.resolve(cwd, 'src/data/latest', relativePath),
  ];
}

function readJsonCached(candidates: string[]): { resolved: string; data: any } | null {
  for (const candidate of candidates) {
    const resolved = path.resolve(candidate);
    if (jsonCache.has(resolved)) {
      return { resolved, data: jsonCache.get(resolved) };
    }
    if (!fs.existsSync(resolved)) continue;
    try {
      const parsed = JSON.parse(fs.readFileSync(resolved, 'utf8'));
      jsonCache.set(resolved, parsed);
      return { resolved, data: parsed };
    } catch {
      jsonCache.set(resolved, null);
      return null;
    }
  }
  return null;
}

function normalizeEntry(raw: any): CatalogIndexEntry {
  return {
    overall_score: Number(raw?.overall_score ?? 0),
    overall_grade: String(raw?.overall_grade ?? 'F'),
    security_score: Number(raw?.security_score ?? 0),
    security_grade: String(raw?.security_grade ?? 'F'),
    pipeline_score: Number(raw?.pipeline_score ?? 0),
    technical_debt_score: Number(raw?.technical_debt_score ?? 0),
    ast_engine: String(raw?.ast_engine ?? 'fallback'),
    critical_threats: Number(raw?.critical_threats ?? 0),
    prod_secrets: Number(raw?.prod_secrets ?? 0),
    fitness_violations: Number(raw?.fitness_violations ?? 0),
    vuln_count: Number(raw?.vuln_count ?? 0),
    architecture_styles: Array.isArray(raw?.architecture_styles)
      ? raw.architecture_styles.map((s: any) => String(s))
      : [],
    agentic_findings_count: Number(raw?.agentic_findings_count ?? 0),
    external_sarif_count: Number(raw?.external_sarif_count ?? 0),
  };
}

export function loadCatalogHistorySnapshots(cwd: string = process.cwd()): any[] {
  const hit = readJsonCached(candidatePaths('catalog-history.json', cwd));
  const data = hit?.data;
  if (Array.isArray(data?.snapshots)) return data.snapshots;
  if (Array.isArray(data)) return data;
  return [];
}

export function loadCatalogIndex(cwd: string = process.cwd()): CatalogIndexPayload | null {
  const hit = readJsonCached(candidatePaths('catalog-index.json', cwd));
  if (!hit || !hit.data || typeof hit.data !== 'object') return null;

  const raw = hit.data;
  const repositories: Record<string, CatalogIndexEntry> = {};
  if (raw.repositories && typeof raw.repositories === 'object') {
    for (const [key, value] of Object.entries(raw.repositories)) {
      if (value && typeof value === 'object') {
        repositories[key] = normalizeEntry(value);
      }
    }
  }

  return {
    schema_version: String(raw.schema_version ?? '1.0'),
    repo_count: Number(raw.repo_count ?? Object.keys(repositories).length),
    summary: raw.summary && typeof raw.summary === 'object' ? raw.summary : {},
    repositories,
  };
}

export function lookupCatalogRepo(
  org: string,
  repo: string,
  cwd: string = process.cwd()
): CatalogIndexEntry | null {
  const hit = readJsonCached(candidatePaths('catalog-index.json', cwd));
  if (!hit || !hit.data || typeof hit.data !== 'object') return null;

  let lowerMap = catalogLowerMapCache.get(hit.resolved);
  if (!lowerMap) {
    lowerMap = new Map<string, CatalogIndexEntry>();
    const rawRepos = hit.data.repositories;
    if (rawRepos && typeof rawRepos === 'object') {
      for (const [key, value] of Object.entries(rawRepos)) {
        if (value && typeof value === 'object') {
          lowerMap.set(key.trim().toLowerCase(), normalizeEntry(value));
        }
      }
    }
    catalogLowerMapCache.set(hit.resolved, lowerMap);
  }

  const lookupKey = `${String(org || '').trim()}/${String(repo || '').trim()}`.toLowerCase();
  return lowerMap.get(lookupKey) ?? null;
}

export function loadDriftReport(cwd: string = process.cwd()): any | null {
  const hit = readJsonCached(candidatePaths('drift/drift_report.json', cwd));
  if (!hit || !hit.data || typeof hit.data !== 'object') return null;
  return hit.data;
}

export function loadOrgsSummary(cwd: string = process.cwd()): any[] {
  const hit = readJsonCached(candidatePaths('orgs-summary.json', cwd));
  if (Array.isArray(hit?.data)) return hit.data;
  return [];
}

export function loadRepoAnalysisJson(
  org: string,
  repo: string,
  cwd: string = process.cwd()
): any | null {
  const cleanOrg = String(org || '').trim();
  const cleanRepo = String(repo || '').trim();
  const safeOrg = (cleanOrg || 'local').replace(/\//g, '_');
  const candidates: string[] = [];

  for (const baseDir of candidatePaths('reports', cwd)) {
    candidates.push(
      path.join(baseDir, `${cleanOrg}-${cleanRepo}-analysis.json`),
      path.join(baseDir, `${safeOrg}-${cleanRepo}-analysis.json`),
      path.join(baseDir, `local-${cleanRepo}-analysis.json`),
      path.join(baseDir, `${cleanRepo}-analysis.json`)
    );
  }

  const hit = readJsonCached(candidates);
  return hit?.data && typeof hit.data === 'object' ? hit.data : null;
}

export function clearExportsCache(): void {
  jsonCache.clear();
  catalogLowerMapCache.clear();
}
