import fs from 'node:fs';
import path from 'node:path';

export type RefreshCadence = 'daily' | 'weekly';

/** Normalize `<org>/<repo>` into a lowercase lookup key. */
export function normalizeRepoKey(org: string, repo: string): string {
    return `${String(org || '').trim()}/${String(repo || '').trim()}`.toLowerCase();
}

/** Load curated daily-refresh repository keys from manifests/daily-repos.json. */
export function loadDailyRepoKeys(cwd: string = process.cwd()): Set<string> {
    const keys = new Set<string>();
    const candidates = [
        path.resolve(cwd, '../manifests/daily-repos.json'),
        path.resolve(cwd, 'manifests/daily-repos.json'),
    ];
    for (const manifestPath of candidates) {
        if (!fs.existsSync(manifestPath)) continue;
        try {
            const parsed = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
            const entries = Array.isArray(parsed?.repositories) ? parsed.repositories : [];
            for (const entry of entries) {
                if (entry?.full_name) {
                    keys.add(String(entry.full_name).trim().toLowerCase());
                } else if (entry?.org && entry?.name) {
                    keys.add(normalizeRepoKey(entry.org, entry.name));
                }
            }
            if (keys.size > 0) break;
        } catch {
            // Ignore malformed manifest and fall back cleanly.
        }
    }
    return keys;
}

/** Determine whether a repository runs on the daily curated schedule or weekly showcase schedule. */
export function getRefreshCadence(
    org: string,
    repo: string,
    dailyKeys: Set<string>
): RefreshCadence {
    return dailyKeys.has(normalizeRepoKey(org, repo)) ? 'daily' : 'weekly';
}

/** Format an ISO or YYYY-MM-DD scan timestamp in UTC so calendar dates never shift locally. */
export function formatScanDate(value?: string | Date | null, includeYear: boolean = true): string {
    if (!value) return '';
    const raw = value instanceof Date ? value.toISOString() : String(value).trim();
    if (!raw) return '';
    const isoDateOnly = /^\d{4}-\d{2}-\d{2}$/.test(raw) ? `${raw}T00:00:00Z` : raw;
    const parsed = new Date(isoDateOnly);
    if (Number.isNaN(parsed.getTime())) return raw;
    return parsed.toLocaleDateString('en-US', {
        timeZone: 'UTC',
        ...(includeYear ? { year: 'numeric' } : {}),
        month: 'short',
        day: 'numeric',
    });
}
