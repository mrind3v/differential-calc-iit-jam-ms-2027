export type QuestionFormat = 'MCQ' | 'MSQ' | 'NAT';
export type DifficultyLevel = 'Core' | 'Exam-Standard' | 'Trap-Heavy';
export type OptionKey = 'A' | 'B' | 'C' | 'D';

export type McqAnswer = {
  type: 'MCQ';
  correct: OptionKey;
};

export type MsqAnswer = {
  type: 'MSQ';
  correct: OptionKey[];
};

export type NatAnswer = {
  type: 'NAT';
  display: string;
  exact: number;
  min: number;
  max: number;
  roundingNote: string;
};

export type AnswerSpec = McqAnswer | MsqAnswer | NatAnswer;

export interface QuestionOption {
  key: OptionKey;
  text: string;
}

export interface PatternMeta {
  id: string;
  title: string;
  pyqRefs: string;
  syllabusStatus: string;
  underRepresented: boolean;
  notesRefs: string;
  notesShortcut: string;
  spotItFast: string;
  primaryTraps: string;
}

export interface Problem {
  id: string;
  number: number;
  unitId: string;
  patternId: string;
  format: QuestionFormat;
  difficulty: DifficultyLevel;
  targetTimeMin: number;
  isHybridTwist: boolean;
  marks: number;
  negativeMarks: number;
  statement: string;
  options: QuestionOption[];
  answer: AnswerSpec;
  solution: string;
  fastSolution?: string;
  standardSolution?: string;
  alternativeApproaches?: string[];
  commonMistake: string;
}

export interface UnitDataset {
  id: string;
  code: string;
  title: string;
  exam: string;
  section: string;
  description: string;
  sourceNote: string;
  patterns: PatternMeta[];
  problems: Problem[];
}

export type UserResponse =
  | { type: 'MCQ'; value: OptionKey | null }
  | { type: 'MSQ'; value: OptionKey[] }
  | { type: 'NAT'; value: string };

export interface AttemptRecord {
  problemId: string;
  unitId: string;
  patternId: string;
  response: UserResponse;
  isCorrect: boolean;
  scoreAwarded: number;
  maxMarks: number;
  timeSpentSec: number;
  attemptedAt: string;
}

export type MistakeCategory =
  | 'Concept Gap'
  | 'Trap / Edge Case'
  | 'Boundary / Domain'
  | 'Sign / Algebra Slip'
  | 'Misread Prompt'
  | 'Time Pressure';

export interface MistakeEntry {
  id: string;
  problemId: string;
  problemNumber: number;
  unitId: string;
  patternId: string;
  category: MistakeCategory;
  note: string;
  resolved: boolean;
  updatedAt: string;
}

export interface MockPreset {
  id: string;
  label: string;
  subtitle: string;
  questionCount: number;
  durationMin: number;
  mode: 'balanced' | 'weak' | 'trap-heavy' | 'under-represented' | 'full-set' | 'custom';
  order?: 'cbt' | 'sequential';
}

export interface MockResult {
  id: string;
  label: string;
  unitId: string;
  startedAt: string;
  completedAt: string;
  durationSec: number;
  timeUsedSec: number;
  negativeMarking: boolean;
  problemIds: string[];
  attempts: Record<string, AttemptRecord>;
  totalScore: number;
  maxScore: number;
  correctCount: number;
  incorrectCount: number;
  unattemptedCount: number;
}

export type ThemePreference = 'system' | 'light' | 'dark';

export interface AppSettings {
  negativeMarking: boolean;
  theme: ThemePreference;
}

export type AppView = 'practice' | 'mock' | 'audit' | 'analytics' | 'mistakes';

export interface FilterState {
  patternId: string;
  format: 'ALL' | QuestionFormat;
  difficulty: 'ALL' | DifficultyLevel;
  status: 'ALL' | 'UNATTEMPTED' | 'CORRECT' | 'INCORRECT' | 'FLAGGED';
  hybridOnly: boolean;
  underRepOnly: boolean;
  search: string;
}
