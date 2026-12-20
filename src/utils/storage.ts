import type {
  AppSettings,
  AttemptRecord,
  MistakeEntry,
  MockResult,
} from '../types/trainer';

const KEYS = {
  attempts: 'jam-ms-trainer-attempts-v1',
  flags: 'jam-ms-trainer-flags-v1',
  mistakes: 'jam-ms-trainer-mistakes-v1',
  mocks: 'jam-ms-trainer-mocks-v1',
  settings: 'jam-ms-trainer-settings-v1',
  colorScheme: 'jam-ms-color-scheme',
} as const;

function safeRead<T>(key: string, fallback: T): T {
  try {
    const raw = window.localStorage.getItem(key);
    if (!raw) return fallback;
    return JSON.parse(raw) as T;
  } catch {
    return fallback;
  }
}

function safeWrite(key: string, value: unknown): void {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    // Storage quota or private mode; ignore silently
  }
}

export function loadAttempts(): Record<string, AttemptRecord> {
  return safeRead<Record<string, AttemptRecord>>(KEYS.attempts, {});
}

export function saveAttempts(attempts: Record<string, AttemptRecord>): void {
  safeWrite(KEYS.attempts, attempts);
}

export function loadFlags(): string[] {
  return safeRead<string[]>(KEYS.flags, []);
}

export function saveFlags(flags: string[]): void {
  safeWrite(KEYS.flags, flags);
}

export function loadMistakes(): MistakeEntry[] {
  return safeRead<MistakeEntry[]>(KEYS.mistakes, []);
}

export function saveMistakes(mistakes: MistakeEntry[]): void {
  safeWrite(KEYS.mistakes, mistakes);
}

export function loadMockHistory(): MockResult[] {
  return safeRead<MockResult[]>(KEYS.mocks, []);
}

export function saveMockHistory(mocks: MockResult[]): void {
  safeWrite(KEYS.mocks, mocks.slice(0, 25));
}

export function loadSettings(): AppSettings {
  const stored = safeRead<Partial<AppSettings>>(KEYS.settings, {});
  let theme: AppSettings['theme'] = 'system';
  try {
    const cs = window.localStorage.getItem(KEYS.colorScheme);
    if (cs === 'light' || cs === 'dark') theme = cs;
  } catch {
    // ignore
  }
  return {
    negativeMarking: stored.negativeMarking ?? true,
    theme,
  };
}

export function saveSettings(settings: AppSettings): void {
  safeWrite(KEYS.settings, { negativeMarking: settings.negativeMarking });
  try {
    if (settings.theme === 'system') {
      window.localStorage.removeItem(KEYS.colorScheme);
    } else {
      window.localStorage.setItem(KEYS.colorScheme, settings.theme);
    }
  } catch {
    // ignore
  }
  const meta = document.querySelector<HTMLMetaElement>('meta[name="color-scheme"]');
  if (meta) {
    meta.content = settings.theme === 'system' ? 'light dark' : settings.theme;
  }
}

export interface ExportBundle {
  exportedAt: string;
  version: 1;
  attempts: Record<string, AttemptRecord>;
  flags: string[];
  mistakes: MistakeEntry[];
  mockHistory: MockResult[];
}

export function downloadTextFile(filename: string, content: string, mime: string): void {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

export function exportMistakesJson(mistakes: MistakeEntry[]): void {
  downloadTextFile(
    `jam-ms-2027-mistake-log-${new Date().toISOString().slice(0, 10)}.json`,
    JSON.stringify({ exportedAt: new Date().toISOString(), mistakes }, null, 2),
    'application/json'
  );
}

function csvEscape(value: string | number | boolean): string {
  const s = String(value);
  if (/[",\n\r]/.test(s)) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

export function exportMistakesCsv(mistakes: MistakeEntry[]): void {
  const header = ['Question', 'Unit', 'Pattern', 'Category', 'Resolved', 'Note', 'Updated At'];
  const rows = mistakes.map((m) =>
    [
      `Q${m.problemNumber} (${m.problemId})`,
      m.unitId,
      m.patternId,
      m.category,
      m.resolved ? 'Yes' : 'No',
      m.note,
      m.updatedAt,
    ]
      .map(csvEscape)
      .join(',')
  );
  downloadTextFile(
    `jam-ms-2027-mistake-log-${new Date().toISOString().slice(0, 10)}.csv`,
    [header.join(','), ...rows].join('\n'),
    'text/csv;charset=utf-8'
  );
}

export function exportFullBackup(bundle: Omit<ExportBundle, 'exportedAt' | 'version'>): void {
  const payload: ExportBundle = {
    version: 1,
    exportedAt: new Date().toISOString(),
    ...bundle,
  };
  downloadTextFile(
    `jam-ms-2027-backup-${new Date().toISOString().slice(0, 10)}.json`,
    JSON.stringify(payload, null, 2),
    'application/json'
  );
}
