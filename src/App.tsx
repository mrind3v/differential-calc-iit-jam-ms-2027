import { useEffect, useMemo, useRef, useState } from 'react';
import { SearchX } from 'lucide-react';
import { getUnitById, UNITS } from './data/units';
import type {
  AppSettings,
  AppView,
  AttemptRecord,
  FilterState,
  MistakeCategory,
  MistakeEntry,
  MockResult,
  Problem,
  ThemePreference,
  UserResponse,
} from './types/trainer';
import { emptyResponseFor, gradeProblem, isResponseAnswered } from './utils/grading';
import { isButtonLike, isTypingTarget, mapOptionKey } from './utils/keyboard';
import { getWeakPatternIds } from './utils/mockGenerator';
import {
  exportFullBackup,
  loadAttempts,
  loadFlags,
  loadMistakes,
  loadMockHistory,
  loadSettings,
  saveAttempts,
  saveFlags,
  saveMistakes,
  saveMockHistory,
  saveSettings,
} from './utils/storage';
import { AnalyticsView } from './components/AnalyticsView';
import { FilterSidebar } from './components/FilterSidebar';
import { HeaderBar } from './components/HeaderBar';
import { MistakeLogView } from './components/MistakeLogView';
import { MockMode } from './components/MockMode';
import { PatternAuditView } from './components/PatternAuditView';
import { QuestionCard } from './components/QuestionCard';
import { ShortcutsModal } from './components/ShortcutsModal';
import { SolutionDrawer } from './components/SolutionDrawer';

const DEFAULT_FILTERS: FilterState = {
  patternId: 'ALL',
  format: 'ALL',
  difficulty: 'ALL',
  status: 'ALL',
  hybridOnly: false,
  underRepOnly: false,
  search: '',
};

const THEME_ORDER: ThemePreference[] = ['system', 'light', 'dark'];

