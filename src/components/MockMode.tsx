import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  CheckCircle2,
  Clock,
  Play,
  Send,
  Trophy,
  XCircle,
} from 'lucide-react';
import type {
  AttemptRecord,
  MockPreset,
  MockResult,
  Problem,
  UnitDataset,
  UserResponse,
} from '../types/trainer';
import {
  emptyResponseFor,
  formatAnswerSummary,
  formatResponseSummary,
  formatScore,
  gradeProblem,
  isResponseAnswered,
} from '../utils/grading';
import { isTypingTarget, mapOptionKey } from '../utils/keyboard';
import {
  buildFullSetPreset,
  computeFullSetDurationMin,
  MOCK_PRESETS,
  pickMockProblems,
} from '../utils/mockGenerator';
import { QuestionCard } from './QuestionCard';

interface MockModeProps {
  unit: UnitDataset;
  attempts: Record<string, AttemptRecord>;
  negativeMarking: boolean;
  mockHistory: MockResult[];
  onCompleteMock: (result: MockResult) => void;
  onOpenSolution: (problemId: string) => void;
  shortcutsDisabled?: boolean;
}

function formatDurationLabel(mins: number): string {
  const hrs = Math.floor(mins / 60);
  const rem = mins % 60;
  return hrs > 0 ? `${hrs}h ${String(rem).padStart(2, '0')}m` : `${mins}m`;
}

function formatTimer(sec: number): string {
  const s = Math.max(0, Math.floor(sec));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const rem = s % 60;
  const pad = (n: number) => String(n).padStart(2, '0');
  return h > 0 ? `${h}:${pad(m)}:${pad(rem)}` : `${pad(m)}:${pad(rem)}`;
}

