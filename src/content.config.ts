import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const localizedText = z.object({
  pt: z.string(),
  en: z.string(),
});

const exerciseSchema = z.object({
  id: z.string(),
  label: localizedText,
  objective: localizedText,
  demoUrl: z.string().optional(),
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
  presets: z.array(sqlPresetSchema).default([]),
});

const works = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/works' }),
  schema: z.object({
    id: z.string(),
    year: z.number(),
    term: z.enum(['24E1', '24E2', '24E3', '24E4', '25E1', '25E2', '25E3', '25E4']),
    block: localizedText,
    discipline: localizedText,
    kind: z.enum(['playground', 'case-study']),
    assessmentType: z.enum(['TP', 'AT', 'PB', 'EXT']),
    date: z.string(),
    dateSource: z.enum(['pdf', 'git']),
    repoName: z.string(),
    repoUrl: z.string().url(),
    title: localizedText,
    objective: localizedText,
    learned: localizedText,
    stack: z.array(z.string()),
    demoStatus: z.enum(['live-browser', 'planned-api-proxy', 'cataloged']),
    demoEntryUrl: z.string().optional(),
    codeIndexUrl: z.string().optional(),
    supportsMobileToggle: z.boolean().default(true),
    testSummary: testSummarySchema.optional(),
    endpoints: z.array(endpointSchema).default([]),
    consoleOutput: z.string().optional(),
    sqlSandbox: sqlSandboxSchema.optional(),
    exercises: z.array(exerciseSchema).default([]),
  }),
});

export const collections = { works };
