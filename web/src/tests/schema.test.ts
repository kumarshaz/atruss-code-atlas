import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const REQUIRED_DISCOVERY_FIELDS = [
  'Organization',
  'RepositoryName',
  'PrimaryLanguage',
  'FrameworkType',
  'DocumentationPriority',
  'HasDockerfile',
  'HasPipeline',
  'HasKubernetes',
  'HasAPI',
  'TechnologyStack',
];

function testExportsLatestContracts() {
  const reposJsonPath = path.resolve(process.cwd(), '../exports/latest/repos/repositories.json');
  assert.ok(fs.existsSync(reposJsonPath), `Missing discovery manifest: ${reposJsonPath}`);

  const payload = JSON.parse(fs.readFileSync(reposJsonPath, 'utf8'));
  const items = Array.isArray(payload) ? payload : payload.items;
  assert.ok(Array.isArray(items) && items.length > 0, 'repositories.json must contain items');

  for (const [idx, item] of items.entries()) {
    for (const key of REQUIRED_DISCOVERY_FIELDS) {
      assert.ok(
        Object.prototype.hasOwnProperty.call(item, key),
        `repositories.json item[${idx}] missing ${key}`
      );
    }
  }

  const astroConfigPath = path.resolve(process.cwd(), 'astro.config.mjs');
  const astroCfg = fs.readFileSync(astroConfigPath, 'utf8');
  assert.ok(astroCfg.includes('ASTRO_BASE'), 'astro.config.mjs must read ASTRO_BASE');
  assert.ok(astroCfg.includes('ASTRO_SITE'), 'astro.config.mjs must read ASTRO_SITE');
  assert.ok(
    !astroCfg.includes('github.com/organization/atruss-code-atlas'),
    'astro.config.mjs must not use placeholder organization URL'
  );
  assert.ok(
    astroCfg.includes('https://atruss.shashinkumar.com'),
    'astro.config.mjs must default site to https://atruss.shashinkumar.com'
  );
  assert.ok(
    !astroCfg.includes("'/atruss-code-atlas'") && !astroCfg.includes('"/atruss-code-atlas"'),
    'astro.config.mjs must not hardcode /atruss-code-atlas base path'
  );
  assert.ok(
    astroCfg.includes("Head: './src/components/BaseHead.astro'"),
    'astro.config.mjs must wire Starlight Head component to ./src/components/BaseHead.astro'
  );

  const repoKeys = new Set(
    items.map((r) => `${String(r.Organization || '').trim()}/${String(r.RepositoryName || '').trim()}`.toLowerCase())
  );
  const dailyManifest = JSON.parse(
    fs.readFileSync(path.resolve(process.cwd(), '../manifests/daily-repos.json'), 'utf8')
  );
  assert.equal(dailyManifest.repositories.length, 13, 'daily-repos.json must track 13 curated repos');
  for (const entry of dailyManifest.repositories) {
    assert.ok(
      repoKeys.has(String(entry.full_name || '').trim().toLowerCase()),
      `Daily curated repo missing from exports/latest: ${entry.full_name}`
    );
  }

  const weeklyManifest = JSON.parse(
    fs.readFileSync(path.resolve(process.cwd(), '../manifests/weekly-repos.json'), 'utf8')
  );
  assert.equal(weeklyManifest.repositories.length, 320, 'weekly-repos.json must track 320 showcase repos');
  for (const entry of weeklyManifest.repositories) {
    assert.equal(entry.pinned_sha ?? null, null, `weekly-repos.json entry must omit pinned_sha: ${entry.full_name}`);
    assert.ok(
      repoKeys.has(String(entry.full_name || '').trim().toLowerCase()),
      `Weekly catalog repo missing from exports/latest: ${entry.full_name}`
    );
  }
}

function testSocialCardMetadataContracts() {
  const ogPngPath = path.resolve(process.cwd(), 'public/og-default.png');
  assert.ok(fs.existsSync(ogPngPath), 'public/og-default.png must exist');
  const ogBytes = fs.readFileSync(ogPngPath);
  assert.ok(
    ogBytes.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])),
    'public/og-default.png must have a valid PNG signature'
  );
  const width = ogBytes.readUInt32BE(16);
  const height = ogBytes.readUInt32BE(20);
  assert.equal(width, 1024, 'public/og-default.png width must be 1024');
  assert.equal(height, 571, 'public/og-default.png height must be 571');

  const baseHeadPath = path.resolve(process.cwd(), 'src/components/BaseHead.astro');
  assert.ok(fs.existsSync(baseHeadPath), 'src/components/BaseHead.astro must exist');
  const headSrc = fs.readFileSync(baseHeadPath, 'utf8');
  assert.ok(
    headSrc.includes('@astrojs/starlight/components/Head.astro'),
    'BaseHead.astro must delegate to Starlight Head.astro'
  );
  assert.ok(headSrc.includes('og-default.png'), 'BaseHead.astro must reference og-default.png');
  assert.ok(headSrc.includes('property="og:image"'), 'BaseHead.astro must emit og:image meta tag');
  assert.ok(headSrc.includes('name="twitter:image"'), 'BaseHead.astro must emit twitter:image meta tag');
}

