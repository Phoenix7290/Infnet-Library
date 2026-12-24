import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const localizedText = z.object({
  pt: z.string(),
  en: z.string(),
});

const httpsUrl = z
  .string()
  .url()
  .refine((u) => u.startsWith('https://'), {
    message: 'URL must use https:// scheme',
  });

const localAssetPath = z
  .string()
  .refine((p) => p.startsWith('/') && !p.startsWith('//'), {
    message: 'Path must be a root-relative path starting with /',
  });

const exerciseSchema = z.object({
  id: z.string(),
  label: localizedText,
  objective: localizedText,
  demoUrl: localAssetPath.optional(),
  tags: z.array(z.string()).default([]),
});

const endpointSchema = z.object({
  method: z.enum(['GET', 'POST', 'PUT', 'PATCH', 'DELETE']),
  path: z.string(),
  description: localizedText,
  samplePayload: z.string().optional(),
  sampleResponse: z.string(),
  statusCode: z.number().default(200),
});

const testSummarySchema = z.object({
  runner: z.string(),
  total: z.number(),
  passed: z.number(),
  failed: z.number().default(0),
  errors: z.number().default(0),
  skipped: z.number().default(0),
  note: localizedText.optional(),
});

const sqlPresetSchema = z.object({
  label: localizedText,
  query: z.string(),
});

const sqlSandboxSchema = z.object({
  schemaName: z.string(),
  setupSql: z.string(),
  relatedExerciseId: z.string().optional(),
  presets: z.array(sqlPresetSchema).default([]),
});

const erDiagramSchema = z.object({
  id: z.string(),
  kind: z.enum(['er', 'dfd', 'architecture', 'sequence']).optional(),
  label: localizedText,
  description: localizedText.optional(),
  mermaid: z.string(),
});

const securityFindingSchema = z.object({
  id: z.string(),
  title: localizedText,
  severity: z.enum(['critical', 'high', 'medium', 'low', 'info']),
  category: z.string(),
  status: z.enum(['fixed', 'mitigated', 'documented']),
  endpoint: z.string().optional(),
  impact: localizedText,
  evidence: z.string().optional(),
  remediation: localizedText,
});

const zapComparisonSchema = z.object({
  tool: z.string().default('OWASP ZAP'),
  baseline: z.object({
    high: z.number(),
    medium: z.number(),
    low: z.number(),
    info: z.number(),
  }),
  after: z.object({
    high: z.number(),
    medium: z.number(),
    low: z.number(),
    info: z.number(),
  }),
  note: localizedText.optional(),
});

const securityReportSchema = z.object({
  scope: localizedText,
  methodology: z.array(z.string()).default([]),
  zapComparison: zapComparisonSchema.optional(),
  findings: z.array(securityFindingSchema).default([]),
});

const reportSectionSchema = z.object({
  id: z.string(),
  title: localizedText,
  summary: localizedText,
  metrics: z
    .array(
      z.object({
        label: localizedText,
        value: z.string(),
      }),
    )
    .default([]),
  highlights: z.array(localizedText).default([]),
});

const codeRunnerSchema = z.object({
  language: z.enum(['java', 'csharp', 'python']),
  defaultStdin: z.string().optional(),
});

const liveDemoSchema = z.object({
  url: httpsUrl,
  lazy: z.boolean().default(true),
  credentialsHint: localizedText.optional(),
  note: localizedText.optional(),
});

const works = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/works' }),
  schema: z.object({
    id: z.string(),
    year: z.number(),
    term: z.enum([
      '24E1',
      '24E2',
      '24E3',
      '24E4',
      '25E1',
      '25E2',
      '25E3',
      '25E4',
      '26E1',
      '26E2',
      '26E3',
      '26E4',
    ]),
    block: localizedText,
    discipline: localizedText,
    kind: z.enum(['playground', 'case-study']),
    assessmentType: z.enum(['TP', 'AT', 'PB', 'EXT']),
    date: z.string(),
    dateSource: z.enum(['pdf', 'git']),
    repoName: z.string(),
    repoUrl: httpsUrl,
    title: localizedText,
    objective: localizedText,
    learned: localizedText,
    stack: z.array(z.string()),
    demoStatus: z.enum(['live-browser', 'planned-api-proxy', 'cataloged']),
    demoEntryUrl: localAssetPath.optional(),
    codeIndexUrl: localAssetPath.optional(),
    supportsMobileToggle: z.boolean().default(true),
    testSummary: testSummarySchema.optional(),
    endpoints: z.array(endpointSchema).default([]),
    consoleOutput: z.string().optional(),
    sqlSandbox: sqlSandboxSchema.optional(),
    erDiagrams: z.array(erDiagramSchema).default([]),
    securityReport: securityReportSchema.optional(),
    notebookUrl: localAssetPath.optional(),
    reportSections: z.array(reportSectionSchema).default([]),
    codeRunner: codeRunnerSchema.optional(),
    liveDemo: liveDemoSchema.optional(),
    exercises: z.array(exerciseSchema).default([]),
  }),
});

export const collections = { works };
