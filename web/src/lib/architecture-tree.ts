import { getMermaidClassDefs, safeId, safeLabel } from './mermaid-client';

export type ArchOverlayMode = 'complexity' | 'layer' | 'risk';

export type ArchLayer = 'DOMAIN' | 'APPLICATION' | 'INFRASTRUCTURE' | 'UNKNOWN';

export interface ArchComponentInput {
    name?: string;
    type?: string;
    file?: string;
    file_path?: string;
    ecosystem?: string;
    layer?: string;
    pagerank?: number;
    cyclomatic_complexity?: number;
    complexity?: number;
    dependencies?: string[];
}

export interface ArchOverlayContext {
    fileComplexities?: Array<{
        file?: string;
        file_path?: string;
        cyclomatic?: number;
        cognitive?: number;
        loc?: number;
    }>;
    externalSarifByComponent?: Record<
        string,
        {
            count?: number;
            max_severity?: string;
            layer?: string;
            pagerank?: number;
            blast_radius_count?: number;
        }
    >;
    externalSarifFindings?: Array<{
        mapped_component?: string;
        file_source?: string;
        file_path?: string;
        severity?: string;
        pagerank?: number;
    }>;
    secrets?: Array<{
        file_source?: string;
        file_path?: string;
        context_scope?: string;
        severity?: string;
    }>;
    riskHotspots?: Array<{
        component?: string;
        component_name?: string;
        file_source?: string;
        file_path?: string;
        layer?: string;
        risk_score?: number;
        pagerank?: number;
        external_sarif_count?: number;
        secret_count?: number;
        vuln_count?: number;
    }>;
}

export interface ArchFileSummary {
    file: string;
    count: number;
    samples: string[];
    complexity?: number;
    dominantLayer?: ArchLayer;
    sarifCount?: number;
    secretCount?: number;
    maxRiskScore?: number;
    maxSeverity?: string;
}

export interface ArchDepEdge {
    fromId: string;
    toId: string;
    weight: number;
}

export interface ArchTreeNode {
    id: string;
    parentId: string | null;
    path: string;
    label: string;
    totalComponents: number;
    directComponents: number;
    totalFiles: number;
    children: string[];
    topFiles: ArchFileSummary[];
    internalDeps: ArchDepEdge[];
    maxComplexity: number;
    avgComplexity: number;
    complexitySampleCount: number;
    dominantLayer: ArchLayer;
    layerCounts: Record<ArchLayer, number>;
    sarifCount: number;
    secretCount: number;
    maxRiskScore: number;
    maxSeverity: string;
    maxPagerank: number;
}

export interface ArchTreePayload {
    repoLabel: string;
    hasTree: boolean;
    rootId: string;
    hasLayerData: boolean;
    hasRiskData: boolean;
    nodes: Record<string, ArchTreeNode>;
}

interface RawNode {
    id: string;
    segment: string;
    path: string;
    children: Map<string, RawNode>;
    files: Map<string, string[]>;
    fileCounts: Map<string, number>;
    fileStats: Map<
        string,
        {
            complexity: number;
            layerCounts: Record<ArchLayer, number>;
            sarifCount: number;
            secretCount: number;
            maxRiskScore: number;
            maxSeverity: string;
        }
    >;
    totalComponents: number;
    directComponents: number;
    componentKeys: Set<string>;
    directComplexitySum: number;
    directComplexityCount: number;
    directMaxComplexity: number;
    directLayerCounts: Record<ArchLayer, number>;
    directSarifCount: number;
    directSecretCount: number;
    directMaxRiskScore: number;
    directMaxSeverity: string;
    directMaxPagerank: number;
}

const MAX_SVG_CHILD_BRANCHES = 4;
const MAX_SVG_FILE_NODES = 4;
const MAX_C2C_EDGES = 24;

const SEVERITY_RANK: Record<string, number> = {
    '': 0,
    LOW: 1,
    MEDIUM: 2,
    HIGH: 3,
    CRITICAL: 4,
};

function higherSeverity(a: string, b: string): string {
    const aNorm = String(a || '').trim().toUpperCase();
    const bNorm = String(b || '').trim().toUpperCase();
    return (SEVERITY_RANK[bNorm] || 0) > (SEVERITY_RANK[aNorm] || 0) ? bNorm : aNorm;
}

function normalizeLayer(raw: string | undefined): ArchLayer {
    const val = String(raw || '').trim().toUpperCase();
    if (val === 'DOMAIN' || val.includes('DOMAIN')) return 'DOMAIN';
    if (val === 'APPLICATION' || val === 'APP' || val.includes('APPLICATION')) return 'APPLICATION';
    if (
        val === 'INFRASTRUCTURE' ||
        val === 'INFRA' ||
        val.includes('INFRA') ||
        val === 'ADAPTER' ||
        val === 'IAC'
    ) {
        return 'INFRASTRUCTURE';
    }
    return 'UNKNOWN';
}

function emptyLayerCounts(): Record<ArchLayer, number> {
    return { DOMAIN: 0, APPLICATION: 0, INFRASTRUCTURE: 0, UNKNOWN: 0 };
}

