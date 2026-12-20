import type {
  AttemptRecord,
  NatAnswer,
  OptionKey,
  Problem,
  UserResponse,
} from '../types/trainer';

export function emptyResponseFor(problem: Problem): UserResponse {
  if (problem.format === 'MCQ') return { type: 'MCQ', value: null };
  if (problem.format === 'MSQ') return { type: 'MSQ', value: [] };
  return { type: 'NAT', value: '' };
}

export function isResponseAnswered(response: UserResponse | undefined): boolean {
  if (!response) return false;
  if (response.type === 'MCQ') return response.value !== null;
  if (response.type === 'MSQ') return response.value.length > 0;
  return response.value.trim().length > 0;
}

export function parseNumericInput(raw: string): number | null {
  const cleaned = raw.trim().replace(/,/g, '').replace(/\u2212/g, '-');
  if (!cleaned) return null;
  if (!/^[+-]?(\d+\.?\d*|\.\d+)$/.test(cleaned)) return null;
  const val = Number(cleaned);
  return Number.isFinite(val) ? val : null;
}

export function isNatCorrect(rawInput: string, answer: NatAnswer): boolean {
  const val = parseNumericInput(rawInput);
  if (val === null) return false;
  if (answer.min === answer.max) {
    return Math.abs(val - answer.exact) <= 1e-6;
  }
  return val >= answer.min - 1e-9 && val <= answer.max + 1e-9;
}

export function checkAnswer(problem: Problem, response: UserResponse): boolean {
  const ans = problem.answer;
  if (ans.type === 'MCQ' && response.type === 'MCQ') {
    return response.value === ans.correct;
  }
  if (ans.type === 'MSQ' && response.type === 'MSQ') {
    if (response.value.length !== ans.correct.length) return false;
    const expected = new Set<OptionKey>(ans.correct);
    return response.value.every((opt) => expected.has(opt));
  }
  if (ans.type === 'NAT' && response.type === 'NAT') {
    return isNatCorrect(response.value, ans);
  }
  return false;
}

export function computeScore(
  problem: Problem,
  isCorrect: boolean,
  isAnswered: boolean,
  negativeMarking: boolean
): number {
  if (!isAnswered) return 0;
  if (isCorrect) return problem.marks;
  if (problem.format === 'MCQ' && negativeMarking) {
    return -problem.negativeMarks;
  }
  return 0;
}

export function gradeProblem(
  problem: Problem,
  response: UserResponse,
  timeSpentSec: number,
  negativeMarking: boolean
): AttemptRecord {
  const isCorrect = checkAnswer(problem, response);
  const answered = isResponseAnswered(response);
  return {
    problemId: problem.id,
    unitId: problem.unitId,
    patternId: problem.patternId,
    response,
    isCorrect,
    scoreAwarded: computeScore(problem, isCorrect, answered, negativeMarking),
    maxMarks: problem.marks,
    timeSpentSec: Math.max(0, Math.round(timeSpentSec)),
    attemptedAt: new Date().toISOString(),
  };
}

export function formatScore(value: number): string {
  if (Math.abs(value) < 1e-9) return '0';
  return Number.isInteger(value) ? String(value) : value.toFixed(2);
}

export function formatAnswerSummary(problem: Problem): string {
  const ans = problem.answer;
  if (ans.type === 'MCQ') return ans.correct;
  if (ans.type === 'MSQ') return ans.correct.join(', ');
  if (ans.min === ans.max) return `${ans.display} (${ans.roundingNote})`;
  return `${ans.display} (accepted: ${ans.min} to ${ans.max})`;
}

export function formatResponseSummary(response: UserResponse | undefined): string {
  if (!response || !isResponseAnswered(response)) return 'Unattempted';
  if (response.type === 'MCQ') return response.value ?? 'Unattempted';
  if (response.type === 'MSQ') return [...response.value].sort().join(', ');
  return response.value.trim();
}
