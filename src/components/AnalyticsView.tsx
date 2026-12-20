import React, { useMemo, useState } from 'react';
import { ArrowUpDown, Download, RotateCcw, Target } from 'lucide-react';
import type { AttemptRecord, QuestionFormat, UnitDataset } from '../types/trainer';
import { formatScore } from '../utils/grading';
import { MathText } from './MathText';

interface AnalyticsViewProps {
  unit: UnitDataset;
  attempts: Record<string, AttemptRecord>;
  negativeMarking: boolean;
  onPracticePattern: (patternId: string) => void;
  onDrillWeak: () => void;
  onExportBackup: () => void;
  onResetUnitProgress: () => void;
}

type SortKey = 'id' | 'attempted' | 'accuracy' | 'marks';

export const AnalyticsView: React.FC<AnalyticsViewProps> = ({
  unit,
  attempts,
  negativeMarking,
  onPracticePattern,
  onDrillWeak,
  onExportBackup,
  onResetUnitProgress,
}) => {
  const [sortKey, setSortKey] = useState<SortKey>('id');
  const [sortAsc, setSortAsc] = useState(true);

  const summary = useMemo(() => {
    let attempted = 0;
    let correct = 0;
    let wrong = 0;
    let score = 0;
    let maxAttemptedMarks = 0;
    let totalBankMarks = 0;

    const byFormat: Record<
      QuestionFormat,
      { total: number; attempted: number; correct: number }
    > = {
      MCQ: { total: 0, attempted: 0, correct: 0 },
      MSQ: { total: 0, attempted: 0, correct: 0 },
      NAT: { total: 0, attempted: 0, correct: 0 },
    };

    const byPattern = unit.patterns.map((pat) => ({
      pattern: pat,
      total: 0,
      attempted: 0,
      correct: 0,
      wrong: 0,
      marks: 0,
      maxMarks: 0,
    }));
    const patIdx = new Map(byPattern.map((r, i) => [r.pattern.id, i]));

    for (const p of unit.problems) {
      totalBankMarks += p.marks;
      byFormat[p.format].total += 1;
      const pr = byPattern[patIdx.get(p.patternId)!];
      pr.total += 1;
      pr.maxMarks += p.marks;

      const att = attempts[p.id];
      if (!att) continue;
      attempted += 1;
      byFormat[p.format].attempted += 1;
      pr.attempted += 1;
      maxAttemptedMarks += p.marks;

      const recScore = att.isCorrect
        ? p.marks
        : p.format === 'MCQ' && negativeMarking
          ? -p.negativeMarks
          : 0;
      score += recScore;
      pr.marks += recScore;

      if (att.isCorrect) {
        correct += 1;
        byFormat[p.format].correct += 1;
        pr.correct += 1;
      } else {
        wrong += 1;
        pr.wrong += 1;
      }
    }

    const weakPatterns = byPattern.filter(
      (r) => r.attempted > 0 && r.correct / r.attempted < 0.75
    );

    return {
      attempted,
      correct,
      wrong,
      score,
      maxAttemptedMarks,
      totalBankMarks,
      byFormat,
      byPattern,
      weakPatterns,
    };
  }, [unit, attempts, negativeMarking]);

  const sortedPatterns = useMemo(() => {
    const rows = [...summary.byPattern];
    rows.sort((a, b) => {
      let cmp = 0;
      if (sortKey === 'id') cmp = a.pattern.id.localeCompare(b.pattern.id);
      else if (sortKey === 'attempted') cmp = a.attempted - b.attempted;
      else if (sortKey === 'marks') cmp = a.marks - b.marks;
      else {
        const accA = a.attempted ? a.correct / a.attempted : -1;
        const accB = b.attempted ? b.correct / b.attempted : -1;
        cmp = accA - accB;
      }
      return sortAsc ? cmp : -cmp;
    });
    return rows;
  }, [summary.byPattern, sortKey, sortAsc]);

  const toggleSort = (key: SortKey) => {
    if (sortKey === key) setSortAsc((prev) => !prev);
    else {
      setSortKey(key);
      setSortAsc(key === 'id');
    }
  };

  const overallAcc =
    summary.attempted > 0 ? ((summary.correct / summary.attempted) * 100).toFixed(1) : '—';

  return (
    <div className="stack-lg">
      <div className="section-header">
        <div>
          <h2>{unit.title} — Performance Analytics</h2>
          <span style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
            {negativeMarking
              ? 'JAM MS negative marking active (−⅓ on 1M MCQ, −⅔ on 2M MCQ).'
              : 'Negative marking disabled (raw accuracy scoring).'}
          </span>
        </div>
        <div className="btn-row">
          <button type="button" className="btn btn-secondary" onClick={onExportBackup}>
            <Download size={14} aria-hidden="true" />
            Export Backup (JSON)
          </button>
          <button type="button" className="btn btn-ghost" onClick={onResetUnitProgress}>
            <RotateCcw size={14} aria-hidden="true" />
            Reset Progress
          </button>
        </div>
      </div>

      <div className="stats-grid">
        <div className="card stat-card">
          <span className="stat-label">Attempted</span>
          <span className="stat-value">
            {summary.attempted} / {unit.problems.length}
          </span>
          <span className="stat-sub">
            {summary.correct} correct · {summary.wrong} wrong
          </span>
        </div>
        <div className="card stat-card">
          <span className="stat-label">Accuracy</span>
          <span className="stat-value">{overallAcc === '—' ? '—' : `${overallAcc}%`}</span>
          <span className="stat-sub">across attempted questions</span>
        </div>
        <div className="card stat-card">
          <span className="stat-label">Net JAM Marks</span>
          <span className="stat-value">
            {formatScore(summary.score)} / {summary.maxAttemptedMarks}
          </span>
          <span className="stat-sub">Full bank worth {summary.totalBankMarks} marks</span>
        </div>
        {(['MCQ', 'MSQ', 'NAT'] as QuestionFormat[]).map((fmt) => {
          const f = summary.byFormat[fmt];
          const fAcc = f.attempted > 0 ? `${Math.round((f.correct / f.attempted) * 100)}%` : '—';
          return (
            <div key={fmt} className="card stat-card">
              <span className="stat-label">{fmt} Breakdown</span>
              <span className="stat-value">{fAcc}</span>
              <span className="stat-sub">
                {f.correct}/{f.attempted} attempted ({f.total} total)
              </span>
            </div>
          );
        })}
      </div>

      <section className="card weak-queue">
        <div className="section-header" style={{ marginBlockEnd: '0.2rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Target size={18} color="var(--danger)" aria-hidden="true" />
            <h3 style={{ margin: 0, fontSize: '1rem' }}>
              Weak-Pattern Queue ({summary.weakPatterns.length})
            </h3>
          </div>
          {summary.weakPatterns.length > 0 && (
            <button type="button" className="btn btn-danger" onClick={onDrillWeak}>
              Start Weak-Pattern Drill
            </button>
          )}
        </div>
        {summary.weakPatterns.length === 0 ? (
          <p style={{ margin: '0.35rem 0 0', fontSize: '0.86rem', color: 'var(--text-secondary)' }}>
            {summary.attempted === 0
              ? 'Attempt questions in Practice or Timed Mock mode to populate your weak-pattern queue.'
              : 'All attempted patterns are currently at ≥ 75% accuracy. Great work — try Trap-Heavy mode next!'}
          </p>
        ) : (
          <div className="weak-chips">
            {summary.weakPatterns.map((r) => (
              <button
                key={r.pattern.id}
                type="button"
                className="btn btn-secondary"
                style={{ fontSize: '0.78rem', padding: '0.35rem 0.68rem' }}
                onClick={() => onPracticePattern(r.pattern.id)}
              >
                <strong>{r.pattern.id}</strong> · {r.correct}/{r.attempted} (
                {Math.round((r.correct / r.attempted) * 100)}%)
              </button>
            ))}
          </div>
        )}
      </section>

      <div>
        <h3 style={{ margin: '0 0 0.65rem', fontSize: '1rem' }}>
          Accuracy Breakdown by Pattern ({unit.patterns.length})
        </h3>
        <div tabIndex={0} role="region" aria-label="Pattern accuracy breakdown" className="table-wrapper">
          <table className="data-table">
            <thead>
              <tr>
                <th>
                  <button type="button" className="sort-btn" onClick={() => toggleSort('id')}>
                    Pattern <ArrowUpDown size={12} />
                  </button>
                </th>
                <th>Archetype</th>
                <th>
                  <button type="button" className="sort-btn" onClick={() => toggleSort('attempted')}>
                    Attempted <ArrowUpDown size={12} />
                  </button>
                </th>
                <th>
                  <button type="button" className="sort-btn" onClick={() => toggleSort('accuracy')}>
                    Accuracy <ArrowUpDown size={12} />
                  </button>
                </th>
                <th>
                  <button type="button" className="sort-btn" onClick={() => toggleSort('marks')}>
                    Marks <ArrowUpDown size={12} />
                  </button>
                </th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {sortedPatterns.map((row) => {
                const pct = row.attempted > 0 ? Math.round((row.correct / row.attempted) * 100) : null;
                const fillColor =
                  pct === null
                    ? 'var(--border-strong)'
                    : pct >= 75
                      ? 'var(--success)'
                      : pct >= 45
                        ? 'var(--warning)'
                        : 'var(--danger)';

                return (
                  <tr key={row.pattern.id}>
                    <th>
                      {row.pattern.id}
                      {row.pattern.underRepresented ? ' ★' : ''}
                    </th>
                    <td data-label="Archetype" style={{ maxInlineSize: '300px' }}>
                      <MathText text={row.pattern.title} inline />
                    </td>
                    <td data-label="Attempted" style={{ fontVariantNumeric: 'tabular-nums' }}>
                      {row.attempted} / {row.total}
                    </td>
                    <td data-label="Accuracy">
                      <div className="accuracy-bar">
                        <div className="accuracy-track">
                          <div
                            className="accuracy-fill"
                            style={{ width: `${pct ?? 0}%`, background: fillColor }}
                          />
                        </div>
                        <span style={{ minInlineSize: '2.5rem', fontVariantNumeric: 'tabular-nums', fontWeight: 700 }}>
                          {pct === null ? '—' : `${pct}%`}
                        </span>
                      </div>
                    </td>
                    <td data-label="Marks" style={{ fontVariantNumeric: 'tabular-nums' }}>
                      {formatScore(row.marks)} / {row.maxMarks}
                    </td>
                    <td data-label="Action">
                      <button
                        type="button"
                        className="btn btn-secondary"
                        style={{ padding: '0.28rem 0.62rem', fontSize: '0.76rem' }}
                        onClick={() => onPracticePattern(row.pattern.id)}
                      >
                        Practice
                      </button>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
