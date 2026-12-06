/* Avadesh Mock Test — SSC CGL 2026 Tier 2 Official CBT Engine (Bilingual HI/EN + DEST) */
(() => {
  'use strict';

  const STORAGE_KEYS = {
    MOCKS: 'avadesh_custom_mocks_v1',
    HISTORY: 'avadesh_mock_history_v1',
    BOOKMARKS: 'avadesh_mock_bookmarks_v1',
    THEME: 'avadesh_theme_v1',
    LANG: 'avadesh_lang_v1',
    PROFILE: 'avadesh_candidate_profile_v1',
    ACTIVE_SESSION: 'avadesh_active_exam_session_v1'
  };

  const I18N = {
    hi: {
      app_subtitle: 'SSC CGL 2026 • Tier 2 (Paper-I) Official CBT',
      install_app: '📲 Install App',
      stat_mocks: 'उपलब्ध Mocks',
      stat_attempts: 'Attempted Tests',
      stat_best: 'Best Score',
      stat_acc: 'Avg Accuracy',
      tab_mocks: '📝 Mock Tests',
      tab_dest: '⌨️ DEST Typing (15m)',
      tab_studio: '✨ New Mock / Prompt Studio',
      tab_revision: '🧮 Formula & Shortcuts',
      tab_history: '📊 History',
      tab_bookmarks: '🔖 Bookmarks',
      mocks_heading: 'Full-Length Mock Tests (150 Q • 450 Marks)',
      add_mock: '➕ Add Mock (PDF / JSON)',
      dest_title: 'DEST Typing Qualifying Module (15 Minutes)',
      dest_sub: 'SSC CGL Tier 2 मानक: 15 मिनट में लगभग 2000 Key Depressions (लगभग 27–35 WPM, उच्च शुद्धता के साथ)।',
      dest_reset: '↻ New Passage / Reset',
      history_heading: 'पिछले Mock Attempts का विवरण',
      clear_history: 'Clear History',
      bookmarks_heading: 'Saved / Bookmarked Questions',
      back: '← वापस',
      inst_heading: 'सामान्य निर्देश (SSC CGL 2026 Tier 2 – Paper-I)',
      inst_sub: 'कृपया परीक्षा शुरू करने से पहले निम्नलिखित पैटर्न और नियमों को ध्यान से पढ़ें:',
      th_section: 'Section / Subject',
      th_questions: 'Questions',
      th_marks: 'Marks',
      th_time: 'Time',
      rule_1: 'प्रत्येक सही उत्तर के लिए <strong>+3 अंक</strong> मिलेंगे और प्रत्येक गलत उत्तर के लिए <strong>-1 अंक</strong> काटा जाएगा।',
      rule_2: 'अनुत्तरित (Unattempted) प्रश्नों के लिए कोई अंक नहीं कटेगा (0 अंक)।',
      rule_3: 'परीक्षा के दौरान Answer Key नहीं दिखेगी। Submit करने के बाद पूरा Score, Accuracy, Topic Analysis और Solutions मिलेंगे।',
      rule_4: '<strong>Real Exam Mode:</strong> प्रत्येक Section का अलग Timer चलेगा; समय समाप्त होने पर अगला Section अपने आप खुल जाएगा।',
      mode_strict: '🔒 Real Exam Mode (Strict Sectional Timer)',
      mode_practice: '🔓 Practice Mode (Free Section Switching)',
      agree_text: 'मैंने सभी निर्देश पढ़ लिए हैं और मैं परीक्षा शुरू करने के लिए तैयार हूँ।',
      start_btn: 'परीक्षा शुरू करें (Start Mock Test)',
      time_left: 'Time Left:',
      mark_review: 'Mark for Review & Next',
      clear_resp: 'Clear Response',
      prev_q: '← Previous',
      save_next: 'Save & Next →',
      leg_ans: 'Answered',
      leg_not_ans: 'Not Answered',
      leg_not_vis: 'Not Visited',
      leg_marked: 'Marked',
      leg_ans_marked: 'Ans & Marked for Review',
      next_sec: 'Next Section →',
      submit_test: 'Submit Exam',
      modal_title: 'Exam Summary — Submit Confirmation',
      modal_sub: 'अंतिम रूप से Submit करने से पहले प्रत्येक Section की स्थिति जांच लें:',
      modal_cancel: 'वापस परीक्षा में जाएँ',
      modal_confirm: 'Yes, Submit Final Test',
      dashboard_btn: '← Dashboard',
      print_report: '🖨️ Print / Save PDF',
      sec_perf: '📊 Subject-wise Performance',
      topic_perf: '🎯 Topic-wise Analysis & Weak Areas',
      topic_hint: 'जिन Topics में Accuracy 60% से कम है, उन्हें अगले Mock से पहले revise करें।',
      diff_perf: '⚡ Difficulty & Time Performance',
      sol_heading: '📖 Detailed Solutions & Review'
    },
    en: {
      app_subtitle: 'SSC CGL 2026 • Tier 2 (Paper-I) Official CBT',
      install_app: '📲 Install App',
      stat_mocks: 'Available Mocks',
      stat_attempts: 'Attempted Tests',
      stat_best: 'Best Score',
      stat_acc: 'Avg Accuracy',
      tab_mocks: '📝 Mock Tests',
      tab_dest: '⌨️ DEST Typing (15m)',
      tab_studio: '✨ New Mock / Prompt Studio',
      tab_revision: '🧮 Formula & Shortcuts',
      tab_history: '📊 History',
      tab_bookmarks: '🔖 Bookmarks',
      mocks_heading: 'Full-Length Mock Tests (150 Q • 450 Marks)',
      add_mock: '➕ Add Mock (PDF / JSON)',
      dest_title: 'DEST Typing Qualifying Module (15 Minutes)',
      dest_sub: 'SSC CGL Tier 2 Standard: ~2000 Key Depressions in 15 minutes (~27–35 WPM with high accuracy).',
      dest_reset: '↻ New Passage / Reset',
      history_heading: 'Previous Mock Attempts',
      clear_history: 'Clear History',
      bookmarks_heading: 'Saved / Bookmarked Questions',
      back: '← Back',
      inst_heading: 'General Instructions (SSC CGL 2026 Tier 2 – Paper-I)',
      inst_sub: 'Please read the exam pattern and instructions carefully before starting:',
      th_section: 'Section / Subject',
      th_questions: 'Questions',
      th_marks: 'Marks',
      th_time: 'Time',
      rule_1: 'Each correct answer awards <strong>+3 marks</strong> and each wrong answer deducts <strong>-1 mark</strong>.',
      rule_2: 'No marks will be deducted for unattempted questions (0 marks).',
      rule_3: 'Answer key is hidden during the exam. Detailed Score, Accuracy, Topic Analysis, and Solutions appear after submission.',
      rule_4: '<strong>Real Exam Mode:</strong> Each section has a strict timer; the test automatically moves to the next section when time expires.',
      mode_strict: '🔒 Real Exam Mode (Strict Sectional Timer)',
      mode_practice: '🔓 Practice Mode (Free Section Switching)',
      agree_text: 'I have read and understood all instructions and am ready to begin the examination.',
      start_btn: 'Start Mock Test →',
      time_left: 'Time Left:',
      mark_review: 'Mark for Review & Next',
      clear_resp: 'Clear Response',
      prev_q: '← Previous',
      save_next: 'Save & Next →',
      leg_ans: 'Answered',
      leg_not_ans: 'Not Answered',
      leg_not_vis: 'Not Visited',
      leg_marked: 'Marked',
      leg_ans_marked: 'Ans & Marked for Review',
      next_sec: 'Next Section →',
      submit_test: 'Submit Exam',
      modal_title: 'Exam Summary — Submit Confirmation',
      modal_sub: 'Review your section-wise attempt summary before final submission:',
      modal_cancel: 'Return to Exam',
      modal_confirm: 'Yes, Submit Final Test',
      dashboard_btn: '← Dashboard',
      print_report: '🖨️ Print / Save PDF',
      sec_perf: '📊 Subject-wise Performance',
      topic_perf: '🎯 Topic-wise Analysis & Weak Areas',
      topic_hint: 'Revise topics where your accuracy is below 60% before the next mock.',
      diff_perf: '⚡ Difficulty & Time Performance',
      sol_heading: '📖 Detailed Solutions & Review'
    }
  };

  const DEST_PARAGRAPHS = [
    'Digital governance has transformed public service delivery across India by reducing paperwork and improving transparency. Citizens can now access certificates, tax portals, and grievance redressal systems from remote villages using mobile connectivity. Sustained investment in cybersecurity and digital literacy remains essential so every section of society benefits equally from technological progress.',
    'Economic resilience depends on balanced growth across agriculture, manufacturing, and services. Modern supply chains require reliable infrastructure, skilled human capital, and transparent regulatory frameworks. When small enterprises gain timely access to credit and technology, employment generation accelerates and regional disparities gradually narrow.',
    'Public financial management relies on disciplined budgeting, accurate revenue forecasting, and timely audit mechanisms. Statutory bodies examine government expenditure to ensure that allocated funds achieve measurable outcomes for welfare schemes. Transparent procurement portals have significantly reduced delays and strengthened institutional accountability across departments.',
    'Environmental sustainability demands coordinated action between central agencies, state governments, and local municipalities. Expanding renewable energy capacity, restoring urban wetlands, and enforcing industrial emission standards are critical for climate adaptation. Public participation in waste segregation and water conservation further multiplies the impact of policy initiatives.',
    'Modern agricultural reforms aim to raise farmer incomes through crop diversification, micro-irrigation, and direct market linkages. Cold storage networks and digital commodity exchanges help minimize post-harvest losses during peak seasons. Timely dissemination of weather advisories empowers rural households to manage climate risks effectively.',
    'India has achieved remarkable milestones in space exploration through indigenous launch vehicles and cost-effective satellite missions. Earth observation satellites support disaster management, urban planning, and precision mapping across diverse terrains. Collaboration between public research institutions and private startups continues to expand technological frontiers.',
    'Effective urban planning requires integrated public transport, affordable housing, and dedicated green corridors. Metro rail networks and electric buses help decongest arterial roads while lowering vehicular emissions. Smart traffic management systems use real-time data to improve commuter safety and reduce daily travel times.',
    'The judicial and administrative machinery plays a foundational role in upholding constitutional values and protecting citizen rights. Digitization of court records and online case tracking have improved procedural efficiency and reduced compliance burdens. Continuous capacity building ensures that public institutions respond fairly and promptly to emerging challenges.',
    'Higher education and vocational training must align closely with evolving industry requirements in data analytics, clean energy, and advanced manufacturing. Practical internships and research fellowships bridge the gap between theoretical knowledge and workplace readiness. Equitable access to quality learning resources remains vital for demographic dividend realization.',
    'Global trade dynamics increasingly reward economies that maintain high quality standards, efficient logistics, and predictable customs procedures. Simplified documentation and single-window clearance portals enable domestic exporters to integrate into international value chains. Strategic investments in port modernization further enhance national competitiveness.'
  ];

  window.AVADESH_MOCKS = window.AVADESH_MOCKS || [];

  const state = {
    lang: 'hi',
    profile: null,
    mocks: [],
    activeMock: null,
    examMode: 'strict',
    currentSecIdx: 0,
    currentQIdx: 0,
    answers: {},
    statuses: {},
    qTimers: {},
    secTimers: [],
    timerInterval: null,
    lastResult: null,
    solFilter: 'all',
    solSecFilter: 'all',
    deferredPrompt: null,
    destText: '',
    destSec: 900,
    destBackspaces: 0,
    destRunning: false,
    destInterval: null
  };

  const $ = (id) => document.getElementById(id);
  const esc = (str) => String(str ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

  function showView(viewId) {
    document.querySelectorAll('.view').forEach((v) => v.classList.remove('active'));
    $(viewId).classList.add('active');
    window.scrollTo(0, 0);
  }

  function loadJSON(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function saveJSON(key, val) {
    try {
      localStorage.setItem(key, JSON.stringify(val));
    } catch (e) {
      console.warn('Storage error:', e);
    }
  }

  function formatMMSS(sec) {
    const m = String(Math.floor(sec / 60)).padStart(2, '0');
    const s = String(sec % 60).padStart(2, '0');
    return `${m}:${s}`;
  }

  // ==================== BILINGUAL HELPERS ====================
  function getQText(q) {
    return state.lang === 'en' && q.question_en ? q.question_en : q.question;
  }

  function getQOptions(q) {
    return state.lang === 'en' && Array.isArray(q.options_en) ? q.options_en : q.options;
  }

  function getQExplanation(q) {
    return state.lang === 'en' && q.explanation_en ? q.explanation_en : q.explanation;
  }

  function applyLanguageUI() {
    const dict = I18N[state.lang] || I18N.hi;
    document.documentElement.lang = state.lang;
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (dict[key] !== undefined) el.innerHTML = dict[key];
    });
    const nextLabel = state.lang === 'hi' ? 'English' : 'हिन्दी';
    document.querySelectorAll('.lang-label').forEach((el) => {
      el.textContent = nextLabel;
    });
    const destInput = $('dest-input');
    if (destInput) {
      destInput.placeholder = state.lang === 'en'
        ? 'Start typing here (the 15-minute timer will start automatically)...'
        : 'यहाँ टाइप करना शुरू करें (टाइमर अपने आप शुरू होगा)...';
    }
  }

  function toggleLanguage() {
    state.lang = state.lang === 'hi' ? 'en' : 'hi';
    localStorage.setItem(STORAGE_KEYS.LANG, state.lang);
    applyLanguageUI();
    if ($('view-exam').classList.contains('active')) {
      renderQuestion();
    } else if ($('view-result').classList.contains('active') && state.lastResult) {
      renderResultView();
    } else {
      renderDashboard();
      renderBookmarks();
    }
  }

  // ==================== INIT ====================
  function init() {
    state.lang = localStorage.getItem(STORAGE_KEYS.LANG) || 'hi';
    initTheme();
    initPWA();
    loadAllMocks();
    bindEvents();
    applyLanguageUI();
    initProfile();
    initDEST();
    initStudio();
    renderDashboard();
    checkResumeSession();
  }

  function initTheme() {
    const saved = localStorage.getItem(STORAGE_KEYS.THEME) || 'light';
    document.documentElement.setAttribute('data-theme', saved);
    $('btn-theme-toggle').textContent = saved === 'dark' ? '☀️' : '🌙';
  }

  function initPWA() {
    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.register('./sw.js').catch(() => {});
    }
    window.addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault();
      state.deferredPrompt = e;
      $('btn-install-pwa').classList.remove('hidden');
    });
    $('btn-install-pwa').addEventListener('click', async () => {
      if (!state.deferredPrompt) return;
      state.deferredPrompt.prompt();
      await state.deferredPrompt.userChoice;
      state.deferredPrompt = null;
      $('btn-install-pwa').classList.add('hidden');
    });
  }

  function loadAllMocks() {
    const custom = loadJSON(STORAGE_KEYS.MOCKS, []);
    const map = new Map();
    [...window.AVADESH_MOCKS, ...custom].forEach((m) => {
      if (m && m.id && Array.isArray(m.sections)) map.set(m.id, m);
    });
    state.mocks = Array.from(map.values());
  }

  // ==================== EVENTS ====================
  function bindEvents() {
    $('btn-lang-toggle').addEventListener('click', toggleLanguage);
    document.querySelectorAll('.js-lang-toggle').forEach((b) => b.addEventListener('click', toggleLanguage));

    $('btn-theme-toggle').addEventListener('click', () => {
      const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', cur);
      localStorage.setItem(STORAGE_KEYS.THEME, cur);
      $('btn-theme-toggle').textContent = cur === 'dark' ? '☀️' : '🌙';
    });

    document.querySelectorAll('.tab-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach((b) => b.classList.remove('active'));
        document.querySelectorAll('.tab-panel').forEach((p) => p.classList.remove('active'));
        btn.classList.add('active');
        $(`tab-${btn.dataset.tab}`).classList.add('active');
        if (btn.dataset.tab === 'history') renderHistory();
        if (btn.dataset.tab === 'bookmarks') renderBookmarks();
      });
    });

    $('input-import-mock').addEventListener('change', handleFileImport);
    $('btn-clear-history').addEventListener('click', () => {
      if (confirm(state.lang === 'en' ? 'Clear all mock history?' : 'क्या आप सारा Mock History हटाना चाहते हैं?')) {
        saveJSON(STORAGE_KEYS.HISTORY, []);
        renderDashboard();
        renderHistory();
      }
    });

    $('btn-back-dashboard').addEventListener('click', () => showView('view-dashboard'));
    $('chk-agree').addEventListener('change', (e) => { $('btn-start-exam').disabled = !e.target.checked; });
    $('btn-start-exam').addEventListener('click', startExam);

    $('btn-toggle-palette').addEventListener('click', () => $('palette-pane').classList.add('open'));
    $('btn-close-palette').addEventListener('click', () => $('palette-pane').classList.remove('open'));
    $('btn-prev-q').addEventListener('click', () => navigateQuestion(-1));
    $('btn-save-next').addEventListener('click', saveAndNext);
    $('btn-mark-review').addEventListener('click', markForReviewAndNext);
    $('btn-clear-resp').addEventListener('click', clearResponse);
    $('btn-bookmark-q').addEventListener('click', toggleBookmarkCurrent);
    $('btn-submit-section').addEventListener('click', handleNextSectionClick);
    $('btn-finish-exam').addEventListener('click', openSubmitModal);
    $('btn-cancel-submit').addEventListener('click', () => $('submit-modal').classList.add('hidden'));
    $('btn-confirm-submit').addEventListener('click', () => {
      $('submit-modal').classList.add('hidden');
      finishExam();
    });

    $('btn-result-home').addEventListener('click', () => {
      renderDashboard();
      showView('view-dashboard');
    });
    $('btn-print-report').addEventListener('click', () => window.print());

    document.querySelectorAll('#solution-filters .pill').forEach((pill) => {
      pill.addEventListener('click', () => {
        document.querySelectorAll('#solution-filters .pill').forEach((p) => p.classList.remove('active'));
        pill.classList.add('active');
        state.solFilter = pill.dataset.filter;
        renderSolutions();
      });
    });

    // Keyboard shortcuts during live CBT exam
    document.addEventListener('keydown', (e) => {
      if (!$('view-exam').classList.contains('active') || !$('submit-modal').classList.contains('hidden')) return;
      if (['1', '2', '3', '4'].includes(e.key)) {
        selectOption(Number(e.key) - 1);
      } else if (e.key === 'ArrowRight') {
        saveAndNext();
      } else if (e.key === 'ArrowLeft') {
        navigateQuestion(-1);
      } else if (e.key.toLowerCase() === 'm') {
        markForReviewAndNext();
      }
    });
  }

  // ==================== CANDIDATE PROFILE & ONBOARDING ====================
  function initProfile() {
    const saved = loadJSON(STORAGE_KEYS.PROFILE, null);
    if (!saved || !saved.name) {
      $('onboarding-modal').classList.remove('hidden');
    } else {
      state.profile = saved;
      applyProfileUI();
    }
    $('btn-edit-profile').addEventListener('click', () => {
      if (state.profile) {
        $('ob-name').value = state.profile.name || '';
        $('ob-age').value = state.profile.age || '';
        $('ob-prep').value = state.profile.prep || 'Intermediate (3–9 Months)';
        $('ob-date').value = state.profile.targetDate || '2026-12-20';
      }
      $('onboarding-modal').classList.remove('hidden');
    });
    $('btn-save-profile').addEventListener('click', saveProfile);
  }

  function saveProfile() {
    const name = ($('ob-name').value || '').trim();
    const age = ($('ob-age').value || '').trim();
    if (!name || !age) {
      alert(state.lang === 'en' ? 'Please enter your Name and Age.' : 'कृपया अपना नाम और उम्र दर्ज करें।');
      return;
    }
    const existing = loadJSON(STORAGE_KEYS.PROFILE, null);
    const rollNo = existing?.rollNo || ('2201' + String(Math.floor(100000 + Math.random() * 900000)));
    state.profile = {
      name,
      age,
      prep: $('ob-prep').value,
      targetDate: $('ob-date').value,
      rollNo
    };
    saveJSON(STORAGE_KEYS.PROFILE, state.profile);
    applyProfileUI();
    $('onboarding-modal').classList.add('hidden');
  }

  function applyProfileUI() {
    const p = state.profile || { name: 'Candidate', rollNo: '2201048921' };
    $('nav-user-name').textContent = p.name;
    $('palette-user-name').textContent = p.name;
    $('palette-user-roll').textContent = `Roll No: ${p.rollNo} • SSC CGL 2026`;
    $('palette-user-avatar').textContent = (p.name[0] || 'A').toUpperCase();
  }

  // ==================== PERSISTENT EXAM AUTO-SAVE & RESUME ====================
  function saveActiveSession() {
    if (!state.activeMock || !$('view-exam').classList.contains('active')) return;
    saveJSON(STORAGE_KEYS.ACTIVE_SESSION, {
      mockId: state.activeMock.id,
      examMode: state.examMode,
      currentSecIdx: state.currentSecIdx,
      currentQIdx: state.currentQIdx,
      answers: state.answers,
      statuses: state.statuses,
      qTimers: state.qTimers,
      secTimers: state.secTimers,
      savedAt: new Date().toLocaleTimeString()
    });
  }

  function checkResumeSession() {
    const sess = loadJSON(STORAGE_KEYS.ACTIVE_SESSION, null);
    if (!sess || !sess.mockId) return;
    const mock = state.mocks.find((m) => m.id === sess.mockId);
    if (!mock) return;
    const ansCount = Object.keys(sess.answers || {}).length;
    $('resume-mock-title').textContent = `⏸️ ${mock.title}`;
    $('resume-mock-meta').textContent = `Section ${sess.currentSecIdx + 1}/5 • ${ansCount} Answered • Saved at ${sess.savedAt}`;
    $('resume-banner').classList.remove('hidden');

    $('btn-resume-mock').onclick = () => {
      state.activeMock = mock;
      state.examMode = sess.examMode || 'strict';
      state.currentSecIdx = sess.currentSecIdx || 0;
      state.currentQIdx = sess.currentQIdx || 0;
      state.answers = sess.answers || {};
      state.statuses = sess.statuses || {};
      state.qTimers = sess.qTimers || {};
      state.secTimers = sess.secTimers || mock.sections.map((s) => (s.timeMin || 30) * 60);
      $('exam-mock-name').textContent = mock.title;
      $('exam-mode-badge').textContent = state.examMode === 'strict' ? 'Real Exam Mode' : 'Practice Mode';
      $('resume-banner').classList.add('hidden');
      renderExamSectionTabs();
      renderQuestion();
      renderPalette();
      startTimer();
      showView('view-exam');
    };

    $('btn-discard-resume').onclick = () => {
      localStorage.removeItem(STORAGE_KEYS.ACTIVE_SESSION);
      $('resume-banner').classList.add('hidden');
    };
  }

  // ==================== DEST TYPING MODULE (Dynamic ~2000 Keystrokes) ====================
  function generateDESTPassage() {
    const pool = [...DEST_PARAGRAPHS];
    for (let i = pool.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [pool[i], pool[j]] = [pool[j], pool[i]];
    }
    let text = '';
    for (const para of pool) {
      if ((text + ' ' + para).length > 2250 && text.length >= 1850) break;
      text = text ? `${text} ${para}` : para;
    }
    state.destText = text;
    $('dest-passage').textContent = text;
    $('dest-target-len').textContent = text.length;
  }

  function initDEST() {
    generateDESTPassage();
    $('dest-input').addEventListener('keydown', (e) => {
      if (e.key === 'Backspace') state.destBackspaces++;
    });
    $('dest-input').addEventListener('input', handleDESTInput);
    $('btn-dest-reset').addEventListener('click', () => {
      clearInterval(state.destInterval);
      state.destRunning = false;
      state.destSec = 900;
      state.destBackspaces = 0;
      generateDESTPassage();
      $('dest-input').value = '';
      $('dest-input').disabled = false;
      $('dest-timer').textContent = '15:00';
      $('dest-wpm').textContent = '0';
      $('dest-keys').textContent = '0 / 2000';
      $('dest-err').textContent = '0%';
      $('dest-acc').textContent = '100%';
      $('dest-bksp').textContent = '0';
      $('dest-status-badge').className = 'badge badge-gray';
      $('dest-status-badge').textContent = 'Ready';
    });
  }

  function handleDESTInput() {
    if (!state.destRunning) {
      state.destRunning = true;
      state.destInterval = setInterval(() => {
        if (state.destSec > 0) {
          state.destSec--;
          $('dest-timer').textContent = formatMMSS(state.destSec);
          updateDESTStats();
        } else {
          clearInterval(state.destInterval);
          $('dest-input').disabled = true;
        }
      }, 1000);
    }
    updateDESTStats();
  }

  function updateDESTStats() {
    const typed = $('dest-input').value;
    const target = state.destText;
    const keys = typed.length;
    let correct = 0;
    for (let i = 0; i < Math.min(typed.length, target.length); i++) {
      if (typed[i] === target[i]) correct++;
    }
    const acc = keys ? Math.round((correct / keys) * 100) : 100;
    const errPct = keys ? ((1 - correct / keys) * 100).toFixed(1) : '0.0';
    const elapsedMin = Math.max((900 - state.destSec) / 60, 1 / 60);
    const wpm = Math.round((keys / 5) / elapsedMin);
    $('dest-keys').textContent = `${keys} / 2000`;
    $('dest-err').textContent = `${errPct}%`;
    $('dest-acc').textContent = `${acc}%`;
    $('dest-wpm').textContent = wpm;
    $('dest-bksp').textContent = state.destBackspaces;
    const badge = $('dest-status-badge');
    if (Number(errPct) <= 20) {
      badge.className = 'badge badge-green';
      badge.textContent = keys >= 1750 ? 'Qualified Zone' : 'On Track';
    } else {
      badge.className = 'badge badge-red';
      badge.textContent = 'High Error (>20%)';
    }
  }

  // ==================== NEW MOCK / MASTER PROMPT STUDIO ====================
  function initStudio() {
    $('btn-gen-prompt').addEventListener('click', generateMasterPrompt);
    $('btn-copy-prompt').addEventListener('click', async () => {
      const txt = $('studio-prompt-out').value;
      if (!txt) generateMasterPrompt();
      try {
        await navigator.clipboard.writeText($('studio-prompt-out').value);
        $('prompt-copy-msg').textContent = '✅ Prompt Copied!';
        setTimeout(() => { $('prompt-copy-msg').textContent = ''; }, 2500);
      } catch {
        $('studio-prompt-out').select();
        document.execCommand('copy');
        $('prompt-copy-msg').textContent = '✅ Selected & Copied!';
      }
    });
    $('btn-import-pasted-json').addEventListener('click', importPastedJSON);
    $('btn-download-sample-json').addEventListener('click', () => {
      if (!state.mocks.length) return;
      const blob = new Blob([JSON.stringify(state.mocks[0], null, 2)], { type: 'application/json' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'ssc_cgl_2026_mock_template.json';
      a.click();
    });
    generateMasterPrompt();
  }

  function generateMasterPrompt() {
    const num = Number($('studio-mock-num').value) || 2;
    const pad = String(num).padStart(2, '0');
    const diff = $('studio-difficulty').value;
    const focus = $('studio-focus').value;

    const prompt = `You are an expert SSC CGL Tier 2 (Paper-I) Exam Setter. Create a COMPLETE, ZERO-ERROR, 150-Question Full-Length Mock Test #${num} strictly in valid JSON format matching the schema below.

=== MANDATORY SSC CGL 2026 TIER 2 MASTER SPECIFICATION ===
1. Total Questions: EXACTLY 150 (450 Marks, +3 / -1, 135 Minutes):
   - Section 1 ("maths"): Mathematical Abilities — EXACTLY 30 questions (30 min). Must cover Arithmetic (multi-concept), Number System, Algebra, Geometry, Mensuration, Trigonometry + Heights & Distances, Statistics (Mean, Median, Mode, Standard Deviation), Probability, and Data Interpretation (HTML <table>).
   - Section 2 ("reasoning"): Reasoning & General Intelligence — EXACTLY 30 questions (30 min). Give priority weightage to Sitting Arrangement (4-5 Qs with 100% unique consistent clues), Critical Thinking (4 Qs), Equality/Inequality (3 Qs), Analytical Reasoning (4 Qs), plus Syllogism, Coding-Decoding, Series, Analogy, Classification, Venn Diagram, Non-Verbal/Spatial/Dice/Paper-Folding, Emotional & Social Intelligence.
   - Section 3 ("english"): English Language & Comprehension — EXACTLY 45 questions (40 min). Actual English questions: Spot the Error, Sentence Improvement, Fill in the Blanks, Synonyms/Antonyms, One-Word Substitution, Idioms, Active/Passive Voice, Direct/Indirect Speech, Para Jumbles, Cloze Test, Reading Comprehension.
   - Section 4 ("ga"): General Awareness — EXACTLY 25 questions (20 min). History, Polity, Geography, Economy, Physics/Chemistry/Biology, Static GK, Current Affairs.
   - Section 5 ("computer"): Computer Knowledge — EXACTLY 20 questions (15 min). Architecture, Memory, OS, Networking/OSI/Ports, Cyber Security, MS Word/Excel/PowerPoint shortcuts & functions.

2. Difficulty & Quality Rules:
   - Difficulty: ${diff}
   - Extra Topic Focus: ${focus}
   - High Level ≠ Irrelevant Difficulty: Strict SSC CGL Tier 2 PYQ-oriented framing. NO CAT/Banking-only puzzles, NO trivial Tier-1 school questions.
   - ZERO MATH OR LOGIC ERRORS: Double-check every calculation and every puzzle constraint so there is ONLY ONE unambiguous correct option among the 4 options.
   - Language: Provide BOTH Hindi ("question", "options", "explanation") AND English ("question_en", "options_en", "explanation_en") for sections 1, 2, 4, 5 (Section 3 English uses "question", "options", "explanation" in English).

3. STRICT OUTPUT FORMAT (Return ONLY valid JSON, no markdown prose):
{
  "id": "ssc_cgl_2026_t2_mock_${pad}",
  "title": "SSC CGL 2026 Tier 2 — Full Mock Test ${pad}",
  "description": "150 Questions • 450 Marks • 135 Min | Tier 2 PYQ-Oriented Paper",
  "sections": [
    {
      "id": "maths",
      "name": "Mathematical Abilities",
      "timeMin": 30,
      "questions": [
        {
          "id": "m1",
          "topic": "Statistics",
          "difficulty": "Moderate",
          "question": "Hindi question text...",
          "question_en": "English question text...",
          "options": ["Opt A", "Opt B", "Opt C", "Opt D"],
          "options_en": ["Opt A EN", "Opt B EN", "Opt C EN", "Opt D EN"],
          "answer": 0,
          "explanation": "Hindi step-by-step solution...",
          "explanation_en": "English step-by-step solution..."
        }
      ]
    },
    { "id": "reasoning", "name": "Reasoning & General Intelligence", "timeMin": 30, "questions": [] },
    { "id": "english", "name": "English Language & Comprehension", "timeMin": 40, "questions": [] },
    { "id": "ga", "name": "General Awareness", "timeMin": 20, "questions": [] },
    { "id": "computer", "name": "Computer Knowledge", "timeMin": 15, "questions": [] }
  ]
}`;
    $('studio-prompt-out').value = prompt;
  }

  function importPastedJSON() {
    const msgEl = $('studio-import-msg');
    msgEl.classList.remove('hidden', 'error');
    try {
      let raw = ($('studio-json-in').value || '').trim();
      raw = raw.replace(/^```json\s*/i, '').replace(/```$/i, '').trim();
      const parsed = JSON.parse(raw);
      if (!validateMock(parsed)) throw new Error('Invalid Mock JSON structure.');
      const custom = loadJSON(STORAGE_KEYS.MOCKS, []);
      upsertMock(custom, parsed);
      saveJSON(STORAGE_KEYS.MOCKS, custom);
      loadAllMocks();
      renderDashboard();
      const totalQ = parsed.sections.reduce((s, sec) => s + sec.questions.length, 0);
      msgEl.textContent = `✅ "${parsed.title}" (${totalQ} Q) successfully added to Mock Tests!`;
      $('studio-json-in').value = '';
    } catch (err) {
      msgEl.classList.add('error');
      msgEl.textContent = `❌ ${err.message}`;
    }
  }

  // ==================== FILE IMPORT ====================
  async function handleFileImport(e) {
    const files = Array.from(e.target.files || []);
    if (!files.length) return;
    const statusEl = $('import-status');
    statusEl.classList.remove('hidden', 'error');
    statusEl.textContent = state.lang === 'en' ? 'Processing file...' : 'फाइल प्रोसेस हो रही है...';

    let added = 0;
    const custom = loadJSON(STORAGE_KEYS.MOCKS, []);

    for (const file of files) {
      try {
        if (file.name.toLowerCase().endsWith('.json')) {
          const parsed = JSON.parse(await file.text());
          const list = Array.isArray(parsed) ? parsed : [parsed];
          for (const m of list) {
            if (validateMock(m)) { upsertMock(custom, m); added++; }
          }
        } else if (file.name.toLowerCase().endsWith('.pdf')) {
          const mock = await parseMockPDF(file);
          if (mock && validateMock(mock)) { upsertMock(custom, mock); added++; }
        }
      } catch (err) {
        statusEl.classList.add('error');
        statusEl.textContent = `❌ Error (${file.name}): ${err.message}`;
        e.target.value = '';
        return;
      }
    }

    saveJSON(STORAGE_KEYS.MOCKS, custom);
    loadAllMocks();
    renderDashboard();
    statusEl.textContent = `✅ ${added} Mock Test added successfully!`;
    e.target.value = '';
  }

  function upsertMock(list, mock) {
    const idx = list.findIndex((x) => x.id === mock.id);
    if (idx >= 0) list[idx] = mock;
    else list.push(mock);
  }

  function validateMock(m) {
    return m && m.id && m.title && Array.isArray(m.sections) && m.sections.length > 0;
  }

  async function parseMockPDF(file) {
    const buf = await file.arrayBuffer();
    const rawStr = new TextDecoder('latin1').decode(buf);
    const markerStart = 'AVADESH_MOCK_B64_START:';
    const markerEnd = ':AVADESH_MOCK_B64_END';
    const sIdx = rawStr.indexOf(markerStart);
    if (sIdx !== -1) {
      const eIdx = rawStr.indexOf(markerEnd, sIdx);
      if (eIdx !== -1) {
        const b64 = rawStr.slice(sIdx + markerStart.length, eIdx).replace(/\s+/g, '');
        const jsonBytes = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
        return JSON.parse(new TextDecoder('utf-8').decode(jsonBytes));
      }
    }
    throw new Error('This PDF is not in Avadesh Standardized Mock format.');
  }

  // ==================== DASHBOARD ====================
  function renderDashboard() {
    const history = loadJSON(STORAGE_KEYS.HISTORY, []);
    $('stat-total-mocks').textContent = state.mocks.length;
    $('stat-attempts').textContent = history.length;
    const best = history.reduce((max, h) => Math.max(max, h.score), 0);
    const avgAcc = history.length ? Math.round(history.reduce((s, h) => s + h.accuracy, 0) / history.length) : 0;
    $('stat-best-score').textContent = `${best} / 450`;
    $('stat-avg-accuracy').textContent = `${avgAcc}%`;

    const grid = $('mock-list');
    if (!state.mocks.length) {
      grid.innerHTML = '<div class="card">No mocks available.</div>';
      return;
    }

    grid.innerHTML = state.mocks.map((m) => {
      const totalQ = m.sections.reduce((s, sec) => s + sec.questions.length, 0);
      const totalMarks = totalQ * 3;
      const attempts = history.filter((h) => h.mockId === m.id);
      const lastAttempt = attempts[0];
      return `
        <div class="mock-card">
          <div class="mock-card-top">
            <h3>${esc(m.title)}</h3>
            <span class="badge ${attempts.length ? 'badge-green' : 'badge-blue'}">
              ${attempts.length ? `Attempted (${attempts.length})` : 'New'}
            </span>
          </div>
          <p class="muted small">${esc(m.description || 'SSC CGL 2026 Tier 2 Paper-I Full Length Mock')}</p>
          <div class="mock-meta">
            <span>📝 ${totalQ} Questions</span>
            <span>🏆 ${totalMarks} Marks</span>
            <span>⏱️ 135 Min</span>
          </div>
          ${lastAttempt ? `<div class="small muted">Last Score: <b>${lastAttempt.score}/${totalMarks}</b> (${lastAttempt.accuracy}% Acc)</div>` : ''}
          <div class="mock-card-actions">
            <button class="btn btn-primary btn-block" onclick="window.__openMock('${esc(m.id)}')">Start Mock Test →</button>
          </div>
        </div>
      `;
    }).join('');
  }

  window.__openMock = (mockId) => {
    const mock = state.mocks.find((m) => m.id === mockId);
    if (!mock) return;
    state.activeMock = mock;
    $('inst-mock-title').textContent = mock.title;
    $('chk-agree').checked = false;
    $('btn-start-exam').disabled = true;
    showView('view-instructions');
  };

  // ==================== EXAM ENGINE ====================
  function flattenQuestions(mock) {
    const list = [];
    mock.sections.forEach((sec, sIdx) => {
      sec.questions.forEach((q, qIdx) => {
        list.push({ ...q, secIdx: sIdx, secId: sec.id, secName: sec.name, localIdx: qIdx });
      });
    });
    return list;
  }

  function startExam() {
    const mock = state.activeMock;
    if (!mock) return;

    state.examMode = document.querySelector('input[name="exam-mode"]:checked').value;
    state.currentSecIdx = 0;
    state.currentQIdx = 0;
    state.answers = {};
    state.statuses = {};
    state.qTimers = {};
    state.secTimers = mock.sections.map((s) => (s.timeMin || 30) * 60);

    $('exam-mock-name').textContent = mock.title;
    $('exam-mode-badge').textContent = state.examMode === 'strict' ? 'Real Exam Mode' : 'Practice Mode';

    markVisited(0, 0);
    renderExamSectionTabs();
    renderQuestion();
    renderPalette();
    startTimer();
    showView('view-exam');
  }

  function getGlobalIdx(secIdx, qIdx) {
    let idx = 0;
    for (let i = 0; i < secIdx; i++) idx += state.activeMock.sections[i].questions.length;
    return idx + qIdx;
  }

  function markVisited(secIdx, qIdx) {
    const gIdx = getGlobalIdx(secIdx, qIdx);
    if (!state.statuses[gIdx] || state.statuses[gIdx] === 'not-visited') {
      state.statuses[gIdx] = 'not-answered';
    }
  }

  function startTimer() {
    clearInterval(state.timerInterval);
    updateTimerDisplay();
    state.timerInterval = setInterval(() => {
      const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
      state.qTimers[gIdx] = (state.qTimers[gIdx] || 0) + 1;
      $('q-spent-timer').textContent = formatMMSS(state.qTimers[gIdx]);

      if (state.secTimers[state.currentSecIdx] > 0) {
        state.secTimers[state.currentSecIdx]--;
        updateTimerDisplay();
        if (state.secTimers[state.currentSecIdx] % 2 === 0) saveActiveSession();
      } else {
        if (state.currentSecIdx < state.activeMock.sections.length - 1) {
          switchSection(state.currentSecIdx + 1, true);
        } else {
          clearInterval(state.timerInterval);
          finishExam();
        }
      }
    }, 1000);
  }

  function updateTimerDisplay() {
    const sec = state.secTimers[state.currentSecIdx] || 0;
    const el = $('section-timer');
    el.textContent = formatMMSS(sec);
    el.classList.toggle('danger', sec <= 60);
  }

  function renderExamSectionTabs() {
    const bar = $('exam-section-tabs');
    bar.innerHTML = state.activeMock.sections.map((sec, idx) => {
      const isActive = idx === state.currentSecIdx;
      const isLocked = state.examMode === 'strict' && idx !== state.currentSecIdx;
      return `
        <button class="sec-pill ${isActive ? 'active' : ''} ${isLocked ? 'locked' : ''}"
                data-sec="${idx}" ${isLocked ? 'disabled' : ''}>
          ${esc(sec.name)} (${sec.questions.length})
        </button>
      `;
    }).join('');
    bar.querySelectorAll('.sec-pill:not(:disabled)').forEach((btn) => {
      btn.addEventListener('click', () => switchSection(Number(btn.dataset.sec), false));
    });
  }

  function switchSection(secIdx, forced) {
    if (!forced && state.examMode === 'strict' && secIdx !== state.currentSecIdx) return;
    state.currentSecIdx = secIdx;
    state.currentQIdx = 0;
    markVisited(secIdx, 0);
    renderExamSectionTabs();
    renderQuestion();
    renderPalette();
    updateTimerDisplay();
  }

  function selectOption(optIdx) {
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
    state.answers[gIdx] = optIdx;
    state.statuses[gIdx] = (state.statuses[gIdx] === 'marked' || state.statuses[gIdx] === 'ans-marked')
      ? 'ans-marked'
      : 'answered';
    renderQuestion();
    renderPalette();
    saveActiveSession();
  }

  function renderQuestion() {
    const sec = state.activeMock.sections[state.currentSecIdx];
    const q = sec.questions[state.currentQIdx];
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);

    $('q-number-label').textContent = state.lang === 'en'
      ? `Question No. ${state.currentQIdx + 1} / ${sec.questions.length}`
      : `प्रश्न ${state.currentQIdx + 1} / ${sec.questions.length}`;
    $('q-topic-label').textContent = `${q.topic || sec.name} • ${q.difficulty || 'Moderate'}`;
    $('q-spent-timer').textContent = formatMMSS(state.qTimers[gIdx] || 0);
    $('q-text-container').innerHTML = formatQuestionHTML(getQText(q));

    const bookmarks = loadJSON(STORAGE_KEYS.BOOKMARKS, {});
    const bKey = `${state.activeMock.id}_${q.id || gIdx}`;
    $('btn-bookmark-q').textContent = bookmarks[bKey] ? '🔖 Saved' : '🔖';

    const selected = state.answers[gIdx];
    const keys = ['A', 'B', 'C', 'D'];
    const opts = getQOptions(q);
    $('q-options-container').innerHTML = opts.map((opt, idx) => `
      <div class="option-item ${selected === idx ? 'selected' : ''}" data-opt="${idx}">
        <span class="option-key">${keys[idx]}</span>
        <span>${esc(opt)}</span>
      </div>
    `).join('');

    $('q-options-container').querySelectorAll('.option-item').forEach((el) => {
      el.addEventListener('click', () => selectOption(Number(el.dataset.opt)));
    });

    $('btn-prev-q').disabled = state.currentQIdx === 0;
    const isLastSec = state.currentSecIdx === state.activeMock.sections.length - 1;
    $('btn-submit-section').textContent = isLastSec
      ? (state.lang === 'en' ? 'Review & Submit' : 'अंतिम समीक्षा')
      : (state.lang === 'en' ? 'Next Section →' : 'अगला Section →');
  }

  function formatQuestionHTML(text) {
    if (String(text).includes('<table')) return text;
    return esc(text);
  }

  function navigateQuestion(delta) {
    const sec = state.activeMock.sections[state.currentSecIdx];
    const next = state.currentQIdx + delta;
    if (next >= 0 && next < sec.questions.length) {
      state.currentQIdx = next;
      markVisited(state.currentSecIdx, next);
      renderQuestion();
      renderPalette();
    }
  }

  function saveAndNext() {
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
    state.statuses[gIdx] = (state.answers[gIdx] !== undefined && state.answers[gIdx] !== null) ? 'answered' : 'not-answered';
    const sec = state.activeMock.sections[state.currentSecIdx];
    if (state.currentQIdx < sec.questions.length - 1) navigateQuestion(1);
    else renderPalette();
  }

  function markForReviewAndNext() {
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
    const hasAns = state.answers[gIdx] !== undefined && state.answers[gIdx] !== null;
    state.statuses[gIdx] = hasAns ? 'ans-marked' : 'marked';
    const sec = state.activeMock.sections[state.currentSecIdx];
    if (state.currentQIdx < sec.questions.length - 1) navigateQuestion(1);
    else renderPalette();
  }

  function clearResponse() {
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
    delete state.answers[gIdx];
    state.statuses[gIdx] = 'not-answered';
    renderQuestion();
    renderPalette();
    saveActiveSession();
  }

  function handleNextSectionClick() {
    if (state.currentSecIdx < state.activeMock.sections.length - 1) {
      const msg = state.examMode === 'strict'
        ? (state.lang === 'en' ? 'In Real Exam Mode you cannot return to this section. Proceed?' : 'Real Exam Mode में अगले Section पर जाने के बाद आप वापस नहीं आ पाएंगे। आगे बढ़ें?')
        : (state.lang === 'en' ? 'Move to next section?' : 'अगले Section पर जाएँ?');
      if (confirm(msg)) switchSection(state.currentSecIdx + 1, true);
    } else {
      openSubmitModal();
    }
  }

  function openSubmitModal() {
    const rows = state.activeMock.sections.map((sec, sIdx) => {
      let ans = 0, notAns = 0, marked = 0, notVis = 0;
      sec.questions.forEach((_, qIdx) => {
        const st = state.statuses[getGlobalIdx(sIdx, qIdx)] || 'not-visited';
        if (st === 'answered' || st === 'ans-marked') ans++;
        else if (st === 'not-answered') notAns++;
        else if (st === 'marked') marked++;
        else notVis++;
      });
      return `<tr><td>${esc(sec.name)}</td><td>${sec.questions.length}</td><td style="color:var(--success)">${ans}</td><td style="color:var(--danger)">${notAns}</td><td style="color:var(--purple)">${marked}</td><td>${notVis}</td></tr>`;
    }).join('');
    $('submit-summary-table').innerHTML = `
      <thead><tr><th>Section</th><th>Total</th><th>Answered</th><th>Not Ans</th><th>Marked</th><th>Not Visited</th></tr></thead>
      <tbody>${rows}</tbody>
    `;
    $('submit-modal').classList.remove('hidden');
  }

  function renderPalette() {
    const sec = state.activeMock.sections[state.currentSecIdx];
    $('palette-section-title').textContent = `${sec.name} (${sec.questions.length} Q)`;

    const counts = { answered: 0, 'not-answered': 0, 'not-visited': 0, marked: 0, 'ans-marked': 0 };
    const buttons = sec.questions.map((_, qIdx) => {
      const gIdx = getGlobalIdx(state.currentSecIdx, qIdx);
      const st = state.statuses[gIdx] || 'not-visited';
      counts[st] = (counts[st] || 0) + 1;
      return `<button class="p-btn ${st} ${qIdx === state.currentQIdx ? 'current' : ''}" data-q="${qIdx}">${qIdx + 1}</button>`;
    }).join('');

    $('palette-grid').innerHTML = buttons;
    $('cnt-answered').textContent = counts.answered;
    $('cnt-not-answered').textContent = counts['not-answered'];
    $('cnt-not-visited').textContent = counts['not-visited'];
    $('cnt-marked').textContent = counts.marked;
    $('cnt-ans-marked').textContent = counts['ans-marked'];

    $('palette-grid').querySelectorAll('.p-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.currentQIdx = Number(btn.dataset.q);
        markVisited(state.currentSecIdx, state.currentQIdx);
        renderQuestion();
        renderPalette();
        $('palette-pane').classList.remove('open');
      });
    });
  }

  function toggleBookmarkCurrent() {
    const sec = state.activeMock.sections[state.currentSecIdx];
    const q = sec.questions[state.currentQIdx];
    const gIdx = getGlobalIdx(state.currentSecIdx, state.currentQIdx);
    const bKey = `${state.activeMock.id}_${q.id || gIdx}`;
    const bookmarks = loadJSON(STORAGE_KEYS.BOOKMARKS, {});
    if (bookmarks[bKey]) delete bookmarks[bKey];
    else bookmarks[bKey] = { mockTitle: state.activeMock.title, secName: sec.name, ...q };
    saveJSON(STORAGE_KEYS.BOOKMARKS, bookmarks);
    renderQuestion();
  }

  // ==================== EVALUATION & ANALYSIS ====================
  function finishExam() {
    clearInterval(state.timerInterval);
    localStorage.removeItem(STORAGE_KEYS.ACTIVE_SESSION);
    const mock = state.activeMock;
    const flat = flattenQuestions(mock);

    let totalCorrect = 0, totalWrong = 0, totalUnattempted = 0, totalSecSpent = 0;
    const subjectStats = mock.sections.map((s) => ({
      id: s.id, name: s.name, total: s.questions.length, correct: 0, wrong: 0, unattempted: 0, score: 0, maxScore: s.questions.length * 3, timeSec: 0
    }));
    const topicStats = {};
    const diffStats = { Easy: { t: 0, c: 0, w: 0 }, Moderate: { t: 0, c: 0, w: 0 }, Difficult: { t: 0, c: 0, w: 0 } };

    const details = flat.map((q, gIdx) => {
      const picked = state.answers[gIdx];
      const isAttempted = picked !== undefined && picked !== null;
      const isCorrect = isAttempted && picked === q.answer;
      const secStat = subjectStats[q.secIdx];
      const spent = state.qTimers[gIdx] || 0;
      totalSecSpent += spent;
      secStat.timeSec += spent;

      const topic = q.topic || q.secName;
      if (!topicStats[topic]) topicStats[topic] = { total: 0, correct: 0, wrong: 0, attempted: 0 };
      topicStats[topic].total++;

      const diff = diffStats[q.difficulty] ? q.difficulty : 'Moderate';
      diffStats[diff].t++;

      if (!isAttempted) {
        totalUnattempted++;
        secStat.unattempted++;
      } else if (isCorrect) {
        totalCorrect++;
        secStat.correct++;
        secStat.score += 3;
        topicStats[topic].correct++;
        topicStats[topic].attempted++;
        diffStats[diff].c++;
      } else {
        totalWrong++;
        secStat.wrong++;
        secStat.score -= 1;
        topicStats[topic].wrong++;
        topicStats[topic].attempted++;
        diffStats[diff].w++;
      }
      return { ...q, gIdx, picked, isAttempted, isCorrect, spent };
    });

    const totalScore = totalCorrect * 3 - totalWrong;
    const maxScore = flat.length * 3;
    const attempted = totalCorrect + totalWrong;
    const accuracy = attempted ? Math.round((totalCorrect / attempted) * 100) : 0;

    state.lastResult = {
      mockId: mock.id, mockTitle: mock.title, date: new Date().toLocaleString(),
      score: totalScore, maxScore, correct: totalCorrect, wrong: totalWrong,
      unattempted: totalUnattempted, negativeMarks: totalWrong, accuracy,
      totalSecSpent, subjectStats, topicStats, diffStats, details
    };

    const history = loadJSON(STORAGE_KEYS.HISTORY, []);
    history.unshift({
      mockId: mock.id, mockTitle: mock.title, date: state.lastResult.date,
      score: totalScore, maxScore, accuracy, correct: totalCorrect, wrong: totalWrong
    });
    saveJSON(STORAGE_KEYS.HISTORY, history.slice(0, 50));

    renderResultView();
    showView('view-result');
  }

  function renderResultView() {
    const r = state.lastResult;
    $('result-mock-title').textContent = `${r.mockTitle} — Analysis`;

    $('result-summary-cards').innerHTML = `
      <div class="stat-card"><span class="stat-label">Total Score</span><strong class="stat-value">${r.score} / ${r.maxScore}</strong></div>
      <div class="stat-card"><span class="stat-label">Accuracy</span><strong class="stat-value">${r.accuracy}%</strong></div>
      <div class="stat-card"><span class="stat-label">Correct / Wrong</span><strong class="stat-value" style="color:var(--success)">${r.correct}</strong> / <strong style="color:var(--danger)">${r.wrong}</strong></div>
      <div class="stat-card"><span class="stat-label">Negative Marks Lost</span><strong class="stat-value" style="color:var(--danger)">-${r.negativeMarks}</strong></div>
    `;

    $('result-subject-table').innerHTML = `
      <thead><tr><th>Subject</th><th>Total</th><th>Correct</th><th>Wrong</th><th>Time</th><th>Score</th><th>Accuracy</th></tr></thead>
      <tbody>
        ${r.subjectStats.map((s) => {
          const att = s.correct + s.wrong;
          const acc = att ? Math.round((s.correct / att) * 100) : 0;
          return `<tr>
            <td><strong>${esc(s.name)}</strong></td>
            <td>${s.total}</td>
            <td style="color:var(--success)">${s.correct}</td>
            <td style="color:var(--danger)">${s.wrong}</td>
            <td>${formatMMSS(s.timeSec)}</td>
            <td><strong>${s.score} / ${s.maxScore}</strong></td>
            <td>${acc}%</td>
          </tr>`;
        }).join('')}
      </tbody>
    `;

    const topics = Object.entries(r.topicStats).sort((a, b) => (a[1].correct / a[1].total) - (b[1].correct / b[1].total));
    $('result-topic-analysis').innerHTML = topics.map(([name, st]) => {
      const pct = st.total ? Math.round((st.correct / st.total) * 100) : 0;
      const color = pct >= 70 ? 'var(--success)' : pct >= 45 ? 'var(--warning)' : 'var(--danger)';
      return `
        <div class="bar-row">
          <div class="bar-row-top"><span>${esc(name)}</span><span>${st.correct}/${st.total} (${pct}%)</span></div>
          <div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${color}"></div></div>
        </div>
      `;
    }).join('');

    $('result-difficulty-analysis').innerHTML = Object.entries(r.diffStats).map(([lvl, st]) => {
      const pct = st.t ? Math.round((st.c / st.t) * 100) : 0;
      const color = lvl === 'Easy' ? 'var(--success)' : lvl === 'Moderate' ? 'var(--primary)' : 'var(--purple)';
      return `
        <div class="bar-row">
          <div class="bar-row-top"><span>${lvl}</span><span>${st.c}/${st.t} Correct (${st.w} Wrong)</span></div>
          <div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${color}"></div></div>
        </div>
      `;
    }).join('');

    const slowest = [...r.details].sort((a, b) => b.spent - a.spent).slice(0, 3).filter((x) => x.spent > 0);
    const avgTime = r.details.length ? Math.round(r.totalSecSpent / r.details.length) : 0;
    $('result-time-analysis').innerHTML = `<strong>⏱️ Time Insights:</strong> Avg ${avgTime}s / question` +
      (slowest.length ? `<br/>Slowest: ${slowest.map((q) => `Q${q.gIdx + 1} (${q.spent}s)`).join(', ')}` : '');

    const weakTopics = topics.filter(([, st]) => st.total > 0 && (st.correct / st.total) < 0.6).slice(0, 6).map(([t]) => t);
    $('result-recommendations').innerHTML = weakTopics.length
      ? `<strong>📌 Focus Topics:</strong> ${weakTopics.map(esc).join(', ')}`
      : `<strong>🎉 Great!</strong> Strong performance across all topics.`;

    const secBar = $('solution-section-filters');
    secBar.innerHTML = `<button class="pill active" data-sec="all">All Sections</button>` +
      r.subjectStats.map((s) => `<button class="pill" data-sec="${esc(s.id)}">${esc(s.name)}</button>`).join('');
    secBar.querySelectorAll('.pill').forEach((p) => {
      p.addEventListener('click', () => {
        secBar.querySelectorAll('.pill').forEach((x) => x.classList.remove('active'));
        p.classList.add('active');
        state.solSecFilter = p.dataset.sec;
        renderSolutions();
      });
    });

    renderSolutions();
  }

  function renderSolutions() {
    const r = state.lastResult;
    const bookmarks = loadJSON(STORAGE_KEYS.BOOKMARKS, {});
    const keys = ['A', 'B', 'C', 'D'];

    const filtered = r.details.filter((q) => {
      if (state.solSecFilter !== 'all' && q.secId !== state.solSecFilter) return false;
      if (state.solFilter === 'wrong') return q.isAttempted && !q.isCorrect;
      if (state.solFilter === 'correct') return q.isCorrect;
      if (state.solFilter === 'unattempted') return !q.isAttempted;
      if (state.solFilter === 'bookmarked') return !!bookmarks[`${r.mockId}_${q.id || q.gIdx}`];
      return true;
    });

    if (!filtered.length) {
      $('result-solutions-list').innerHTML = '<p class="muted">No questions in this filter.</p>';
      return;
    }

    $('result-solutions-list').innerHTML = filtered.map((q) => {
      const statusBadge = q.isCorrect
        ? '<span class="badge badge-green">✓ Correct (+3)</span>'
        : q.isAttempted
          ? '<span class="badge badge-red">✗ Wrong (-1)</span>'
          : '<span class="badge badge-gray">Unattempted (0)</span>';
      const opts = getQOptions(q);
      return `
        <div class="sol-card">
          <div class="sol-header">
            <span><strong>Q${q.gIdx + 1}.</strong> <span class="badge badge-blue">${esc(q.secName)}</span> <span class="badge badge-gray">${esc(q.topic || '')}</span> <span class="badge badge-gray">⏱️ ${q.spent}s</span></span>
            ${statusBadge}
          </div>
          <div class="sol-q">${formatQuestionHTML(getQText(q))}</div>
          <div class="sol-opts">
            ${opts.map((opt, idx) => {
              const cls = idx === q.answer ? 'correct' : (idx === q.picked && !q.isCorrect ? 'wrong-pick' : '');
              return `<div class="sol-opt ${cls}"><strong>${keys[idx]}.</strong> ${esc(opt)}</div>`;
            }).join('')}
          </div>
          <div class="sol-exp"><strong>Solution:</strong> ${esc(getQExplanation(q))}</div>
        </div>
      `;
    }).join('');
  }

  function renderHistory() {
    const history = loadJSON(STORAGE_KEYS.HISTORY, []);
    const el = $('history-list');
    if (!history.length) {
      el.innerHTML = '<div class="card muted">No mock attempts yet.</div>';
      return;
    }
    el.innerHTML = history.map((h) => `
      <div class="history-item">
        <div><strong>${esc(h.mockTitle)}</strong><div class="small muted">${esc(h.date)}</div></div>
        <div><span class="badge badge-blue">Score: ${h.score}/${h.maxScore}</span> <span class="badge badge-green">Acc: ${h.accuracy}%</span></div>
      </div>
    `).join('');
  }

  function renderBookmarks() {
    const bookmarks = Object.values(loadJSON(STORAGE_KEYS.BOOKMARKS, {}));
    const el = $('bookmark-list');
    if (!bookmarks.length) {
      el.innerHTML = '<div class="card muted">No bookmarked questions yet.</div>';
      return;
    }
    const keys = ['A', 'B', 'C', 'D'];
    el.innerHTML = bookmarks.map((q, i) => {
      const opts = getQOptions(q);
      return `
        <div class="sol-card">
          <div class="sol-header">
            <span><strong>#${i + 1}</strong> <span class="badge badge-blue">${esc(q.secName || '')}</span> <span class="badge badge-gray">${esc(q.topic || '')}</span></span>
            <span class="small muted">${esc(q.mockTitle || '')}</span>
          </div>
          <div class="sol-q">${formatQuestionHTML(getQText(q))}</div>
          <div class="sol-exp"><strong>Answer: ${keys[q.answer]} (${esc(opts[q.answer])})</strong><br/>${esc(getQExplanation(q))}</div>
        </div>
      `;
    }).join('');
  }

  document.addEventListener('DOMContentLoaded', init);
})();