function testHorizon2OptionalExportSchemas() {
  const latestDir = path.resolve(process.cwd(), '../exports/latest');

  const sbomDir = path.join(latestDir, 'sbom');
  if (fs.existsSync(sbomDir)) {
    const sbomFiles = fs.readdirSync(sbomDir).filter((f) => f.endsWith('.cdx.json'));
    for (const file of sbomFiles) {
      const sbom = JSON.parse(fs.readFileSync(path.join(sbomDir, file), 'utf8'));
      assert.equal(sbom.bomFormat, 'CycloneDX', `${file} must have bomFormat=CycloneDX`);
      assert.equal(sbom.specVersion, '1.6', `${file} must have specVersion=1.6`);
    }
  }

  const sarifDir = path.join(latestDir, 'sarif');
  if (fs.existsSync(sarifDir)) {
    const sarifFiles = fs.readdirSync(sarifDir).filter((f) => f.endsWith('.sarif.json'));
    for (const file of sarifFiles) {
      const sarif = JSON.parse(fs.readFileSync(path.join(sarifDir, file), 'utf8'));
      assert.equal(sarif.version, '2.1.0', `${file} must have SARIF version=2.1.0`);
      assert.ok(Array.isArray(sarif.runs), `${file} must contain runs array`);
    }
  }

  const historyPath = path.join(latestDir, 'catalog-history.json');
  if (fs.existsSync(historyPath)) {
    const history = JSON.parse(fs.readFileSync(historyPath, 'utf8'));
    assert.ok(Array.isArray(history.snapshots), 'catalog-history.json must contain snapshots array');
  }

  const llmsDir = path.join(latestDir, 'llms');
  if (fs.existsSync(llmsDir)) {
    const llmsTxt = path.join(llmsDir, 'llms.txt');
    const llmsFullTxt = path.join(llmsDir, 'llms-full.txt');
    if (fs.existsSync(llmsTxt)) {
      assert.ok(fs.readFileSync(llmsTxt, 'utf8').trim().length > 0, 'llms.txt must be non-empty');
    }
    if (fs.existsSync(llmsFullTxt)) {
      assert.ok(fs.readFileSync(llmsFullTxt, 'utf8').trim().length > 0, 'llms-full.txt must be non-empty');
    }
  }
}

function testCatalogIndexSchema() {
  const indexPath = path.resolve(process.cwd(), '../exports/latest/catalog-index.json');
  assert.ok(fs.existsSync(indexPath), `Missing catalog-index.json: ${indexPath}`);

  const index = JSON.parse(fs.readFileSync(indexPath, 'utf8'));
  assert.ok(typeof index.schema_version === 'string' && index.schema_version.length > 0, 'catalog-index.json must declare schema_version');
  assert.ok(typeof index.repo_count === 'number' && index.repo_count > 0, 'catalog-index.json must declare positive repo_count');
  assert.ok(index.summary && typeof index.summary === 'object', 'catalog-index.json must contain summary object');
  assert.ok(index.repositories && typeof index.repositories === 'object', 'catalog-index.json must contain repositories map');

  const keys = Object.keys(index.repositories);
  assert.equal(keys.length, index.repo_count, 'catalog-index.json repo_count must match repositories map length');

  const sample = index.repositories[keys[0]];
  for (const field of [
    'overall_score',
    'overall_grade',
    'security_score',
    'security_grade',
    'vuln_count',
    'fitness_violations',
  ]) {
    assert.ok(
      Object.prototype.hasOwnProperty.call(sample, field),
      `catalog-index.json sample entry missing field: ${field}`
    );
  }
}

testExportsLatestContracts();
testHorizon2OptionalExportSchemas();
testSocialCardMetadataContracts();
testCatalogIndexSchema();
console.log('Astro data contract & Horizon 2 schema checks passed.');
