import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

function normalizeSlug(segment) {
  return String(segment || '')
    .trim()
    .toLowerCase()
    .replace(/^\.+/, '');
}

function testSlugAndBasePathFormatting() {
  assert.equal(normalizeSlug('.NET'), 'net');
  assert.equal(normalizeSlug('fastapi'), 'fastapi');
  assert.equal(normalizeSlug('Azure-Samples'), 'azure-samples');

  const withBase = (baseUrl, p) => {
    const cleanBase = (baseUrl || '/').replace(/\/$/, '');
    return `${cleanBase}${p.startsWith('/') ? p : '/' + p}`;
  };

  assert.equal(withBase('/', '/orgs/'), '/orgs/');
  assert.equal(withBase('/atruss-code-atlas/', '/orgs/'), '/atruss-code-atlas/orgs/');
  assert.equal(
    withBase('/atruss-code-atlas', '/reports/fastapi/fastapi/'),
    '/atruss-code-atlas/reports/fastapi/fastapi/'
  );
}

function testM3ComponentsAndTokensPresent() {
  const themePath = path.resolve(process.cwd(), 'src/styles/material-theme.css');
  assert.ok(fs.existsSync(themePath), 'material-theme.css must exist');
  const css = fs.readFileSync(themePath, 'utf8');
  assert.ok(css.includes('--md-sys-color-primary'), 'Dark/Light M3 primary token missing');
  assert.ok(css.includes(":root[data-theme='light']"), 'Light theme override missing');

  const gridPath = path.resolve(process.cwd(), 'src/components/RepoGrid.astro');
  const gridSrc = fs.readFileSync(gridPath, 'utf8');
  assert.ok(gridSrc.includes('data-filter-chip'), 'M3 filter chips missing from RepoGrid.astro');
  assert.ok(gridSrc.includes('tier_1'), 'Tier 1 filter chip missing from RepoGrid.astro');
}

function testUiLayoutAndDiagramTraversalContracts() {
  const summarySrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/AtlasSummary.astro'),
    'utf8'
  );
  assert.ok(
    !summarySrc.includes('Material Design 3 Architecture Observatory'),
    'Deprecated observatory label must be removed from AtlasSummary.astro'
  );

  const astroConfigSrc = fs.readFileSync(path.resolve(process.cwd(), 'astro.config.mjs'), 'utf8');
  assert.ok(
    astroConfigSrc.includes('tableOfContents: false'),
    'Right-side TOC pane must be disabled via tableOfContents: false'
  );

  const cssSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/styles/material-theme.css'),
    'utf8'
  );
  assert.ok(
    cssSrc.includes('--sl-content-width: 68rem'),
    'Expanded Starlight content width token required to prevent /orgs/ table cutoff'
  );

  const pipelineSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/PipelineView.astro'),
    'utf8'
  );
  assert.ok(pipelineSrc.includes('flowchart TD'), 'PipelineView must render top-down (TD) DAGs');
  assert.ok(
    pipelineSrc.includes("closest('[hidden]')"),
    'PipelineView must defer Mermaid rendering while panel is hidden'
  );
  assert.ok(
    pipelineSrc.includes('atruss:tab-activated'),
    'PipelineView must listen for tab activation to render safely'
  );

  const archSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/ArchitectureView.astro'),
    'utf8'
  );
  assert.ok(
    archSrc.includes('data-arch-root'),
    'ArchitectureView must mount interactive top-level module tree navigator'
  );
  assert.ok(
    archSrc.includes('repairVisibleMermaidBlocks'),
    'ArchitectureView must re-render hidden-tab Markdown Mermaid blocks once visible'
  );
  assert.ok(
    archSrc.includes('data-export-format="svg"'),
    'ArchitectureView must expose SVG export button'
  );
  assert.ok(
    archSrc.includes('data-export-format="png"'),
    'ArchitectureView must expose PNG export button'
  );
}