export const MockMode: React.FC<MockModeProps> = ({
  unit,
  attempts,
  negativeMarking,
  mockHistory,
  onCompleteMock,
  onOpenSolution,
  shortcutsDisabled = false,
}) => {
  const [phase, setPhase] = useState<'setup' | 'active' | 'review'>('setup');
  const [activeLabel, setActiveLabel] = useState('');
  const [mockProblems, setMockProblems] = useState<Problem[]>([]);
  const [responses, setResponses] = useState<Record<string, UserResponse>>({});
  const [flagged, setFlagged] = useState<Set<string>>(new Set());
  const [currentIdx, setCurrentIdx] = useState(0);
  const [durationSec, setDurationSec] = useState(0);
  const [remainingSec, setRemainingSec] = useState(0);
  const [startedAt, setStartedAt] = useState('');
  const [lastResult, setLastResult] = useState<MockResult | null>(null);
  const [mockCalcSignal, setMockCalcSignal] = useState(0);
  const recommendedFullMin = useMemo(() => computeFullSetDurationMin(unit), [unit]);
  const [fullSetDurationMin, setFullSetDurationMin] = useState<number>(recommendedFullMin);
  const [fullSetOrder, setFullSetOrder] = useState<'cbt' | 'sequential'>('cbt');
  const submittedRef = useRef(false);

  useEffect(() => {
    setFullSetDurationMin(recommendedFullMin);
  }, [recommendedFullMin]);

  const patternMap = useMemo(
    () => new Map(unit.patterns.map((p) => [p.id, p])),
    [unit.patterns]
  );

  const startMock = (preset: MockPreset) => {
    const selected = pickMockProblems(unit, preset, attempts);
    const initResp: Record<string, UserResponse> = {};
    for (const p of selected) initResp[p.id] = emptyResponseFor(p);
    setActiveLabel(preset.label);
    setMockProblems(selected);
    setResponses(initResp);
    setFlagged(new Set());
    setCurrentIdx(0);
    setDurationSec(preset.durationMin * 60);
    setRemainingSec(preset.durationMin * 60);
    setStartedAt(new Date().toISOString());
    submittedRef.current = false;
    setPhase('active');
  };

  const submitMock = () => {
    if (submittedRef.current) return;
    submittedRef.current = true;

    const graded: Record<string, AttemptRecord> = {};
    let totalScore = 0;
    let maxScore = 0;
    let correctCount = 0;
    let incorrectCount = 0;
    let unattemptedCount = 0;
    const usedSec = Math.max(1, durationSec - remainingSec);
    const avgSec = Math.round(usedSec / Math.max(1, mockProblems.length));

    for (const p of mockProblems) {
      maxScore += p.marks;
      const resp = responses[p.id] ?? emptyResponseFor(p);
      if (!isResponseAnswered(resp)) {
        unattemptedCount += 1;
        continue;
      }
      const rec = gradeProblem(p, resp, avgSec, negativeMarking);
      graded[p.id] = rec;
      totalScore += rec.scoreAwarded;
      if (rec.isCorrect) correctCount += 1;
      else incorrectCount += 1;
    }

    const result: MockResult = {
      id: `mock-${Date.now()}`,
      label: activeLabel,
      unitId: unit.id,
      startedAt,
      completedAt: new Date().toISOString(),
      durationSec,
      timeUsedSec: usedSec,
      negativeMarking,
      problemIds: mockProblems.map((p) => p.id),
      attempts: graded,
      totalScore,
      maxScore,
      correctCount,
      incorrectCount,
      unattemptedCount,
    };

    setLastResult(result);
    onCompleteMock(result);
    setPhase('review');
  };

  useEffect(() => {
    if (phase !== 'active') return;
    const id = window.setInterval(() => {
      setRemainingSec((prev) => {
        if (prev <= 1) {
          window.clearInterval(id);
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [phase]);

  useEffect(() => {
    if (phase === 'active' && remainingSec === 0) {
      submitMock();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [remainingSec, phase]);

  // Keyboard shortcuts during active mock
  useEffect(() => {
    if (phase !== 'active' || shortcutsDisabled) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.metaKey || e.ctrlKey || e.altKey || isTypingTarget(e.target)) return;
      const prob = mockProblems[currentIdx];
      if (!prob) return;
      const key = e.key.toLowerCase();

      if (key === 'n' || e.key === 'ArrowRight') {
        if (currentIdx < mockProblems.length - 1) {
          e.preventDefault();
          setCurrentIdx((i) => Math.min(mockProblems.length - 1, i + 1));
        }
        return;
      }
      if (key === 'p' || e.key === 'ArrowLeft') {
        if (currentIdx > 0) {
          e.preventDefault();
          setCurrentIdx((i) => Math.max(0, i - 1));
        }
        return;
      }
      if (key === 'f') {
        e.preventDefault();
        setFlagged((prev) => {
          const next = new Set(prev);
          if (next.has(prob.id)) next.delete(prob.id);
          else next.add(prob.id);
          return next;
        });
        return;
      }
      if (key === 'x') {
        if (isResponseAnswered(responses[prob.id])) {
          e.preventDefault();
          setResponses((prev) => ({ ...prev, [prob.id]: emptyResponseFor(prob) }));
        }
        return;
      }
      if (key === 'v') {
        if (prob.format === 'NAT') {
          e.preventDefault();
          setMockCalcSignal((c) => c + 1);
        }
        return;
      }

      const opt = mapOptionKey(e.key);
      if (opt && (prob.format === 'MCQ' || prob.format === 'MSQ')) {
        e.preventDefault();
        if (prob.format === 'MCQ') {
          setResponses((prev) => ({ ...prev, [prob.id]: { type: 'MCQ', value: opt } }));
        } else {
          setResponses((prev) => {
            const cur = prev[prob.id];
            const prevVals = cur?.type === 'MSQ' ? cur.value : [];
            const nextVals = prevVals.includes(opt)
              ? prevVals.filter((k) => k !== opt)
              : [...prevVals, opt].sort();
            return { ...prev, [prob.id]: { type: 'MSQ', value: nextVals } };
          });
        }
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  const handleManualSubmit = () => {
    if (remainingSec > 0) {
      const answeredCount = mockProblems.filter((p) => isResponseAnswered(responses[p.id])).length;
      const unanswered = mockProblems.length - answeredCount;
      const ok = window.confirm(
        `Submit "${activeLabel}" now?\nAnswered: ${answeredCount} · Unanswered: ${unanswered}\nTime remaining: ${formatTimer(remainingSec)}`
      );
      if (!ok) return;
    }
    submitMock();
  };

  if (phase === 'setup') {
    const unitHistory = mockHistory.filter((m) => m.unitId === unit.id);
    const totalCount = unit.problems.length;
    const mcqCount = unit.problems.filter((p) => p.format === 'MCQ').length;
    const msqCount = unit.problems.filter((p) => p.format === 'MSQ').length;
    const natCount = unit.problems.filter((p) => p.format === 'NAT').length;
    const totalMarks = unit.problems.reduce((acc, p) => acc + p.marks, 0);
    const fastMin = Math.max(30, Math.round((totalCount * 2) / 5) * 5);
    const relaxedMin = recommendedFullMin + 30;
    const jamPaceMin = Math.max(30, Math.round((totalCount * 3) / 5) * 5);
    const durationOptions = [
      { value: recommendedFullMin, label: `${recommendedFullMin} min (${formatDurationLabel(recommendedFullMin)}) — Recommended target pace` },
      { value: fastMin, label: `${fastMin} min (${formatDurationLabel(fastMin)}) — Fast pace (2m/Q)` },
      { value: relaxedMin, label: `${relaxedMin} min (${formatDurationLabel(relaxedMin)}) — Relaxed (+30m)` },
      { value: jamPaceMin, label: `${jamPaceMin} min (${formatDurationLabel(jamPaceMin)}) — JAM pace (3m/Q)` },
    ].filter((opt, idx, arr) => arr.findIndex((o) => o.value === opt.value) === idx);

    return (
      <div className="stack-lg">
        <div className="card full-mock-hero">
          <div className="section-header" style={{ marginBlockEnd: '0.35rem' }}>
            <div>
              <span className="badge badge-pattern" style={{ marginBlockEnd: '0.4rem' }}>
                Complete Problem Set
              </span>
              <h2 style={{ margin: '0.2rem 0 0' }}>
                Full-Length {unit.title} Test ({totalCount} Q)
              </h2>
            </div>
            <span className="badge badge-format">
              {negativeMarking ? 'JAM Neg. Marking ON' : 'Neg. Marking OFF'}
            </span>
          </div>
          <p style={{ margin: '0 0 0.9rem', fontSize: '0.88rem', color: 'var(--text-secondary)' }}>
            Attempt every single question in the {unit.title} bank under one continuous countdown timer. Use keyboard shortcuts (<kbd className="kbd-key">N</kbd>/<kbd className="kbd-key">P</kbd>, <kbd className="kbd-key">A–D</kbd>, <kbd className="kbd-key">F</kbd>) to move fast.
          </p>

          <div className="full-mock-stats">
            <span><strong>{totalCount}</strong> Questions</span>
            <span><strong>{mcqCount}</strong> MCQ · <strong>{msqCount}</strong> MSQ · <strong>{natCount}</strong> NAT</span>
            <span><strong>{totalMarks}</strong> Total Marks</span>
            <span><strong>{unit.patterns.length}</strong> Patterns</span>
            <span>Default: <strong>{recommendedFullMin} min</strong> ({formatDurationLabel(recommendedFullMin)})</span>
          </div>

          <div className="full-mock-controls">
            <label className="filter-group" style={{ minInlineSize: '240px', flex: '1 1 240px' }}>
              <span className="filter-label">Time Limit</span>
              <select
                aria-label="Full-length test time limit"
                className="filter-select"
                value={fullSetDurationMin}
                onChange={(e) => setFullSetDurationMin(Number(e.target.value))}
              >
                {durationOptions.map((opt) => (
                  <option key={opt.value} value={opt.value}>
                    {opt.label}
                  </option>
                ))}
              </select>
            </label>

            <label className="filter-group" style={{ minInlineSize: '220px', flex: '1 1 220px' }}>
              <span className="filter-label">Question Order</span>
              <select
                aria-label="Full-length test question order"
                className="filter-select"
                value={fullSetOrder}
                onChange={(e) => setFullSetOrder(e.target.value as 'cbt' | 'sequential')}
              >
                <option value="cbt">JAM CBT (MCQ → MSQ → NAT)</option>
                <option value="sequential">
                  Sequential (Q{unit.problems[0]?.number ?? 1} → Q{unit.problems[unit.problems.length - 1]?.number ?? totalCount})
                </option>
              </select>
            </label>

            <button
              type="button"
              className="btn btn-primary"
              style={{ alignSelf: 'flex-end' }}
              onClick={() =>
                startMock(buildFullSetPreset(unit, fullSetDurationMin, fullSetOrder))
              }
            >
              <Play size={15} aria-hidden="true" />
              Start Full-Length Test
            </button>
          </div>
        </div>

        <div className="card" style={{ padding: '1.35rem' }}>
          <div className="section-header" style={{ marginBlockEnd: '0.25rem' }}>
            <h2>Timed CBT Mock Simulator</h2>
            <span className="badge badge-format">
              Focused Drills
            </span>
          </div>
          <p style={{ margin: 0, fontSize: '0.88rem', color: 'var(--text-secondary)' }}>
            Simulates the real IIT JAM MS computer-based test: MCQ → MSQ → NAT ordering, live countdown timer, question palette, review flags, and post-mock analytics. Solutions unlock upon submission.
          </p>

          <div className="preset-grid">
            {MOCK_PRESETS.map((preset) => (
              <div key={preset.id} className="card preset-card" style={{ background: 'var(--bg-subtle)' }}>
                <div>
                  <h3>{preset.label}</h3>
                  <p>{preset.subtitle}</p>
                </div>
                <button
                  type="button"
                  className="btn btn-primary"
                  onClick={() => startMock(preset)}
                >
                  <Play size={14} aria-hidden="true" />
                  Start Mock
                </button>
              </div>
            ))}
          </div>
        </div>

        {unitHistory.length > 0 && (
          <div className="card" style={{ padding: '1.25rem' }}>
            <h3 style={{ margin: '0 0 0.75rem', fontSize: '1rem' }}>Recent Mock History</h3>
            <div tabIndex={0} role="region" aria-label="Mock history" className="table-wrapper">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Mock</th>
                    <th>Score</th>
                    <th>Correct / Wrong / Skip</th>
                    <th>Time Used</th>
                    <th>Date</th>
                  </tr>
                </thead>
                <tbody>
                  {unitHistory.map((m) => (
                    <tr key={m.id}>
                      <th>{m.label}</th>
                      <td data-label="Score">
                        <strong>{formatScore(m.totalScore)}</strong> / {m.maxScore}
                      </td>
                      <td data-label="Breakdown">
                        {m.correctCount} / {m.incorrectCount} / {m.unattemptedCount}
                      </td>
                      <td data-label="Time Used">{formatTimer(m.timeUsedSec)}</td>
                      <td data-label="Date">{new Date(m.completedAt).toLocaleDateString()}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    );
  }

  if (phase === 'active') {
    const currentProblem = mockProblems[currentIdx];
    const currentPattern = patternMap.get(currentProblem.patternId)!;
    const answeredCount = mockProblems.filter((p) => isResponseAnswered(responses[p.id])).length;

    return (
      <div>
        <div className="card mock-topbar">
          <div>
            <strong>{activeLabel}</strong>
            <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
              Q {currentIdx + 1} / {mockProblems.length} · {currentProblem.format} · Answered {answeredCount} / {mockProblems.length} · Flagged {flagged.size}
            </div>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <div
              className={`timer-pill ${remainingSec <= 300 ? 'is-low' : ''}`}
              role="timer"
              aria-live="off"
            >
              <Clock size={15} aria-hidden="true" />
              {formatTimer(remainingSec)}
            </div>
            <button type="button" className="btn btn-danger" onClick={handleManualSubmit}>
              <Send size={14} aria-hidden="true" />
              Submit Test
            </button>
          </div>
        </div>

        <div className="practice-layout">
          <aside className="card sidebar" aria-label="Mock question palette">
            <h2 className="sidebar-title">Exam Palette ({mockProblems.length})</h2>
            <div className="mock-palette-scroll">
              <div className="palette-grid">
                {mockProblems.map((p, idx) => {
                  const answered = isResponseAnswered(responses[p.id]);
                  const isFlagged = flagged.has(p.id);
                  const classes = ['palette-btn'];
                  if (idx === currentIdx) classes.push('is-current');
                  if (answered) classes.push('is-answered');
                  if (isFlagged) classes.push('is-flagged');
                  return (
                    <button
                      key={p.id}
                      type="button"
                      className={classes.join(' ')}
                      onClick={() => setCurrentIdx(idx)}
                    >
                      {idx + 1}
                    </button>
                  );
                })}
              </div>
            </div>
            <div className="legend-row">
              <span><span className="legend-dot" style={{ background: 'var(--info)' }} />Answered</span>
              <span><span className="legend-dot" style={{ background: 'var(--warning)' }} />Flagged</span>
            </div>
          </aside>

          <QuestionCard
            problem={currentProblem}
            pattern={currentPattern}
            response={responses[currentProblem.id] ?? emptyResponseFor(currentProblem)}
            onChangeResponse={(next) =>
              setResponses((prev) => ({ ...prev, [currentProblem.id]: next }))
            }
            negativeMarking={negativeMarking}
            isFlagged={flagged.has(currentProblem.id)}
            onToggleFlag={() =>
              setFlagged((prev) => {
                const next = new Set(prev);
                if (next.has(currentProblem.id)) next.delete(currentProblem.id);
                else next.add(currentProblem.id);
                return next;
              })
            }
            onClearResponse={() =>
              setResponses((prev) => ({
                ...prev,
                [currentProblem.id]: emptyResponseFor(currentProblem),
              }))
            }
            onPrev={() => setCurrentIdx((i) => Math.max(0, i - 1))}
            onNext={() => setCurrentIdx((i) => Math.min(mockProblems.length - 1, i + 1))}
            hasPrev={currentIdx > 0}
            hasNext={currentIdx < mockProblems.length - 1}
            examMode
            displayNumber={currentIdx + 1}
            calcToggleSignal={mockCalcSignal}
          />
        </div>
      </div>
    );
  }

  // Review screen
  if (!lastResult) return null;
  const pct = lastResult.maxScore > 0 ? (lastResult.totalScore / lastResult.maxScore) * 100 : 0;

  return (
    <div className="stack-lg">
      <div className="card" style={{ padding: '1.35rem' }}>
        <div className="section-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
            <Trophy size={22} color="var(--brand)" aria-hidden="true" />
            <h2>{lastResult.label} — Score Report</h2>
          </div>
          <button type="button" className="btn btn-primary" onClick={() => setPhase('setup')}>
            New Mock Test
          </button>
        </div>

        <div className="stats-grid">
          <div className="card stat-card" style={{ background: 'var(--bg-subtle)' }}>
            <span className="stat-label">Total Score</span>
            <span className="stat-value">
              {formatScore(lastResult.totalScore)} / {lastResult.maxScore}
            </span>
            <span className="stat-sub">
              {pct.toFixed(1)}% · {lastResult.negativeMarking ? 'Neg. marking applied' : 'No penalty'}
            </span>
          </div>
          <div className="card stat-card" style={{ background: 'var(--success-bg)' }}>
            <span className="stat-label" style={{ color: 'var(--success)' }}>Correct</span>
            <span className="stat-value" style={{ color: 'var(--success)' }}>
              {lastResult.correctCount}
            </span>
          </div>
          <div className="card stat-card" style={{ background: 'var(--danger-bg)' }}>
            <span className="stat-label" style={{ color: 'var(--danger)' }}>Incorrect</span>
            <span className="stat-value" style={{ color: 'var(--danger)' }}>
              {lastResult.incorrectCount}
            </span>
          </div>
          <div className="card stat-card" style={{ background: 'var(--bg-subtle)' }}>
            <span className="stat-label">Time Used</span>
            <span className="stat-value">{formatTimer(lastResult.timeUsedSec)}</span>
            <span className="stat-sub">of {formatTimer(lastResult.durationSec)}</span>
          </div>
        </div>
      </div>

      <div tabIndex={0} role="region" aria-label="Mock question review" className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Q#</th>
              <th>Pattern</th>
              <th>Format</th>
              <th>Your Answer</th>
              <th>Correct Answer</th>
              <th>Marks</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {mockProblems.map((p, idx) => {
              const att = lastResult.attempts[p.id];
              return (
                <tr key={p.id}>
                  <th>
                    {idx + 1} (Bank Q{p.number})
                  </th>
                  <td data-label="Pattern">{p.patternId}</td>
                  <td data-label="Format">{p.format}</td>
                  <td data-label="Your Answer">
                    {att ? (
                      <span
                        style={{
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '0.3rem',
                          color: att.isCorrect ? 'var(--success)' : 'var(--danger)',
                          fontWeight: 600,
                        }}
                      >
                        {att.isCorrect ? <CheckCircle2 size={14} /> : <XCircle size={14} />}
                        {formatResponseSummary(att.response)}
                      </span>
                    ) : (
                      <span style={{ color: 'var(--text-muted)' }}>Skipped</span>
                    )}
                  </td>
                  <td data-label="Correct">{formatAnswerSummary(p)}</td>
                  <td data-label="Marks">
                    {att ? formatScore(att.scoreAwarded) : '0'} / {p.marks}
                  </td>
                  <td data-label="Solution">
                    <button
                      type="button"
                      className="btn btn-secondary"
                      style={{ padding: '0.28rem 0.6rem', fontSize: '0.76rem' }}
                      onClick={() => onOpenSolution(p.id)}
                    >
                      Solution
                    </button>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
};