function pickDominantLayer(counts: Record<ArchLayer, number>): ArchLayer {
    const candidates: ArchLayer[] = ['DOMAIN', 'APPLICATION', 'INFRASTRUCTURE'];
    let best: ArchLayer = 'UNKNOWN';
    let bestCount = 0;
    for (const layer of candidates) {
        if (counts[layer] > bestCount) {
            bestCount = counts[layer];
            best = layer;
        }
    }
    return best;
}

function normalizeRelPath(rawFile: string | undefined): string {
    return String(rawFile || '')
        .trim()
        .replace(/\\/g, '/')
        .replace(/^\/+/, '')
        .replace(/^\.\//, '');
}

function normalizePath(rawFile: string | undefined): {
    dirs: string[];
    fileBase: string;
    full: string;
} {
    const normalized = normalizeRelPath(rawFile);
    if (!normalized) {
        return { dirs: [], fileBase: '(unknown)', full: '' };
    }
    const parts = normalized.split('/').filter(Boolean);
    if (parts.length <= 1) {
        return { dirs: [], fileBase: parts[0] || '(unknown)', full: parts[0] || '' };
    }
    return {
        dirs: parts.slice(0, -1),
        fileBase: parts[parts.length - 1] || '(unknown)',
        full: parts.join('/'),
    };
}

function createRawNode(id: string, segment: string, pathStr: string): RawNode {
    return {
        id,
        segment,
        path: pathStr,
        children: new Map(),
        files: new Map(),
        fileCounts: new Map(),
        fileStats: new Map(),
        totalComponents: 0,
        directComponents: 0,
        componentKeys: new Set(),
        directComplexitySum: 0,
        directComplexityCount: 0,
        directMaxComplexity: 0,
        directLayerCounts: emptyLayerCounts(),
        directSarifCount: 0,
        directSecretCount: 0,
        directMaxRiskScore: 0,
        directMaxSeverity: '',
        directMaxPagerank: 0,
    };
}

/** Collapse single-child folder chains (except root) to eliminate redundant click depth. */
function compressSingleChildFolders(node: RawNode, isRoot: boolean): void {
    for (const child of node.children.values()) {
        compressSingleChildFolders(child, false);
    }
    if (isRoot) return;

    while (node.files.size === 0 && node.children.size === 1) {
        const onlyChild = node.children.values().next().value as RawNode | undefined;
        if (!onlyChild) break;
        node.segment = `${node.segment}/${onlyChild.segment}`;
        node.path = onlyChild.path;
        node.children = onlyChild.children;
        node.files = onlyChild.files;
        node.fileCounts = onlyChild.fileCounts;
        node.fileStats = onlyChild.fileStats;
        node.directComponents = onlyChild.directComponents;
        node.directComplexitySum = onlyChild.directComplexitySum;
        node.directComplexityCount = onlyChild.directComplexityCount;
        node.directMaxComplexity = onlyChild.directMaxComplexity;
        node.directLayerCounts = onlyChild.directLayerCounts;
        node.directSarifCount = onlyChild.directSarifCount;
        node.directSecretCount = onlyChild.directSecretCount;
        node.directMaxRiskScore = onlyChild.directMaxRiskScore;
        node.directMaxSeverity = onlyChild.directMaxSeverity;
        node.directMaxPagerank = onlyChild.directMaxPagerank;
    }
}

interface AggregatedStats {
    totalComponents: number;
    maxComplexity: number;
    complexitySum: number;
    complexityCount: number;
    layerCounts: Record<ArchLayer, number>;
    sarifCount: number;
    secretCount: number;
    maxRiskScore: number;
    maxSeverity: string;
    maxPagerank: number;
}

function recomputeStats(node: RawNode, out: Map<RawNode, AggregatedStats>): AggregatedStats {
    let totalComponents = node.directComponents;
    let maxComplexity = node.directMaxComplexity;
    let complexitySum = node.directComplexitySum;
    let complexityCount = node.directComplexityCount;
    const layerCounts: Record<ArchLayer, number> = { ...node.directLayerCounts };
    let sarifCount = node.directSarifCount;
    let secretCount = node.directSecretCount;
    let maxRiskScore = node.directMaxRiskScore;
    let maxSeverity = node.directMaxSeverity;
    let maxPagerank = node.directMaxPagerank;

    for (const child of node.children.values()) {
        const cStats = recomputeStats(child, out);
        totalComponents += cStats.totalComponents;
        maxComplexity = Math.max(maxComplexity, cStats.maxComplexity);
        complexitySum += cStats.complexitySum;
        complexityCount += cStats.complexityCount;
        layerCounts.DOMAIN += cStats.layerCounts.DOMAIN;
        layerCounts.APPLICATION += cStats.layerCounts.APPLICATION;
        layerCounts.INFRASTRUCTURE += cStats.layerCounts.INFRASTRUCTURE;
        layerCounts.UNKNOWN += cStats.layerCounts.UNKNOWN;
        sarifCount += cStats.sarifCount;
        secretCount += cStats.secretCount;
        maxRiskScore = Math.max(maxRiskScore, cStats.maxRiskScore);
        maxSeverity = higherSeverity(maxSeverity, cStats.maxSeverity);
        maxPagerank = Math.max(maxPagerank, cStats.maxPagerank);
    }

    node.totalComponents = totalComponents;
    const res: AggregatedStats = {
        totalComponents,
        maxComplexity,
        complexitySum,
        complexityCount,
        layerCounts,
        sarifCount,
        secretCount,
        maxRiskScore,
        maxSeverity,
        maxPagerank,
    };
    out.set(node, res);
    return res;
}

/** Build a compact, navigable directory-tree index from analysis architecture components. */
export function buildArchTreeIndex(
    repoLabel: string,
    components: ArchComponentInput[],
    overlay?: ArchOverlayContext
): ArchTreePayload {
    const root = createRawNode('root', repoLabel, '');
    if (!Array.isArray(components) || components.length === 0) {
        return {
            repoLabel,
            hasTree: false,
            rootId: 'root',
            hasLayerData: false,
            hasRiskData: false,
            nodes: {
                root: {
                    id: 'root',
                    parentId: null,
                    path: '',
                    label: repoLabel,
                    totalComponents: 0,
                    directComponents: 0,
                    totalFiles: 0,
                    children: [],
                    topFiles: [],
                    internalDeps: [],
                    maxComplexity: 0,
                    avgComplexity: 0,
                    complexitySampleCount: 0,
                    dominantLayer: 'UNKNOWN',
                    layerCounts: emptyLayerCounts(),
                    sarifCount: 0,
                    secretCount: 0,
                    maxRiskScore: 0,
                    maxSeverity: '',
                    maxPagerank: 0,
                },
            },
        };
    }

    // Index optional overlay signals for fast lookup by relative file path or component name
    const fileComplexityMap = new Map<string, number>();
    for (const fc of overlay?.fileComplexities || []) {
        const key = normalizeRelPath(fc?.file || fc?.file_path).toLowerCase();
        if (!key) continue;
        const val = Math.max(Number(fc?.cognitive || 0), Number(fc?.cyclomatic || 0));
        fileComplexityMap.set(key, Math.max(fileComplexityMap.get(key) || 0, val));
    }

    const sarifByComp = new Map<string, { count: number; maxSeverity: string; pagerank: number }>();
    for (const [compName, info] of Object.entries(overlay?.externalSarifByComponent || {})) {
        sarifByComp.set(compName.toLowerCase(), {
            count: Number(info?.count || 0),
            maxSeverity: String(info?.max_severity || '').toUpperCase(),
            pagerank: Number(info?.pagerank || 0),
        });
    }

    const sarifByFile = new Map<string, { count: number; maxSeverity: string; pagerank: number }>();
    for (const sf of overlay?.externalSarifFindings || []) {
        const key = normalizeRelPath(sf?.file_source || sf?.file_path).toLowerCase();
        if (!key) continue;
        const prev = sarifByFile.get(key) || { count: 0, maxSeverity: '', pagerank: 0 };
        prev.count += 1;
        prev.maxSeverity = higherSeverity(prev.maxSeverity, String(sf?.severity || ''));
        prev.pagerank = Math.max(prev.pagerank, Number(sf?.pagerank || 0));
        sarifByFile.set(key, prev);
    }

    const secretByFile = new Map<string, { count: number; maxSeverity: string }>();
    for (const sec of overlay?.secrets || []) {
        const key = normalizeRelPath(sec?.file_source || sec?.file_path).toLowerCase();
        if (!key) continue;
        const scope = String(sec?.context_scope || 'PRODUCTION').toUpperCase();
        const isNonProd =
            scope === 'TEST_FIXTURE' || scope === 'DOCUMENTATION' || scope === 'EXAMPLE';
        const prev = secretByFile.get(key) || { count: 0, maxSeverity: '' };
        prev.count += 1;
        if (!isNonProd) {
            prev.maxSeverity = higherSeverity(prev.maxSeverity, String(sec?.severity || 'HIGH'));
        }
        secretByFile.set(key, prev);
    }

    const hotspotByComp = new Map<string, { riskScore: number; pagerank: number; layer: ArchLayer }>();
    const hotspotByFile = new Map<string, { riskScore: number; pagerank: number; layer: ArchLayer }>();
    for (const hs of overlay?.riskHotspots || []) {
        const cName = String(hs?.component || hs?.component_name || '').trim().toLowerCase();
        const fKey = normalizeRelPath(hs?.file_source || hs?.file_path).toLowerCase();
        const info = {
            riskScore: Number(hs?.risk_score || 0),
            pagerank: Number(hs?.pagerank || 0),
            layer: normalizeLayer(hs?.layer),
        };
        if (cName) {
            const prev = hotspotByComp.get(cName);
            if (!prev || info.riskScore > prev.riskScore) hotspotByComp.set(cName, info);
        }
        if (fKey) {
            const prev = hotspotByFile.get(fKey);
            if (!prev || info.riskScore > prev.riskScore) hotspotByFile.set(fKey, info);
        }
    }

    let nextId = 1;
    let hasLayerData = false;
    let hasRiskData = false;
    const rawCompLocations = new Map<string, string>();
    const rawDepsByDir = new Map<string, string[]>();
    const seenFileOverlays = new Set<string>();

    for (const comp of components) {
        const name = String(comp?.name || '').trim();
        const type = String(comp?.type || 'COMPONENT').trim();
        const { dirs, fileBase, full } = normalizePath(comp?.file || comp?.file_path);
        const fullLow = full.toLowerCase();
        const nameLow = name.toLowerCase();

        let cur = root;
        for (const seg of dirs) {
            let next = cur.children.get(seg);
            if (!next) {
                const subPath = cur.path ? `${cur.path}/${seg}` : seg;
                next = createRawNode(`node_${nextId++}`, seg, subPath);
                cur.children.set(seg, next);
            }
            cur = next;
        }

        const dedupKey = `${fileBase}::${name || 'Component'}::${type}`;
        const hsComp = nameLow ? hotspotByComp.get(nameLow) : undefined;
        const hsFile = fullLow ? hotspotByFile.get(fullLow) : undefined;
        const compLayer =
            normalizeLayer(comp?.layer) !== 'UNKNOWN'
                ? normalizeLayer(comp?.layer)
                : hsComp?.layer && hsComp.layer !== 'UNKNOWN'
                  ? hsComp.layer
                  : hsFile?.layer && hsFile.layer !== 'UNKNOWN'
                    ? hsFile.layer
                    : 'UNKNOWN';

        if (compLayer !== 'UNKNOWN') hasLayerData = true;

        const compComplexity = Math.max(
            Number(comp?.cyclomatic_complexity ?? comp?.complexity ?? 0),
            fullLow ? fileComplexityMap.get(fullLow) || 0 : 0
        );
        const compPagerank = Math.max(
            Number(comp?.pagerank || 0),
            hsComp?.pagerank || 0,
            hsFile?.pagerank || 0
        );
        const sarifComp = nameLow ? sarifByComp.get(nameLow) : undefined;
        const sarifFile = fullLow ? sarifByFile.get(fullLow) : undefined;
        const secFile = fullLow ? secretByFile.get(fullLow) : undefined;

        const fileStat = cur.fileStats.get(fileBase) || {
            complexity: 0,
            layerCounts: emptyLayerCounts(),
            sarifCount: 0,
            secretCount: 0,
            maxRiskScore: 0,
            maxSeverity: '',
        };

        if (!cur.componentKeys.has(dedupKey)) {
            cur.componentKeys.add(dedupKey);
            cur.directComponents += 1;
            cur.fileCounts.set(fileBase, (cur.fileCounts.get(fileBase) || 0) + 1);
            if (!cur.files.has(fileBase)) {
                cur.files.set(fileBase, []);
            }
            const names = cur.files.get(fileBase)!;
            if (name && names.length < 4 && !names.includes(name)) {
                names.push(name);
            }

            cur.directLayerCounts[compLayer] += 1;
            fileStat.layerCounts[compLayer] += 1;
            cur.directMaxPagerank = Math.max(cur.directMaxPagerank, compPagerank, sarifComp?.pagerank || 0);

            if (compComplexity > 0) {
                cur.directComplexitySum += compComplexity;
                cur.directComplexityCount += 1;
                cur.directMaxComplexity = Math.max(cur.directMaxComplexity, compComplexity);
                fileStat.complexity = Math.max(fileStat.complexity, compComplexity);
            }

            if (sarifComp && sarifComp.count > 0) {
                cur.directSarifCount += sarifComp.count;
                fileStat.sarifCount += sarifComp.count;
                cur.directMaxSeverity = higherSeverity(cur.directMaxSeverity, sarifComp.maxSeverity);
                fileStat.maxSeverity = higherSeverity(fileStat.maxSeverity, sarifComp.maxSeverity);
                hasRiskData = true;
            }

            const riskScore = Math.max(hsComp?.riskScore || 0, hsFile?.riskScore || 0);
            if (riskScore > 0) {
                cur.directMaxRiskScore = Math.max(cur.directMaxRiskScore, riskScore);
                fileStat.maxRiskScore = Math.max(fileStat.maxRiskScore, riskScore);
                hasRiskData = true;
            }

            // Count file-level SARIF & secret findings at most once per unique file
            if (fullLow && !seenFileOverlays.has(fullLow)) {
                seenFileOverlays.add(fullLow);
                if (!sarifComp && sarifFile && sarifFile.count > 0) {
                    cur.directSarifCount += sarifFile.count;
                    fileStat.sarifCount += sarifFile.count;
                    cur.directMaxSeverity = higherSeverity(cur.directMaxSeverity, sarifFile.maxSeverity);
                    fileStat.maxSeverity = higherSeverity(fileStat.maxSeverity, sarifFile.maxSeverity);
                    hasRiskData = true;
                }
                if (secFile && secFile.count > 0) {
                    cur.directSecretCount += secFile.count;
                    fileStat.secretCount += secFile.count;
                    cur.directMaxSeverity = higherSeverity(cur.directMaxSeverity, secFile.maxSeverity);
                    fileStat.maxSeverity = higherSeverity(fileStat.maxSeverity, secFile.maxSeverity);
                    hasRiskData = true;
                }
            }

            cur.fileStats.set(fileBase, fileStat);
        }

        if (name && !rawCompLocations.has(name)) {
            rawCompLocations.set(name, cur.path);
        }
        const deps = Array.isArray(comp?.dependencies) ? comp.dependencies : [];
        if (deps.length > 0) {
            if (!rawDepsByDir.has(cur.path)) rawDepsByDir.set(cur.path, []);
            const arr = rawDepsByDir.get(cur.path)!;
            for (const dep of deps) {
                const depStr = String(dep || '').trim();
                if (depStr) arr.push(depStr);
            }
        }
    }

    compressSingleChildFolders(root, true);
    const statsMap = new Map<RawNode, AggregatedStats>();
    recomputeStats(root, statsMap);

    const nodes: Record<string, ArchTreeNode> = {};
    const pathToNodeId = new Map<string, string>();

    function collectPaths(node: RawNode, assignedId: string): void {
        pathToNodeId.set(node.path, assignedId);
        for (const child of node.children.values()) {
            collectPaths(child, child.id);
        }
    }
    collectPaths(root, 'root');

    function resolveBucketForPath(targetDirPath: string, childPaths: Set<string>): string | null {
        if (!targetDirPath) return null;
        for (const cp of childPaths) {
            if (targetDirPath === cp || targetDirPath.startsWith(`${cp}/`)) {
                return pathToNodeId.get(cp) || null;
            }
        }
        return null;
    }

    function finalize(node: RawNode, parentId: string | null): void {
        const sortedChildren = Array.from(node.children.values()).sort(
            (a, b) => b.totalComponents - a.totalComponents || a.segment.localeCompare(b.segment)
        );
        const childPaths = new Set(sortedChildren.map((c) => c.path));

        const topFiles: ArchFileSummary[] = Array.from(node.files.entries())
            .map(([file, samples]) => {
                const st = node.fileStats.get(file);
                return {
                    file,
                    count: node.fileCounts.get(file) || samples.length,
                    samples,
                    complexity: st ? st.complexity : 0,
                    dominantLayer: st ? pickDominantLayer(st.layerCounts) : 'UNKNOWN',
                    sarifCount: st ? st.sarifCount : 0,
                    secretCount: st ? st.secretCount : 0,
                    maxRiskScore: st ? Number(st.maxRiskScore.toFixed(1)) : 0,
                    maxSeverity: st ? st.maxSeverity : '',
                };
            })
            .sort((a, b) => b.count - a.count || a.file.localeCompare(b.file))
            .slice(0, 12);

        const depCounts = new Map<string, number>();
        for (const [srcDir, depNames] of rawDepsByDir.entries()) {
            const fromBucket = resolveBucketForPath(srcDir, childPaths);
            if (!fromBucket) continue;
            for (const depName of depNames) {
                const targetDir = rawCompLocations.get(depName);
                if (!targetDir) continue;
                const toBucket = resolveBucketForPath(targetDir, childPaths);
                if (toBucket && toBucket !== fromBucket) {
                    const edgeKey = `${fromBucket}::${toBucket}`;
                    depCounts.set(edgeKey, (depCounts.get(edgeKey) || 0) + 1);
                }
            }
        }

        const internalDeps: ArchDepEdge[] = Array.from(depCounts.entries())
            .map(([key, weight]) => {
                const [fromId, toId] = key.split('::');
                return { fromId, toId, weight };
            })
            .sort((a, b) => b.weight - a.weight)
            .slice(0, 10);

        const st = statsMap.get(node)!;
        const avgComplexity =
            st.complexityCount > 0 ? Number((st.complexitySum / st.complexityCount).toFixed(1)) : 0;

        nodes[node.id] = {
            id: node.id,
            parentId,
            path: node.path,
            label: node.segment,
            totalComponents: node.totalComponents,
            directComponents: node.directComponents,
            totalFiles: node.files.size,
            children: sortedChildren.map((c) => c.id),
            topFiles,
            internalDeps,
            maxComplexity: Math.round(st.maxComplexity),
            avgComplexity,
            complexitySampleCount: st.complexityCount,
            dominantLayer: pickDominantLayer(st.layerCounts),
            layerCounts: st.layerCounts,
            sarifCount: st.sarifCount,
            secretCount: st.secretCount,
            maxRiskScore: Number(st.maxRiskScore.toFixed(1)),
            maxSeverity: st.maxSeverity,
            maxPagerank: Number(st.maxPagerank.toFixed(4)),
        };

        for (const child of sortedChildren) {
            finalize(child, node.id);
        }
    }

    finalize(root, null);

    return {
        repoLabel,
        hasTree: Object.keys(nodes).length > 1 || root.totalFiles > 0,
        rootId: 'root',
        hasLayerData,
        hasRiskData,
        nodes,
    };
}

/** Return ancestor breadcrumb chain from root down to `nodeId`. */
export function buildBreadcrumbs(
    payload: ArchTreePayload,
    nodeId: string
): Array<{ id: string; label: string }> {
    const chain: Array<{ id: string; label: string }> = [];
    let cur: ArchTreeNode | undefined = payload.nodes[nodeId] || payload.nodes[payload.rootId];
    const seen = new Set<string>();
    while (cur && !seen.has(cur.id)) {
        seen.add(cur.id);
        chain.push({ id: cur.id, label: cur.label });
        cur = cur.parentId ? payload.nodes[cur.parentId] : undefined;
    }
    return chain.reverse();
}

function getOverlayClassDefs(mode: ArchOverlayMode, isDark: boolean): string[] {
    if (mode === 'layer') {
        if (isDark) {
            return [
                '  classDef layerDomain fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff,font-weight:600',
                '  classDef layerApp fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#c8f7d2,font-weight:600',
                '  classDef layerInfra fill:#4e3400,stroke:#f6be6b,stroke-width:1.5px,color:#ffdfad,font-weight:600',
                '  classDef layerUnknown fill:#212428,stroke:#8d9199,stroke-width:1px,color:#c3c6cf',
            ];
        }
        return [
            '  classDef layerDomain fill:#d3e4ff,stroke:#004882,stroke-width:2px,color:#001d36,font-weight:600',
            '  classDef layerApp fill:#dcfce7,stroke:#15803d,stroke-width:1.5px,color:#14532d,font-weight:600',
            '  classDef layerInfra fill:#fef3c7,stroke:#b45309,stroke-width:1.5px,color:#78350f,font-weight:600',
            '  classDef layerUnknown fill:#f1f5f9,stroke:#64748b,stroke-width:1px,color:#334155',
        ];
    }

    if (mode === 'risk') {
        if (isDark) {
            return [
                '  classDef riskCrit fill:#93000a,stroke:#ffb4ab,stroke-width:2px,color:#ffdad6,font-weight:600',
                '  classDef riskHigh fill:#5c2800,stroke:#ffb683,stroke-width:1.5px,color:#ffdcc2,font-weight:600',
                '  classDef riskLow fill:#4a3f00,stroke:#e6cf5c,stroke-width:1.5px,color:#fff1a8',
                '  classDef riskClear fill:#0f3822,stroke:#8bd99b,stroke-width:1px,color:#c8f7d2',
            ];
        }
        return [
            '  classDef riskCrit fill:#fee2e2,stroke:#b91c1c,stroke-width:2px,color:#7f1d1d,font-weight:600',
            '  classDef riskHigh fill:#ffedd5,stroke:#c2410c,stroke-width:1.5px,color:#7c2d12,font-weight:600',
            '  classDef riskLow fill:#fef9c3,stroke:#a16207,stroke-width:1.5px,color:#713f12',
            '  classDef riskClear fill:#dcfce7,stroke:#15803d,stroke-width:1px,color:#14532d',
        ];
    }

    if (isDark) {
        return [
            '  classDef compCrit fill:#93000a,stroke:#ffb4ab,stroke-width:2px,color:#ffdad6,font-weight:600',
            '  classDef compHigh fill:#5c2800,stroke:#f6be6b,stroke-width:1.5px,color:#ffdfad,font-weight:600',
            '  classDef compMod fill:#1b3652,stroke:#a3c9ff,stroke-width:1.5px,color:#d3e4ff',
            '  classDef compLow fill:#0f3822,stroke:#8bd99b,stroke-width:1px,color:#c8f7d2',
        ];
    }
    return [
        '  classDef compCrit fill:#fee2e2,stroke:#b91c1c,stroke-width:2px,color:#7f1d1d,font-weight:600',
        '  classDef compHigh fill:#fef3c7,stroke:#b45309,stroke-width:1.5px,color:#78350f,font-weight:600',
        '  classDef compMod fill:#dbeafe,stroke:#1d4ed8,stroke-width:1.5px,color:#1e3a8a',
        '  classDef compLow fill:#dcfce7,stroke:#15803d,stroke-width:1px,color:#14532d',
    ];
}

function classifyNodeOverlay(
    mode: ArchOverlayMode,
    input: {
        maxComplexity?: number;
        dominantLayer?: ArchLayer;
        sarifCount?: number;
        secretCount?: number;
        maxRiskScore?: number;
        maxSeverity?: string;
    }
): { cls: string; tag: string } {
    if (mode === 'layer') {
        const layer = input.dominantLayer || 'UNKNOWN';
        if (layer === 'DOMAIN') return { cls: 'layerDomain', tag: 'DOMAIN' };
        if (layer === 'APPLICATION') return { cls: 'layerApp', tag: 'APP' };
        if (layer === 'INFRASTRUCTURE') return { cls: 'layerInfra', tag: 'INFRA' };
        return { cls: 'layerUnknown', tag: 'UNCLASSIFIED' };
    }

    if (mode === 'risk') {
        const sarif = Number(input.sarifCount || 0);
        const sec = Number(input.secretCount || 0);
        const risk = Number(input.maxRiskScore || 0);
        const sev = String(input.maxSeverity || '').toUpperCase();
        const parts: string[] = [];
        if (sarif > 0) parts.push(`SARIF:${sarif}`);
        if (sec > 0) parts.push(`SEC:${sec}`);
        if (risk > 0) parts.push(`Risk:${Math.round(risk)}`);
        const tag = parts.length > 0 ? parts.join(' · ') : 'Clear';

        if (sev === 'CRITICAL' || risk >= 70 || sarif + sec >= 3) {
            return { cls: 'riskCrit', tag };
        }
        if (sev === 'HIGH' || risk >= 40 || sarif > 0 || sec > 0) {
            return { cls: 'riskHigh', tag };
        }
        if (sev === 'MEDIUM' || risk >= 15) {
            return { cls: 'riskLow', tag };
        }
        return { cls: 'riskClear', tag };
    }

    const cc = Math.round(Number(input.maxComplexity || 0));
    if (cc >= 40) return { cls: 'compCrit', tag: `CC ${cc}` };
    if (cc >= 20) return { cls: 'compHigh', tag: `CC ${cc}` };
    if (cc >= 8) return { cls: 'compMod', tag: `CC ${cc}` };
    return { cls: 'compLow', tag: cc > 0 ? `CC ${cc}` : '' };
}

/** Generate a bounded, strictly top-down (`flowchart TD`) Mermaid DAG for a tree node. */
export function buildArchTreeGraph(
    payload: ArchTreePayload,
    activeNodeId: string,
    overlayMode: ArchOverlayMode = 'complexity'
): string {
    const current = payload.nodes[activeNodeId] || payload.nodes[payload.rootId];
    const cleanRepoLabel = String(payload.repoLabel || 'Repository').replace(/[\r\n]+/g, ' ').trim();
    const modeLabel =
        overlayMode === 'layer'
            ? 'Architectural Layer'
            : overlayMode === 'risk'
              ? 'SARIF & Risk Overlay'
              : 'Complexity';
    const isDark =
        typeof document !== 'undefined'
            ? document.documentElement.getAttribute('data-theme') !== 'light'
            : true;

    if (!current || !payload.hasTree) {
        return `flowchart TD\n  %% title: ${cleanRepoLabel} — Module Architecture Tree\n  empty["No Architectural Components Detected"]`;
    }

    const cleanScope = String(current.path || current.label || '').replace(/[\r\n]+/g, ' ').trim();
    const diagramTitle =
        current.id === payload.rootId
            ? `${cleanRepoLabel} — Module Architecture Tree (${modeLabel})`
            : `${cleanRepoLabel} — ${cleanScope} (${modeLabel})`;

    const lines: string[] = [
        'flowchart TD',
        `  %% title: ${diagramTitle}`,
        ...getMermaidClassDefs(isDark),
        ...getOverlayClassDefs(overlayMode, isDark),
    ];
    const focusLabel =
        current.id === payload.rootId
            ? `${current.label} (${current.totalComponents} components)`
            : `${current.path || current.label} (${current.totalComponents} components)`;
    lines.push(`  curr(["${safeLabel(focusLabel)}"]):::atlasRoot`);

    const childIds = current.children;
    const visibleChildIds = childIds.slice(0, MAX_SVG_CHILD_BRANCHES);
    const renderedNodeMap = new Map<string, string>();

    visibleChildIds.forEach((cid) => {
        const child = payload.nodes[cid];
        if (!child) return;
        const mermaidId = `child_${safeId(child.id)}`;
        renderedNodeMap.set(child.id, mermaidId);
        const subSuffix =
            child.children.length > 0
                ? `${child.totalComponents} comps · ${child.children.length} dirs`
                : `${child.totalComponents} comps · ${child.totalFiles} files`;
        const ov = classifyNodeOverlay(overlayMode, child);
        const ovSuffix = ov.tag ? ` · ${ov.tag}` : '';
        lines.push(
            `  ${mermaidId}["${safeLabel(child.label)} (${subSuffix}${safeLabel(ovSuffix)})"]:::${ov.cls}`
        );
        lines.push(`  curr --> ${mermaidId}`);
    });

    if (childIds.length > visibleChildIds.length) {
        const hiddenCount = childIds.length - visibleChildIds.length;
        lines.push(`  more_dirs["+${hiddenCount} more modules (use selector above)"]:::atlasMore`);
        lines.push(`  curr --> more_dirs`);
    }

    if (visibleChildIds.length === 1 && current.topFiles.length === 0) {
        const onlyChild = payload.nodes[visibleChildIds[0]];
        const onlyChildMermaidId = renderedNodeMap.get(onlyChild?.id || '');
        if (onlyChild && onlyChildMermaidId && onlyChild.children.length > 0) {
            const grandSlice = onlyChild.children.slice(0, MAX_SVG_CHILD_BRANCHES);
            grandSlice.forEach((gid) => {
                const grand = payload.nodes[gid];
                if (!grand) return;
                const grandMermaidId = `child_${safeId(grand.id)}`;
                renderedNodeMap.set(grand.id, grandMermaidId);
                const ov = classifyNodeOverlay(overlayMode, grand);
                const ovSuffix = ov.tag ? ` · ${ov.tag}` : '';
                lines.push(
                    `  ${grandMermaidId}["${safeLabel(grand.label)} (${grand.totalComponents}${safeLabel(ovSuffix)})"]:::${ov.cls}`
                );
                lines.push(`  ${onlyChildMermaidId} --> ${grandMermaidId}`);
            });
            if (onlyChild.children.length > grandSlice.length) {
                lines.push(
                    `  more_grand["+${onlyChild.children.length - grandSlice.length} more in ${safeLabel(onlyChild.label)}"]:::atlasMore`
                );
                lines.push(`  ${onlyChildMermaidId} --> more_grand`);
            }
        }
    }

    if (visibleChildIds.length > 0 && current.topFiles.length > 0) {
        const sampleFile = current.topFiles[0]?.file || 'files';
        lines.push(
            `  direct_files("${current.totalFiles} direct file(s), e.g. ${safeLabel(sampleFile)}"):::atlasJob`
        );
        lines.push(`  curr --> direct_files`);
    } else {
        const filesSlice = current.topFiles.slice(0, MAX_SVG_FILE_NODES);
        filesSlice.forEach((f, idx) => {
            const fid = `file_${idx}`;
            const sampleText = f.samples.length > 0 ? `: ${f.samples.slice(0, 2).join(', ')}` : '';
            const ov = classifyNodeOverlay(overlayMode, {
                maxComplexity: f.complexity,
                dominantLayer: f.dominantLayer,
                sarifCount: f.sarifCount,
                secretCount: f.secretCount,
                maxRiskScore: f.maxRiskScore,
                maxSeverity: f.maxSeverity,
            });
            const ovSuffix = ov.tag ? ` · ${ov.tag}` : '';
            lines.push(
                `  ${fid}("${safeLabel(f.file)}${safeLabel(sampleText)}${safeLabel(ovSuffix)}"):::${ov.cls}`
            );
            lines.push(`  curr --> ${fid}`);
        });
        if (current.totalFiles > filesSlice.length) {
            lines.push(`  more_files("+${current.totalFiles - filesSlice.length} more files"):::atlasMore`);
            lines.push(`  curr --> more_files`);
        }
    }

    for (const dep of current.internalDeps) {
        const fromMid = renderedNodeMap.get(dep.fromId);
        const toMid = renderedNodeMap.get(dep.toId);
        if (fromMid && toMid) {
            lines.push(`  ${fromMid} -. "${dep.weight} refs" .-> ${toMid}`);
        }
    }

    return lines.join('\n');
}

export interface CodeToCloudEdgeInput {
    source?: string;
    source_component?: string;
    source_type?: string;
    target?: string;
    target_resource?: string;
    repo_scoped_target?: string;
    target_type?: string;
    relationship?: string;
    edge_type?: string;
    workflow_name?: string;
    job_name?: string;
}

/** Generate a bounded `flowchart TD` Mermaid diagram for repository Code-to-Cloud edges. */
export function buildCodeToCloudGraph(repoLabel: string, edges: CodeToCloudEdgeInput[]): string {
    const cleanRepo = String(repoLabel || 'Repository').replace(/[\r\n]+/g, ' ').trim();
    const isDark =
        typeof document !== 'undefined'
            ? document.documentElement.getAttribute('data-theme') !== 'light'
            : true;
    const lines: string[] = [
        'flowchart TD',
        `  %% title: ${cleanRepo} — Code-to-Cloud Traceability`,
        ...getMermaidClassDefs(isDark),
    ];

    if (!Array.isArray(edges) || edges.length === 0) {
        lines.push('  c2c_empty["No Code-to-Cloud Edges Detected"]:::atlasMore');
        return lines.join('\n');
    }

    const slice = edges.slice(0, MAX_C2C_EDGES);
    const declaredNodes = new Set<string>();
    const declaredEdges = new Set<string>();

    for (const edge of slice) {
        const srcRaw =
            edge.source_component ||
            edge.source ||
            (edge.workflow_name
                ? `${edge.workflow_name}${edge.job_name ? `#${edge.job_name}` : ''}`
                : 'source');
        const dstRaw = edge.repo_scoped_target || edge.target_resource || edge.target || 'target';
        const relRaw = edge.relationship || edge.edge_type || 'LINKS_TO';
        const srcType = String(edge.source_type || 'component').toLowerCase();
        const dstType = String(edge.target_type || 'resource').toLowerCase();

        const srcId = `src_${safeId(srcRaw)}`;
        const dstId = `dst_${safeId(dstRaw)}`;

        if (!declaredNodes.has(srcId)) {
            declaredNodes.add(srcId);
            const srcCls = srcType.includes('ci') || srcType.includes('job') ? 'atlasWorkflow' : 'atlasCategory';
            lines.push(`  ${srcId}["${safeLabel(srcRaw)} (${safeLabel(srcType)})"]:::${srcCls}`);
        }
        if (!declaredNodes.has(dstId)) {
            declaredNodes.add(dstId);
            const dstCls =
                dstType.includes('env') || dstType.includes('deploy') || dstType.includes('cloud')
                    ? 'atlasTarget'
                    : 'atlasJob';
            lines.push(`  ${dstId}(["${safeLabel(dstRaw)} (${safeLabel(dstType)})"]):::${dstCls}`);
        }

        const edgeKey = `${srcId}|${relRaw}|${dstId}`;
        if (!declaredEdges.has(edgeKey)) {
            declaredEdges.add(edgeKey);
            lines.push(`  ${srcId} -->|"${safeLabel(relRaw)}"| ${dstId}`);
        }
    }

    if (edges.length > slice.length) {
        lines.push(`  c2c_more["+${edges.length - slice.length} more edge(s) omitted for readability"]:::atlasMore`);
    }

    return lines.join('\n');
}