function testHorizon2UiComponentsAndContracts() {
  const mermaidSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/lib/mermaid-client.ts'),
    'utf8'
  );
  assert.ok(mermaidSrc.includes('downloadSvgFromElement'), 'mermaid-client.ts must export SVG downloader');
  assert.ok(mermaidSrc.includes('exportSvgToPng'), 'mermaid-client.ts must export PNG exporter');
  assert.ok(mermaidSrc.includes('htmlLabels'), 'mermaid-client.ts must handle htmlLabels fallback for foreignObject');

  const tabsSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/RepoTabs.astro'),
    'utf8'
  );
  assert.ok(tabsSrc.includes('data-m3-tab="scorecard"'), 'RepoTabs.astro must expose 4th scorecard tab');
  assert.ok(tabsSrc.includes('slot name="scorecard"'), 'RepoTabs.astro must render scorecard slot');
  assert.ok(tabsSrc.includes('data-m3-print="true"'), 'RepoTabs.astro must expose Print / Save PDF button');

  const scorecardPath = path.resolve(process.cwd(), 'src/components/ScorecardHeatmap.astro');
  assert.ok(fs.existsSync(scorecardPath), 'ScorecardHeatmap.astro must exist');
  const scorecardSrc = fs.readFileSync(scorecardPath, 'utf8');
  assert.ok(scorecardSrc.includes('m3-scorecard-hero'), 'ScorecardHeatmap must render scorecard hero');
  assert.ok(scorecardSrc.includes('m3-heatmap-grid'), 'ScorecardHeatmap must render complexity heatmap');

  const crossTopoPath = path.resolve(process.cwd(), 'src/components/CrossRepoTopology.astro');
  assert.ok(fs.existsSync(crossTopoPath), 'CrossRepoTopology.astro must exist');
  const crossTopoSrc = fs.readFileSync(crossTopoPath, 'utf8');
  assert.ok(crossTopoSrc.includes('flowchart TD'), 'CrossRepoTopology must use flowchart TD');

  const leaderboardSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/LeaderboardView.astro'),
    'utf8'
  );
  assert.ok(leaderboardSrc.includes('CrossRepoTopology'), 'LeaderboardView must mount CrossRepoTopology');

  const cssSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/styles/material-theme.css'),
    'utf8'
  );
  assert.ok(cssSrc.includes('@media print'), 'material-theme.css must define @media print rules');
  assert.ok(cssSrc.includes('.m3-tab-panel[hidden]'), '@media print must reveal hidden tab panels');

  const stubGenSrc = fs.readFileSync(
    path.resolve(process.cwd(), '../scripts/generate-report-stubs.py'),
    'utf8'
  );
  assert.ok(stubGenSrc.length > 0, 'generate-report-stubs.py must exist');
}

function testMermaidWatermarkAndTitleContracts() {
  const metadataSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/lib/diagram-metadata.ts'),
    'utf8'
  );
  assert.ok(
    metadataSrc.includes('Shashi Kumar · kumarshaz.github.io'),
    'diagram-metadata.ts must define the canonical copyright watermark text'
  );
  assert.ok(
    metadataSrc.includes('applyCopyrightWatermarkToSvg'),
    'diagram-metadata.ts must export applyCopyrightWatermarkToSvg'
  );
  assert.ok(
    metadataSrc.includes('data-copyright-watermark'),
    'diagram-metadata.ts must tag injected watermark groups with data-copyright-watermark'
  );
  assert.ok(
    metadataSrc.includes('data-base-viewbox'),
    'diagram-metadata.ts must preserve data-base-viewbox for idempotent re-watermarking'
  );
  assert.ok(
    metadataSrc.includes('data-export-bg'),
    'diagram-metadata.ts must embed data-export-bg for standalone exports'
  );
  assert.ok(
    metadataSrc.includes('resolveDiagramTitle'),
    'diagram-metadata.ts must export resolveDiagramTitle'
  );
  assert.ok(
    metadataSrc.includes('buildDiagramFilename'),
    'diagram-metadata.ts must export buildDiagramFilename'
  );

  const mermaidSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/lib/mermaid-client.ts'),
    'utf8'
  );
  assert.ok(
    mermaidSrc.includes('finalizeRenderedMermaidSvg'),
    'mermaid-client.ts must apply live copyright watermarks via finalizeRenderedMermaidSvg'
  );
  assert.ok(
    mermaidSrc.includes('enhanceMarkdownMermaidBlocks'),
    'mermaid-client.ts must wrap static Markdown Mermaid blocks in descriptive blueprint figures'
  );
  assert.ok(
    mermaidSrc.includes('bindDiagramExpand'),
    'mermaid-client.ts must bind fullscreen lightbox expansion controls'
  );
  assert.ok(
    mermaidSrc.includes('mermaid-blueprint-title'),
    'mermaid-client.ts must render plain descriptive .mermaid-blueprint-title headers'
  );
  assert.ok(
    mermaidSrc.includes('includeBackground: true'),
    'mermaid-client.ts must embed active theme surface background in standalone SVG/PNG exports'
  );

  const archSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/ArchitectureView.astro'),
    'utf8'
  );
  assert.ok(
    archSrc.includes('finalizeRenderedMermaidSvg') && archSrc.includes('syncDiagramCardTitle'),
    'ArchitectureView.astro must sync descriptive titles and live watermarks'
  );
  assert.ok(
    archSrc.includes('data-expand-toggle="true"'),
    'ArchitectureView.astro must expose fullscreen lightbox toggle'
  );
  assert.ok(
    !archSrc.includes('Download Report Diagram SVG'),
    'ArchitectureView.astro must not mount a redundant report-level diagram exporter above multi-diagram Markdown reports'
  );

  const pipelineSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/PipelineView.astro'),
    'utf8'
  );
  assert.ok(
    pipelineSrc.includes('%% title:') &&
      pipelineSrc.includes('finalizeRenderedMermaidSvg') &&
      pipelineSrc.includes('syncDiagramCardTitle'),
    'PipelineView.astro must emit %% title directives, sync titles, and watermark SVGs'
  );
  assert.ok(
    pipelineSrc.includes('data-expand-toggle="true"'),
    'PipelineView.astro must expose fullscreen lightbox toggle'
  );

  const crossTopoSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/CrossRepoTopology.astro'),
    'utf8'
  );
  assert.ok(
    crossTopoSrc.includes('%% title:') &&
      crossTopoSrc.includes('finalizeRenderedMermaidSvg') &&
      crossTopoSrc.includes('MutationObserver'),
    'CrossRepoTopology.astro must emit %% title, watermark SVGs, and re-render on theme toggle'
  );

  const cssSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/styles/material-theme.css'),
    'utf8'
  );
  assert.ok(
    cssSrc.includes('.mermaid-blueprint-title') &&
      cssSrc.includes('.mermaid-lightbox-backdrop') &&
      cssSrc.includes('.m3-mermaid-host'),
    'material-theme.css must define Mermaid blueprint title, lightbox, and managed host rules'
  );
}

