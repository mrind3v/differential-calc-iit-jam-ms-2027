import React, { useMemo, useState } from 'react';
import {
  AlertTriangle,
  BookMarked,
  Compass,
  Eye,
  Lightbulb,
  Play,
} from 'lucide-react';
import type { AttemptRecord, UnitDataset } from '../types/trainer';
import { MathText } from './MathText';

interface PatternAuditViewProps {
  unit: UnitDataset;
  attempts: Record<string, AttemptRecord>;
  onPracticePattern: (patternId: string) => void;
}

type AuditFilter = 'ALL' | 'GAPS' | 'HIGH_YIELD';

export const PatternAuditView: React.FC<PatternAuditViewProps> = ({
  unit,
  attempts,
  onPracticePattern,
}) => {
  const [filter, setFilter] = useState<AuditFilter>('ALL');
  const [search, setSearch] = useState('');

  const patternStats = useMemo(() => {
    const map = new Map<string, { total: number; attempted: number; correct: number }>();
    for (const pat of unit.patterns) map.set(pat.id, { total: 0, attempted: 0, correct: 0 });
    for (const p of unit.problems) {
      const s = map.get(p.patternId);
      if (!s) continue;
      s.total += 1;
      const att = attempts[p.id];
      if (att) {
        s.attempted += 1;
        if (att.isCorrect) s.correct += 1;
      }
    }
    return map;
  }, [unit, attempts]);

  const underRepCount = useMemo(
    () => unit.patterns.filter((p) => p.underRepresented).length,
    [unit.patterns]
  );

  const visiblePatterns = useMemo(() => {
    const q = search.trim().toLowerCase();
    return unit.patterns.filter((pat) => {
      if (filter === 'GAPS' && !pat.underRepresented) return false;
      if (filter === 'HIGH_YIELD' && pat.underRepresented) return false;
      if (q) {
        const hay = `${pat.id} ${pat.title} ${pat.spotItFast} ${pat.notesShortcut} ${pat.primaryTraps} ${pat.notesRefs} ${pat.pyqRefs}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [unit.patterns, filter, search]);

  return (
    <div className="stack-lg">
      <div className="card" style={{ padding: '1.25rem 1.35rem' }}>
        <div className="section-header" style={{ marginBlockEnd: '0.4rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
            <Compass size={21} color="var(--brand)" aria-hidden="true" />
            <h2>Pattern Audit Guide ({unit.patterns.length} Archetypes)</h2>
          </div>
          <span className="badge badge-hybrid">
            ★ {underRepCount} Under-Represented 2027 Syllabus Gaps
          </span>
        </div>
        <p style={{ margin: '0 0 1rem', fontSize: '0.88rem', color: 'var(--text-secondary)' }}>
          {unit.sourceNote} Each card below gives expanded, step-by-step recognition cues, Short Notes v2 techniques, and trap checklists for the exam hall.
        </p>

        <div className="audit-toolbar">
          <div className="btn-row">
            <button
              type="button"
              className={`btn ${filter === 'ALL' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setFilter('ALL')}
            >
              All ({unit.patterns.length})
            </button>
            <button
              type="button"
              className={`btn ${filter === 'GAPS' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setFilter('GAPS')}
            >
              ★ Syllabus Gaps ({underRepCount})
            </button>
            <button
              type="button"
              className={`btn ${filter === 'HIGH_YIELD' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setFilter('HIGH_YIELD')}
            >
              Core &amp; High-Yield ({unit.patterns.length - underRepCount})
            </button>
          </div>
          <input
            type="search"
            aria-label="Search patterns"
            className="filter-input"
            style={{ maxInlineSize: '300px' }}
            placeholder="Search keyword, theorem, trap..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
      </div>

      <div className="audit-grid">
        {visiblePatterns.map((pat) => {
          const stat = patternStats.get(pat.id) ?? { total: 0, attempted: 0, correct: 0 };
          const pct = stat.attempted > 0 ? Math.round((stat.correct / stat.attempted) * 100) : null;

          return (
            <article key={pat.id} className="card audit-card">
              <header className="audit-card-header">
                <div style={{ minInlineSize: 0 }}>
                  <div className="q-badges" style={{ marginBlockEnd: '0.35rem' }}>
                    <span className="badge badge-pattern">{pat.id}</span>
                    {pat.underRepresented ? (
                      <span className="badge badge-hybrid">★ {pat.syllabusStatus}</span>
                    ) : (
                      <span className="badge badge-format">{pat.syllabusStatus}</span>
                    )}
                    <span className="badge badge-format">{pat.notesRefs}</span>
                    {pct !== null && (
                      <span
                        className={`badge ${
                          pct >= 75 ? 'badge-core' : pct >= 45 ? 'badge-hybrid' : 'badge-trap'
                        }`}
                      >
                        {stat.correct}/{stat.attempted} ({pct}%)
                      </span>
                    )}
                  </div>
                  <h3 className="audit-card-title">
                    <MathText text={pat.title} inline />
                  </h3>
                </div>
                <button
                  type="button"
                  className="btn btn-primary"
                  style={{ flexShrink: 0, padding: '0.42rem 0.78rem', fontSize: '0.8rem' }}
                  onClick={() => onPracticePattern(pat.id)}
                >
                  <Play size={13} aria-hidden="true" />
                  Practice ({stat.total} Q)
                </button>
              </header>

              <div className="audit-blocks">
                <section className="audit-block is-cue">
                  <div className="drawer-section-label" style={{ color: 'var(--info)' }}>
                    <Eye size={14} aria-hidden="true" />
                    Spot It Fast — Exam-Hall Triggers
                  </div>
                  <MathText text={pat.spotItFast} />
                </section>

                <section className="audit-block is-method">
                  <div className="drawer-section-label" style={{ color: 'var(--brand)' }}>
                    <Lightbulb size={14} aria-hidden="true" />
                    Short Notes v2 Technique &amp; Shortcuts ({pat.notesRefs})
                  </div>
                  <MathText text={pat.notesShortcut} />
                </section>

                <section className="audit-block is-trap">
                  <div className="drawer-section-label" style={{ color: 'var(--danger)' }}>
                    <AlertTriangle size={14} aria-hidden="true" />
                    Primary Traps &amp; Edge Cases to Watch
                  </div>
                  <MathText text={pat.primaryTraps} />
                </section>
              </div>

              <footer className="audit-card-footer">
                <BookMarked size={13} aria-hidden="true" />
                <span>
                  Mapped PYQs (2005–2025 PDF):{' '}
                  <strong>
                    <MathText text={pat.pyqRefs} inline />
                  </strong>
                </span>
              </footer>
            </article>
          );
        })}
      </div>

      {visiblePatterns.length === 0 && (
        <div className="card empty-state">
          <h3>No patterns match your filter</h3>
          <p style={{ margin: 0, fontSize: '0.88rem' }}>
            Clear the search query or switch back to All patterns.
          </p>
        </div>
      )}
    </div>
  );
};
