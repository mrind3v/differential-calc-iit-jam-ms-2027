import type { AttemptRecord, MockPreset, Problem, UnitDataset } from '../types/trainer';

export const MOCK_PRESETS: MockPreset[] = [
  {
    id: 'mini-15',
    label: 'Mini Drill (15 Q)',
    subtitle: 'JAM ratio: 7 MCQ · 4 MSQ · 4 NAT · 30 min',
    questionCount: 15,
    durationMin: 30,
    mode: 'balanced',
  },
  {
    id: 'unit-30',
    label: 'Unit Mock (30 Q)',
    subtitle: 'JAM ratio: 13 MCQ · 8 MSQ · 9 NAT · 60 min',
    questionCount: 30,
    durationMin: 60,
    mode: 'balanced',
  },
  {
    id: 'trap-20',
    label: 'Trap-Heavy Gauntlet (20 Q)',
    subtitle: 'Boundary, degenerate Hessian & false-converse traps · 45 min',
    questionCount: 20,
    durationMin: 45,
    mode: 'trap-heavy',
  },
  {
    id: 'gaps-20',
    label: 'Syllabus Gaps Mock (20 Q)',
    subtitle: 'Under-represented 2027 topics (Leibniz, Mixed Partials, Taylor, etc.) · 40 min',
    questionCount: 20,
    durationMin: 40,
    mode: 'under-represented',
  },
  {
    id: 'weak-15',
    label: 'Weak-Pattern Queue (up to 15 Q)',
    subtitle: 'Targets your lowest-accuracy & missed patterns · 30 min',
    questionCount: 15,
    durationMin: 30,
    mode: 'weak',
  },
  {
    id: 'full-60',
    label: 'Full Marathon (60 Q)',
    subtitle: 'Full JAM length simulation across all active patterns · 120 min',
    questionCount: 60,
    durationMin: 120,
    mode: 'balanced',
  },
];

function shuffle<T>(arr: T[]): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

export function getWeakPatternIds(
  unit: UnitDataset,
  attempts: Record<string, AttemptRecord>
): string[] {
  const stats = new Map<string, { attempted: number; correct: number }>();
  for (const p of unit.patterns) stats.set(p.id, { attempted: 0, correct: 0 });
  for (const prob of unit.problems) {
    const att = attempts[prob.id];
    if (!att) continue;
    const s = stats.get(prob.patternId);
    if (s) {
      s.attempted += 1;
      if (att.isCorrect) s.correct += 1;
    }
  }
  return [...stats.entries()]
    .filter(([, s]) => s.attempted > 0 && s.correct / s.attempted < 0.75)
    .sort((a, b) => a[1].correct / a[1].attempted - b[1].correct / b[1].attempted)
    .map(([id]) => id);
}

export function computeFullSetDurationMin(unit: UnitDataset): number {
  const sum = unit.problems.reduce((acc, p) => acc + p.targetTimeMin, 0);
  return Math.max(30, Math.round(sum / 5) * 5);
}

export function buildFullSetPreset(
  unit: UnitDataset,
  durationMin?: number,
  order: 'cbt' | 'sequential' = 'cbt'
): MockPreset {
  const count = unit.problems.length;
  const mins = durationMin ?? computeFullSetDurationMin(unit);
  const hrs = Math.floor(mins / 60);
  const rem = mins % 60;
  const durLabel = hrs > 0 ? `${hrs}h ${String(rem).padStart(2, '0')}m` : `${mins}m`;
  const firstNum = unit.problems[0]?.number ?? 1;
  const lastNum = unit.problems[unit.problems.length - 1]?.number ?? count;
  return {
    id: 'full-set-all',
    label: `Full Problem Set (${count} Q)`,
    subtitle: `Every question in ${unit.title} · ${durLabel} · ${order === 'cbt' ? 'MCQ → MSQ → NAT' : `Q${firstNum} → Q${lastNum}`}`,
    questionCount: count,
    durationMin: mins,
    mode: 'full-set',
    order,
  };
}

export function pickMockProblems(
  unit: UnitDataset,
  preset: MockPreset,
  attempts: Record<string, AttemptRecord>
): Problem[] {
  const all = unit.problems;

  if (preset.mode === 'full-set') {
    const fmtOrder: Record<Problem['format'], number> = { MCQ: 0, MSQ: 1, NAT: 2 };
    if (preset.order === 'sequential') {
      return [...all].sort((a, b) => a.number - b.number);
    }
    return [...all].sort((a, b) => fmtOrder[a.format] - fmtOrder[b.format] || a.number - b.number);
  }

  if (preset.mode === 'trap-heavy') {
    const pool = shuffle(all.filter((p) => p.difficulty === 'Trap-Heavy'));
    return pool.slice(0, Math.min(preset.questionCount, pool.length)).sort((a, b) => a.number - b.number);
  }

  if (preset.mode === 'under-represented') {
    const underIds = new Set(unit.patterns.filter((p) => p.underRepresented).map((p) => p.id));
    const pool = shuffle(all.filter((p) => underIds.has(p.patternId)));
    return pool.slice(0, Math.min(preset.questionCount, pool.length)).sort((a, b) => a.number - b.number);
  }

  if (preset.mode === 'weak') {
    const weakIds = new Set(getWeakPatternIds(unit, attempts));
    const incorrectIds = new Set(
      Object.values(attempts)
        .filter((a) => a.unitId === unit.id && !a.isCorrect)
        .map((a) => a.problemId)
    );
    const primary = shuffle(all.filter((p) => incorrectIds.has(p.id) || weakIds.has(p.patternId)));
    if (primary.length >= preset.questionCount) {
      return primary.slice(0, preset.questionCount).sort((a, b) => a.number - b.number);
    }
    const chosen = new Set(primary.map((p) => p.id));
    const fill = shuffle(all.filter((p) => !chosen.has(p.id) && p.difficulty !== 'Core'));
    return [...primary, ...fill]
      .slice(0, Math.min(preset.questionCount, all.length))
      .sort((a, b) => a.number - b.number);
  }

  // Balanced JAM MS ratio (~43% MCQ, ~26% MSQ, ~31% NAT)
  const total = Math.min(preset.questionCount, all.length);
  const mcqTarget = Math.round(total * 0.43);
  const msqTarget = Math.round(total * 0.26);
  const natTarget = Math.max(0, total - mcqTarget - msqTarget);

  const pickByFormat = (fmt: Problem['format'], count: number) =>
    shuffle(all.filter((p) => p.format === fmt)).slice(0, count);

  const picked = [
    ...pickByFormat('MCQ', mcqTarget),
    ...pickByFormat('MSQ', msqTarget),
    ...pickByFormat('NAT', natTarget),
  ];

  // Order MCQ -> MSQ -> NAT like the real IIT JAM CBT paper
  const fmtOrder: Record<Problem['format'], number> = { MCQ: 0, MSQ: 1, NAT: 2 };
  return picked.sort((a, b) => fmtOrder[a.format] - fmtOrder[b.format] || a.number - b.number);
}