function testRefreshCadenceIdentifiersAndFilters() {
  const cadenceLibSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/lib/refresh-cadence.ts'),
    'utf8'
  );
  assert.ok(
    cadenceLibSrc.includes('loadDailyRepoKeys') && cadenceLibSrc.includes('formatScanDate'),
    'refresh-cadence.ts must export loadDailyRepoKeys and formatScanDate'
  );

  const dailyManifest = JSON.parse(
    fs.readFileSync(path.resolve(process.cwd(), '../manifests/daily-repos.json'), 'utf8')
  );
  assert.equal(dailyManifest.repositories.length, 13, 'Expected 13 curated daily repos');

  const cardSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/RepoCard.astro'),
    'utf8'
  );
  assert.ok(cardSrc.includes('is-daily-refresh'), 'RepoCard.astro must apply is-daily-refresh style');
  assert.ok(cardSrc.includes('* Daily'), 'RepoCard.astro must render * Daily identifier');
  assert.ok(cardSrc.includes('data-refresh={refreshCadence}'), 'RepoCard.astro must expose data-refresh');
  assert.ok(cardSrc.includes('m3-daily-asterisk'), 'RepoCard.astro must render title asterisk marker');

  const gridSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/RepoGrid.astro'),
    'utf8'
  );
  assert.ok(gridSrc.includes('daily_refresh'), 'RepoGrid.astro must expose Daily Refresh filter chip');
  assert.ok(gridSrc.includes('weekly_refresh'), 'RepoGrid.astro must expose Weekly Catalog filter chip');
  assert.ok(gridSrc.includes('m3-cadence-legend'), 'RepoGrid.astro must render cadence legend key');

  const tabsSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/RepoTabs.astro'),
    'utf8'
  );
  assert.ok(tabsSrc.includes('* Daily Refresh'), 'RepoTabs.astro must display * Daily Refresh badge');

  const tableSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/DiscoveryTable.astro'),
    'utf8'
  );
  assert.ok(tableSrc.includes('Refresh Schedule'), 'DiscoveryTable.astro must include Refresh Schedule row');

  const orgTableSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/OrgComparisonTable.astro'),
    'utf8'
  );
  assert.ok(
    orgTableSrc.includes('primaryIsDaily') && orgTableSrc.includes('m3-org-daily-link'),
    'OrgComparisonTable.astro must guard primary * Daily badge with primaryIsDaily and link non-primary daily repos directly'
  );

  const cssSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/styles/material-theme.css'),
    'utf8'
  );
  assert.ok(
    cssSrc.includes('.m3-repo-card.is-daily-refresh') && cssSrc.includes('.m3-cadence-badge.is-daily'),
    'material-theme.css must style daily refresh cards and badges'
  );
}

