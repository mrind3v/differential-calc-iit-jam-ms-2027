import React, { useEffect, useRef, useState } from 'react';
import {
  AlertTriangle,
  BookmarkPlus,
  BookOpenCheck,
  CheckCircle2,
  ChevronDown,
  Eye,
  GitBranch,
  NotebookPen,
  X,
  Zap,
} from 'lucide-react';
import type { MistakeCategory, MistakeEntry, PatternMeta, Problem } from '../types/trainer';
import { formatAnswerSummary } from '../utils/grading';
import { MathText } from './MathText';

const MISTAKE_CATEGORIES: MistakeCategory[] = [
  'Trap / Edge Case',
  'Boundary / Domain',
  'Concept Gap',
  'Sign / Algebra Slip',
  'Misread Prompt',
  'Time Pressure',
];

interface SolutionDrawerProps {
  open: boolean;
  onClose: () => void;
  problem: Problem | null;
  pattern: PatternMeta | null;
  existingMistake?: MistakeEntry;
  onSaveMistake: (entry: {
    problem: Problem;
    category: MistakeCategory;
    note: string;
  }) => void;
}

export const SolutionDrawer: React.FC<SolutionDrawerProps> = ({
  open,
  onClose,
  problem,
  pattern,
  existingMistake,
  onSaveMistake,
}) => {
  const dialogRef = useRef<HTMLDialogElement>(null);
  const sheetRef = useRef<HTMLDivElement>(null);
  const [category, setCategory] = useState<MistakeCategory>('Trap / Edge Case');
  const [note, setNote] = useState('');
  const [savedMsg, setSavedMsg] = useState(false);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (open && !dialog.open) {
      dialog.showModal();
    } else if (!open && dialog.open) {
      dialog.close();
    }
  }, [open]);

  useEffect(() => {
    if (existingMistake) {
      setCategory(existingMistake.category);
      setNote(existingMistake.note);
    } else {
      setCategory('Trap / Edge Case');
      setNote('');
    }
    setSavedMsg(false);
  }, [problem?.id, existingMistake]);

  const handleBackdropClick = (e: React.MouseEvent<HTMLDialogElement>) => {
    if (sheetRef.current && !sheetRef.current.contains(e.target as Node)) {
      onClose();
    }
  };

  const handleSubmitMistake = (e: React.FormEvent) => {
    e.preventDefault();
    if (!problem) return;
    onSaveMistake({
      problem,
      category,
      note: note.trim() || `Review ${problem.patternId} (${problem.id})`,
    });
    setSavedMsg(true);
    window.setTimeout(() => setSavedMsg(false), 2000);
  };

  const fastSol = problem?.fastSolution ?? problem?.solution ?? '';
  const standardSol = problem?.standardSolution ?? '';
  const altList = problem?.alternativeApproaches ?? [];

  return (
    <dialog
      ref={dialogRef}
      className="Drawer"
      aria-labelledby="solution-drawer-title"
      onCancel={(e) => {
        e.preventDefault();
        onClose();
      }}
      onClick={handleBackdropClick}
    >
      <div ref={sheetRef} className="Drawer-sheet">
        <div className="drawer-header">
          <div>
            <h2 id="solution-drawer-title" className="drawer-title">
              {problem ? `Q${problem.number} · Solution & Revision Notes` : 'Solution'}
            </h2>
            {pattern && (
              <div style={{ fontSize: '0.77rem', color: 'var(--text-muted)' }}>
                {pattern.id} · {pattern.notesRefs}
                {pattern.underRepresented ? ' · ★ Under-represented Syllabus Topic' : ''}
              </div>
            )}
          </div>
          <button
            type="button"
            className="icon-btn"
            aria-label="Close solution drawer"
            autoFocus
            onClick={onClose}
          >
            <X size={18} />
          </button>
        </div>

        {problem && pattern && (
          <div className="drawer-body">
            <section className="drawer-section is-answer">
              <div className="drawer-section-label" style={{ color: 'var(--success)' }}>
                <CheckCircle2 size={14} aria-hidden="true" />
                Official Answer
              </div>
              <div style={{ fontSize: '1.1rem', fontWeight: 800 }}>
                {formatAnswerSummary(problem)}
              </div>
            </section>

            <section className="drawer-section is-fast">
              <div className="drawer-section-label" style={{ color: 'var(--brand)' }}>
                <Zap size={14} aria-hidden="true" />
                Fast Exam-Hall Solution (Readable Steps)
              </div>
              <MathText text={fastSol} className="solution-steps" breakLongEquations />
            </section>

            {standardSol && (
              <details open className="drawer-section is-standard solution-collapsible">
                <summary className="drawer-section-summary">
                  <span className="drawer-section-label">
                    <BookOpenCheck size={14} aria-hidden="true" />
                    Standard Step-by-Step Solution (Full Clarity)
                  </span>
                  <ChevronDown size={15} aria-hidden="true" />
                </summary>
                <div className="collapsible-body">
                  <MathText text={standardSol} className="solution-steps" breakLongEquations />
                </div>
              </details>
            )}

            {altList.length > 0 && (
              <section className="drawer-section is-alt">
                <div className="drawer-section-label">
                  <GitBranch size={14} aria-hidden="true" />
                  Other In-Syllabus Approaches (Brief)
                </div>
                <ul className="readable-list alt-approaches">
                  {altList.map((item, idx) => (
                    <li key={idx} className="readable-item">
                      <div className="list-item-body">
                        <MathText text={item} inline />
                      </div>
                    </li>
                  ))}
                </ul>
              </section>
            )}

            <section className="drawer-section is-trap">
              <div className="drawer-section-label" style={{ color: 'var(--danger)' }}>
                <AlertTriangle size={14} aria-hidden="true" />
                Common Mistake to Avoid
              </div>
              <MathText text={problem.commonMistake} className="solution-steps" />
            </section>

            <section className="drawer-section is-cue">
              <div className="drawer-section-label" style={{ color: 'var(--info)' }}>
                <Eye size={14} aria-hidden="true" />
                Spot It Fast Cue ({pattern.id})
              </div>
              <MathText text={pattern.spotItFast} className="solution-steps" />
              {pattern.notesShortcut && (
                <div className="cue-subblock">
                  <div className="cue-subtitle">Short Notes v2 Technique ({pattern.notesRefs})</div>
                  <MathText text={pattern.notesShortcut} className="solution-steps" />
                </div>
              )}
            </section>

            <section className="drawer-section">
              <div className="drawer-section-label">
                <AlertTriangle size={14} aria-hidden="true" />
                Pattern-Level Traps ({pattern.id})
              </div>
              <MathText text={pattern.primaryTraps} className="solution-steps" />
              <div style={{ fontSize: '0.77rem', color: 'var(--text-muted)', marginBlockStart: '0.3rem' }}>
                Mapped PYQs: <MathText text={pattern.pyqRefs} inline /> · Status: {pattern.syllabusStatus}
              </div>
            </section>

            <section className="drawer-section">
              <div className="drawer-section-label">
                <NotebookPen size={14} aria-hidden="true" />
                {existingMistake ? 'Update Mistake Log Entry' : 'Add to Persistent Mistake Log'}
              </div>
              <form className="mistake-form" onSubmit={handleSubmitMistake}>
                <label className="filter-label" htmlFor="mistake-category">
                  Error Category
                </label>
                <select
                  id="mistake-category"
                  className="filter-select"
                  value={category}
                  onChange={(e) => setCategory(e.target.value as MistakeCategory)}
                >
                  {MISTAKE_CATEGORIES.map((c) => (
                    <option key={c} value={c}>
                      {c}
                    </option>
                  ))}
                </select>
                <label className="filter-label" htmlFor="mistake-note">
                  Personal Revision Note
                </label>
                <textarea
                  id="mistake-note"
                  className="mistake-textarea"
                  placeholder="Write why you missed it or the trigger you'll remember in the exam hall..."
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                />
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                  <button type="submit" className="btn btn-primary">
                    <BookmarkPlus size={15} aria-hidden="true" />
                    {existingMistake ? 'Update Log' : 'Save to Mistake Log'}
                  </button>
                  {savedMsg && (
                    <span style={{ fontSize: '0.82rem', color: 'var(--success)', fontWeight: 600 }}>
                      Saved!
                    </span>
                  )}
                </div>
              </form>
            </section>
          </div>
        )}
      </div>
    </dialog>
  );
};