export function App() {
  const [unitId, setUnitId] = useState(UNITS[0].id);
  const [activeView, setActiveView] = useState<AppView>('practice');
  const [filters, setFilters] = useState<FilterState>(DEFAULT_FILTERS);
  const [attempts, setAttempts] = useState<Record<string, AttemptRecord>>(() => loadAttempts());
  const [flags, setFlags] = useState<string[]>(() => loadFlags());
  const [mistakes, setMistakes] = useState<MistakeEntry[]>(() => loadMistakes());
  const [mockHistory, setMockHistory] = useState<MockResult[]>(() => loadMockHistory());
  const [settings, setSettings] = useState<AppSettings>(() => loadSettings());

  const [draftResponses, setDraftResponses] = useState<Record<string, UserResponse>>({});
  const [currentProblemId, setCurrentProblemId] = useState<string>(UNITS[0].problems[0].id);
  const [drawerProblemId, setDrawerProblemId] = useState<string | null>(null);
  const [shortcutsOpen, setShortcutsOpen] = useState(false);
  const [practiceCalcSignal, setPracticeCalcSignal] = useState(0);
  const [weakOnlyIds, setWeakOnlyIds] = useState<Set<string> | null>(null);
  const questionStartRef = useRef<number>(Date.now());

  const activeUnit = useMemo(() => getUnitById(unitId), [unitId]);
  const patternMap = useMemo(
    () => new Map(activeUnit.patterns.map((p) => [p.id, p])),
    [activeUnit]
  );
  const problemMap = useMemo(
    () => new Map(activeUnit.problems.map((p) => [p.id, p])),
    [activeUnit]
  );
  const flaggedSet = useMemo(() => new Set(flags), [flags]);

  // Persist to localStorage
  useEffect(() => saveAttempts(attempts), [attempts]);
  useEffect(() => saveFlags(flags), [flags]);
  useEffect(() => saveMistakes(mistakes), [mistakes]);
  useEffect(() => saveMockHistory(mockHistory), [mockHistory]);
  useEffect(() => saveSettings(settings), [settings]);

  // Cross-tab color-scheme sync (Modern Web Guidance)
  useEffect(() => {
    const onStorage = (e: StorageEvent) => {
      if (e.key === 'jam-ms-color-scheme') {
        const next: ThemePreference =
          e.newValue === 'light' || e.newValue === 'dark' ? e.newValue : 'system';
        setSettings((prev) => ({ ...prev, theme: next }));
      }
    };
    window.addEventListener('storage', onStorage);
    return () => window.removeEventListener('storage', onStorage);
  }, []);

  const filteredProblems = useMemo(() => {
    const q = filters.search.trim().toLowerCase();
    return activeUnit.problems.filter((p) => {
      if (weakOnlyIds && !weakOnlyIds.has(p.patternId)) return false;
      if (filters.patternId !== 'ALL' && p.patternId !== filters.patternId) return false;
      if (filters.format !== 'ALL' && p.format !== filters.format) return false;
      if (filters.difficulty !== 'ALL' && p.difficulty !== filters.difficulty) return false;
      if (filters.hybridOnly && !p.isHybridTwist) return false;
      if (filters.underRepOnly && !patternMap.get(p.patternId)?.underRepresented) return false;

      const att = attempts[p.id];
      if (filters.status === 'UNATTEMPTED' && att) return false;
      if (filters.status === 'CORRECT' && !att?.isCorrect) return false;
      if (filters.status === 'INCORRECT' && (!att || att.isCorrect)) return false;
      if (filters.status === 'FLAGGED' && !flaggedSet.has(p.id)) return false;

      if (q) {
        const pat = patternMap.get(p.patternId);
        const hay = `q${p.number} ${p.id} ${p.patternId} ${pat?.title ?? ''} ${p.statement}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [activeUnit.problems, attempts, filters, flaggedSet, patternMap, weakOnlyIds]);

  const currentProblem = useMemo(() => {
    const found = filteredProblems.find((p) => p.id === currentProblemId);
    return found ?? filteredProblems[0] ?? null;
  }, [filteredProblems, currentProblemId]);

  const currentIdx = currentProblem
    ? filteredProblems.findIndex((p) => p.id === currentProblem.id)
    : -1;

  useEffect(() => {
    questionStartRef.current = Date.now();
  }, [currentProblem?.id]);

  const unresolvedMistakeCount = useMemo(
    () =>
      mistakes.filter(
        (m) => m.unitId === activeUnit.id && problemMap.has(m.problemId) && !m.resolved
      ).length,
    [mistakes, activeUnit.id, problemMap]
  );

  const upsertMistake = ({
    problem,
    category,
    note,
  }: {
    problem: Problem;
    category: MistakeCategory;
    note: string;
  }) => {
    setMistakes((prev) => {
      const existing = prev.find((m) => m.problemId === problem.id);
      const now = new Date().toISOString();
      if (existing) {
        return prev.map((m) =>
          m.id === existing.id
            ? { ...m, category, note, resolved: false, updatedAt: now }
            : m
        );
      }
      const created: MistakeEntry = {
        id: `m-${problem.id}-${Date.now()}`,
        problemId: problem.id,
        problemNumber: problem.number,
        unitId: problem.unitId,
        patternId: problem.patternId,
        category,
        note,
        resolved: false,
        updatedAt: now,
      };
      return [created, ...prev];
    });
  };

  const handleCheckAnswer = () => {
    if (!currentProblem) return;
    const response =
      draftResponses[currentProblem.id] ?? emptyResponseFor(currentProblem);
    const elapsedSec = (Date.now() - questionStartRef.current) / 1000;
    const record = gradeProblem(
      currentProblem,
      response,
      elapsedSec,
      settings.negativeMarking
    );
    setAttempts((prev) => ({ ...prev, [currentProblem.id]: record }));

    // Auto-log wrong answers into Mistake Log if not already present
    if (!record.isCorrect) {
      setMistakes((prev) => {
        if (prev.some((m) => m.problemId === currentProblem.id)) return prev;
        return [
          {
            id: `m-${currentProblem.id}-${Date.now()}`,
            problemId: currentProblem.id,
            problemNumber: currentProblem.number,
            unitId: currentProblem.unitId,
            patternId: currentProblem.patternId,
            category:
              currentProblem.difficulty === 'Trap-Heavy'
                ? 'Trap / Edge Case'
                : 'Concept Gap',
            note: `Auto-logged after missed attempt.\n${currentProblem.commonMistake}`,
            resolved: false,
            updatedAt: new Date().toISOString(),
          },
          ...prev,
        ];
      });
    }
  };

  const handleClearCurrent = () => {
    if (!currentProblem) return;
    setDraftResponses((prev) => ({
      ...prev,
      [currentProblem.id]: emptyResponseFor(currentProblem),
    }));
    setAttempts((prev) => {
      const next = { ...prev };
      delete next[currentProblem.id];
      return next;
    });
  };

  const handleToggleFlag = (pid: string) => {
    setFlags((prev) =>
      prev.includes(pid) ? prev.filter((id) => id !== pid) : [...prev, pid]
    );
  };

  const handleResetFilters = () => {
    setFilters(DEFAULT_FILTERS);
    setWeakOnlyIds(null);
  };

  const handleCompleteMock = (result: MockResult) => {
    setMockHistory((prev) => [result, ...prev]);
    // Also merge graded mock attempts into main attempts tracker
    setAttempts((prev) => ({ ...prev, ...result.attempts }));
  };

  const handlePracticePattern = (patternId: string) => {
    setWeakOnlyIds(null);
    setFilters({ ...DEFAULT_FILTERS, patternId });
    const first = activeUnit.problems.find((p) => p.patternId === patternId);
    if (first) setCurrentProblemId(first.id);
    setActiveView('practice');
  };

  const handleDrillWeak = () => {
    const weak = getWeakPatternIds(activeUnit, attempts);
    if (weak.length === 0) return;
    setFilters(DEFAULT_FILTERS);
    setWeakOnlyIds(new Set(weak));
    const first = activeUnit.problems.find((p) => weak.includes(p.patternId));
    if (first) setCurrentProblemId(first.id);
    setActiveView('practice');
  };

  const handleJumpToProblem = (pid: string) => {
    setWeakOnlyIds(null);
    setFilters(DEFAULT_FILTERS);
    setCurrentProblemId(pid);
    setActiveView('practice');
  };

  const handleResetUnitProgress = () => {
    if (!window.confirm(`Reset all saved attempts and flags for ${activeUnit.title}?`)) return;
    const ids = new Set(activeUnit.problems.map((p) => p.id));
    setAttempts((prev) => {
      const next: Record<string, AttemptRecord> = {};
      for (const [k, v] of Object.entries(prev)) {
        if (!ids.has(k)) next[k] = v;
      }
      return next;
    });
    setFlags((prev) => prev.filter((id) => !ids.has(id)));
  };

  const drawerProblem = drawerProblemId ? problemMap.get(drawerProblemId) ?? null : null;
  const drawerPattern = drawerProblem ? patternMap.get(drawerProblem.patternId) ?? null : null;
  const existingDrawerMistake = drawerProblem
    ? mistakes.find((m) => m.problemId === drawerProblem.id)
    : undefined;

  // Global keyboard shortcuts (Practice + Help modal + Drawer S-toggle)
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const typing = isTypingTarget(e.target);

      if (e.key === '?' && !typing) {
        e.preventDefault();
        setShortcutsOpen((open) => !open);
        return;
      }

      if (shortcutsOpen) return;

      if (drawerProblem !== null) {
        if (e.key.toLowerCase() === 's' && !typing) {
          e.preventDefault();
          setDrawerProblemId(null);
        }
        return;
      }

      if (activeView !== 'practice' || !currentProblem || typing) return;

      const key = e.key.toLowerCase();
      if (key === 'n' || e.key === 'ArrowRight') {
        if (currentIdx >= 0 && currentIdx < filteredProblems.length - 1) {
          e.preventDefault();
          setCurrentProblemId(filteredProblems[currentIdx + 1].id);
        }
        return;
      }
      if (key === 'p' || e.key === 'ArrowLeft') {
        if (currentIdx > 0) {
          e.preventDefault();
          setCurrentProblemId(filteredProblems[currentIdx - 1].id);
        }
        return;
      }
      if (key === 'f') {
        e.preventDefault();
        handleToggleFlag(currentProblem.id);
        return;
      }
      if (key === 's') {
        e.preventDefault();
        setDrawerProblemId(currentProblem.id);
        return;
      }
      if (key === 'x') {
        const resp =
          draftResponses[currentProblem.id] ??
          attempts[currentProblem.id]?.response ??
          emptyResponseFor(currentProblem);
        if (isResponseAnswered(resp)) {
          e.preventDefault();
          handleClearCurrent();
        }
        return;
      }
      if (key === 'v') {
        if (currentProblem.format === 'NAT') {
          e.preventDefault();
          setPracticeCalcSignal((c) => c + 1);
        }
        return;
      }

      const opt = mapOptionKey(e.key);
      if (opt && (currentProblem.format === 'MCQ' || currentProblem.format === 'MSQ')) {
        e.preventDefault();
        if (currentProblem.format === 'MCQ') {
          setDraftResponses((prev) => ({
            ...prev,
            [currentProblem.id]: { type: 'MCQ', value: opt },
          }));
        } else {
          const curResp =
            draftResponses[currentProblem.id] ??
            attempts[currentProblem.id]?.response ??
            emptyResponseFor(currentProblem);
          const prevVals = curResp.type === 'MSQ' ? curResp.value : [];
          const nextVals = prevVals.includes(opt)
            ? prevVals.filter((k) => k !== opt)
            : [...prevVals, opt].sort();
          setDraftResponses((prev) => ({
            ...prev,
            [currentProblem.id]: { type: 'MSQ', value: nextVals },
          }));
        }
        return;
      }

      if (e.key === 'Enter' && !isButtonLike(e.target)) {
        const resp =
          draftResponses[currentProblem.id] ??
          attempts[currentProblem.id]?.response ??
          emptyResponseFor(currentProblem);
        if (isResponseAnswered(resp)) {
          e.preventDefault();
          handleCheckAnswer();
        }
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  return (
    <div className="app-shell">
      <HeaderBar
        units={UNITS}
        activeUnit={activeUnit}
        onSelectUnit={(nextId) => {
          setUnitId(nextId);
          setFilters(DEFAULT_FILTERS);
          setWeakOnlyIds(null);
          setCurrentProblemId(getUnitById(nextId).problems[0].id);
        }}
        activeView={activeView}
        onChangeView={setActiveView}
        settings={settings}
        onToggleNegativeMarking={() =>
          setSettings((prev) => ({ ...prev, negativeMarking: !prev.negativeMarking }))
        }
        onCycleTheme={() =>
          setSettings((prev) => {
            const idx = THEME_ORDER.indexOf(prev.theme);
            return { ...prev, theme: THEME_ORDER[(idx + 1) % THEME_ORDER.length] };
          })
        }
        onOpenShortcuts={() => setShortcutsOpen(true)}
        unresolvedMistakeCount={unresolvedMistakeCount}
      />

      <main className="main-container">
        {activeView === 'practice' && (
          <div className="practice-layout">
            <FilterSidebar
              unit={activeUnit}
              filters={filters}
              onChangeFilters={(next) => {
                setWeakOnlyIds(null);
                setFilters(next);
              }}
              onResetFilters={handleResetFilters}
              filteredProblems={filteredProblems}
              currentProblemId={currentProblem?.id ?? null}
              onSelectProblem={(pid) => setCurrentProblemId(pid)}
              attempts={attempts}
              flaggedSet={flaggedSet}
            />

            <section className="practice-main" aria-label="Practice question stage">
              {weakOnlyIds && (
                <div
                  className="feedback-banner is-incorrect"
                  style={{ padding: '0.6rem 0.95rem' }}
                >
                  <span>
                    <strong>Weak-Pattern Drill Active:</strong> {[...weakOnlyIds].join(', ')}
                  </span>
                  <button
                    type="button"
                    className="btn btn-secondary"
                    style={{ padding: '0.25rem 0.6rem', fontSize: '0.76rem' }}
                    onClick={() => setWeakOnlyIds(null)}
                  >
                    Exit Drill
                  </button>
                </div>
              )}

              {currentProblem ? (
                <QuestionCard
                  problem={currentProblem}
                  pattern={patternMap.get(currentProblem.patternId)!}
                  response={
                    draftResponses[currentProblem.id] ??
                    attempts[currentProblem.id]?.response ??
                    emptyResponseFor(currentProblem)
                  }
                  onChangeResponse={(next) =>
                    setDraftResponses((prev) => ({
                      ...prev,
                      [currentProblem.id]: next,
                    }))
                  }
                  attempt={attempts[currentProblem.id]}
                  negativeMarking={settings.negativeMarking}
                  isFlagged={flaggedSet.has(currentProblem.id)}
                  onToggleFlag={() => handleToggleFlag(currentProblem.id)}
                  onCheckAnswer={handleCheckAnswer}
                  onClearResponse={handleClearCurrent}
                  onOpenSolution={() => setDrawerProblemId(currentProblem.id)}
                  onPrev={() =>
                    currentIdx > 0 &&
                    setCurrentProblemId(filteredProblems[currentIdx - 1].id)
                  }
                  onNext={() =>
                    currentIdx < filteredProblems.length - 1 &&
                    setCurrentProblemId(filteredProblems[currentIdx + 1].id)
                  }
                  hasPrev={currentIdx > 0}
                  hasNext={currentIdx >= 0 && currentIdx < filteredProblems.length - 1}
                  calcToggleSignal={practiceCalcSignal}
                />
              ) : (
                <div className="card empty-state">
                  <SearchX size={34} color="var(--text-muted)" aria-hidden="true" />
                  <h3>No questions match your current filters</h3>
                  <p style={{ margin: '0 0 1rem', fontSize: '0.88rem' }}>
                    Clear search or adjust the pattern, format, difficulty, or status filter.
                  </p>
                  <button
                    type="button"
                    className="btn btn-primary"
                    onClick={handleResetFilters}
                  >
                    Reset All Filters
                  </button>
                </div>
              )}
            </section>
          </div>
        )}

        {activeView === 'mock' && (
          <MockMode
            unit={activeUnit}
            attempts={attempts}
            negativeMarking={settings.negativeMarking}
            mockHistory={mockHistory}
            onCompleteMock={handleCompleteMock}
            onOpenSolution={(pid) => setDrawerProblemId(pid)}
            shortcutsDisabled={shortcutsOpen || drawerProblem !== null}
          />
        )}

        {activeView === 'audit' && (
          <PatternAuditView
            unit={activeUnit}
            attempts={attempts}
            onPracticePattern={handlePracticePattern}
          />
        )}

        {activeView === 'analytics' && (
          <AnalyticsView
            unit={activeUnit}
            attempts={attempts}
            negativeMarking={settings.negativeMarking}
            onPracticePattern={handlePracticePattern}
            onDrillWeak={handleDrillWeak}
            onExportBackup={() =>
              exportFullBackup({ attempts, flags, mistakes, mockHistory })
            }
            onResetUnitProgress={handleResetUnitProgress}
          />
        )}

        {activeView === 'mistakes' && (
          <MistakeLogView
            unit={activeUnit}
            mistakes={mistakes}
            onToggleResolved={(id) =>
              setMistakes((prev) =>
                prev.map((m) =>
                  m.id === id
                    ? { ...m, resolved: !m.resolved, updatedAt: new Date().toISOString() }
                    : m
                )
              )
            }
            onDeleteMistake={(id) =>
              setMistakes((prev) => prev.filter((m) => m.id !== id))
            }
            onJumpToProblem={handleJumpToProblem}
            onImportMistakes={(incoming) => {
              setMistakes((prev) => {
                const byPid = new Map(prev.map((m) => [m.problemId, m]));
                for (const item of incoming) {
                  if (item && item.problemId) byPid.set(item.problemId, item);
                }
                return [...byPid.values()];
              });
            }}
          />
        )}
      </main>

      <ShortcutsModal open={shortcutsOpen} onClose={() => setShortcutsOpen(false)} />

      <SolutionDrawer
        open={drawerProblem !== null}
        onClose={() => setDrawerProblemId(null)}
        problem={drawerProblem}
        pattern={drawerPattern}
        existingMistake={existingDrawerMistake}
        onSaveMistake={upsertMistake}
      />
    </div>
  );
}

export default App;