function testSpec011WaveBContracts() {
  const exportsCachePath = path.resolve(process.cwd(), 'src/lib/exports-cache.ts');
  assert.ok(fs.existsSync(exportsCachePath), 'exports-cache.ts must exist');
  const exportsCacheSrc = fs.readFileSync(exportsCachePath, 'utf8');
  for (const fn of [
    'loadCatalogHistorySnapshots',
    'loadCatalogIndex',
    'lookupCatalogRepo',
    'loadRepoAnalysisJson',
  ]) {
    assert.ok(exportsCacheSrc.includes(fn), `exports-cache.ts must export ${fn}`);
  }

  const archSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/ArchitectureView.astro'),
    'utf8'
  );
  assert.ok(
    archSrc.includes('scorecard?.overall_grade') && !archSrc.includes('scorecard?.grade'),
    'ArchitectureView.astro must use scorecard.overall_grade instead of dead scorecard.grade'
  );
  assert.ok(
    archSrc.includes('data-arch-overlay-mode'),
    'ArchitectureView.astro must expose component tree coloring/overlay toggle'
  );
  assert.ok(
    archSrc.includes('architecture_styles'),
    'ArchitectureView.astro must render inferred architecture_styles badges'
  );
  assert.ok(
    archSrc.includes('data-contracts-root'),
    'ArchitectureView.astro must render API & Data Contracts section'
  );
  assert.ok(
    archSrc.includes('data-c2c-root'),
    'ArchitectureView.astro must render interactive Code-to-Cloud Mermaid card'
  );

  const scorecardSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/ScorecardHeatmap.astro'),
    'utf8'
  );
  assert.ok(
    scorecardSrc.includes('loadCatalogHistorySnapshots') &&
      scorecardSrc.includes('../lib/exports-cache') &&
      !scorecardSrc.includes('fs.readFileSync'),
    'ScorecardHeatmap.astro must use memoized exports-cache instead of direct readFileSync'
  );
  assert.ok(
    scorecardSrc.includes('m3-radar-svg'),
    'ScorecardHeatmap.astro must render 6-axis inline SVG radar chart'
  );
  assert.ok(
    scorecardSrc.includes('m3-conf-badge'),
    'ScorecardHeatmap.astro must render per-dimension confidence badges'
  );
  assert.ok(
    scorecardSrc.includes('data-scope-filter="prod"') &&
      scorecardSrc.includes('data-scope-filter="nonprod"'),
    'ScorecardHeatmap.astro must provide Production vs Test/Docs secrets scope toggle'
  );
  assert.ok(
    scorecardSrc.includes('architectural_risk_hotspots') &&
      scorecardSrc.includes('agentic_findings') &&
      scorecardSrc.includes('external_security_overlay'),
    'ScorecardHeatmap.astro must render risk hotspots, agentic guardrails, and external SARIF overlay'
  );
  assert.ok(
    scorecardSrc.includes('data-paged-table') &&
      scorecardSrc.includes('data-page-prev') &&
      scorecardSrc.includes('data-page-next') &&
      !scorecardSrc.includes('vulnerabilities.slice(0, 40)'),
    'ScorecardHeatmap.astro must paginate full findings lists without silent .slice(0, 40) truncation'
  );

  const pipelineSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/PipelineView.astro'),
    'utf8'
  );
  assert.ok(
    pipelineSrc.includes('data-pipeline-cross-card'),
    'PipelineView.astro must render Cross-Workflow DAG card'
  );
  assert.ok(
    pipelineSrc.includes('Delivery Security') &&
      pipelineSrc.includes('Operational') &&
      pipelineSrc.includes('data-pipe-sev'),
    'PipelineView.astro must expose Category and Severity finding filters'
  );

  const tabsSrc = fs.readFileSync(
    path.resolve(process.cwd(), 'src/components/RepoTabs.astro'),
    'utf8'
  );
  assert.ok(
    tabsSrc.includes('PUBLIC_ATRUSS_EXPORTS_RAW_BASE') &&
      tabsSrc.includes('.cdx.json') &&
      tabsSrc.includes('.sarif.json') &&
      tabsSrc.includes('m3-artifact-download-bar'),
    'RepoTabs.astro must expose existence-checked Direct Artifact Download Bar'
  );

  const astroCfgSrc = fs.readFileSync(path.resolve(process.cwd(), 'astro.config.mjs'), 'utf8');
  assert.ok(
    astroCfgSrc.includes('/drift/'),
    'astro.config.mjs sidebar must include /drift/ route'
  );

  const driftViewPath = path.resolve(process.cwd(), 'src/components/DriftTimelineView.astro');
  assert.ok(fs.existsSync(driftViewPath), 'DriftTimelineView.astro must exist');
}

testSlugAndBasePathFormatting();
testM3ComponentsAndTokensPresent();
testUiLayoutAndDiagramTraversalContracts();
testHorizon2UiComponentsAndContracts();
testMermaidWatermarkAndTitleContracts();
testRefreshCadenceIdentifiersAndFilters();
testSpec011WaveBContracts();
console.log('AtlasSummary & Horizon 2 UI layout/diagram traversal checks passed.');
