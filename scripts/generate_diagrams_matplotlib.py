"""
DevTester (codyssey-b1-02_1) 프로젝트 학습용 아키텍처 다이어그램 생성 스크립트.
Windows 환경의 맑은 고딕(Malgun Gothic) 폰트를 사용하여 깨짐 없는 고해상도 PNG 다이어그램 5종을
`diagrams/` 폴더에 생성합니다.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# 한글 폰트 및 마이너스 기호 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

ROOT_DIR = Path(__file__).resolve().parent.parent
DIAGRAMS_DIR = ROOT_DIR / "diagrams"
DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)


def draw_box(ax, x, y, w, h, title, subtitle="", facecolor="#EFF6FF", edgecolor="#2563EB",
             title_color="#1E3A8A", subtitle_color="#374151", title_size=11, sub_size=8.8, lw=1.8):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.025",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center",
                fontsize=sub_size, color=subtitle_color, linespacing=1.3, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, label="", color="#4B5563", rad=0.0, lw=1.8,
               label_offset=(0, 0.02), style="-|>", ls="-"):
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=style,
        mutation_scale=15,
        linewidth=lw,
        linestyle=ls,
        color=color,
        zorder=5
    )
    ax.add_patch(arrow)
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=8.5,
                fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.88),
                zorder=6)


def setup_canvas(figsize=(13, 7.5), title="", subtitle=""):
    fig, ax = plt.subplots(figsize=figsize, dpi=180)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#F8FAFC")
    if title:
        ax.text(0.5, 0.955, title, ha="center", va="center", fontsize=16, fontweight="bold", color="#0F172A")
    if subtitle:
        ax.text(0.5, 0.915, subtitle, ha="center", va="center", fontsize=10, color="#475569")
    return fig, ax


# ----------------------------------------------------------------------
# 01. 전체 시스템 아키텍처
# ----------------------------------------------------------------------
def make_01_system_architecture():
    fig, ax = setup_canvas(
        figsize=(13.5, 7.8),
        title="01. DevTester 전체 시스템 아키텍처 (React + Supabase + GitHub Pages)",
        subtitle="사용자 브라우저에서 출발해 라우터 · 전역 상태 · 커스텀 훅을 거쳐 클라우드 DB까지 연결되는 4계층 구조"
    )

    # 계층 배경 박스
    layers = [
        (0.03, 0.08, 0.21, 0.77, "1. 진입 & 라우팅 계층", "#EEF2FF", "#6366F1"),
        (0.27, 0.08, 0.25, 0.77, "2. 화면(Pages) & 공통 UI", "#ECFDF5", "#10B981"),
        (0.55, 0.08, 0.21, 0.77, "3. 상태 & 데이터 계층", "#FFFBEB", "#F59E0B"),
        (0.79, 0.08, 0.18, 0.77, "4. 외부 DB & 배포", "#FEF2F2", "#EF4444"),
    ]
    for lx, ly, lw, lh, ltitle, fc, ec in layers:
        bg = FancyBboxPatch((lx, ly), lw, lh, boxstyle="round,pad=0.01,rounding_size=0.02",
                            facecolor=fc, edgecolor=ec, linewidth=1.5, linestyle="--", alpha=0.65, zorder=1)
        ax.add_patch(bg)
        ax.text(lx + lw / 2, ly + lh - 0.03, ltitle, ha="center", va="center",
                fontsize=10.5, fontweight="bold", color=ec, zorder=2)

    # Layer 1
    draw_box(ax, 0.05, 0.66, 0.17, 0.12, "index.html + main.tsx", "DOM #root 마운트\nReact.StrictMode 진입", "#FFFFFF", "#4F46E5", "#312E81")
    draw_box(ax, 0.05, 0.45, 0.17, 0.15, "App.tsx (Router)", "BrowserRouter\nReact.lazy + Suspense\n코드 스플리팅 적용", "#FFFFFF", "#4F46E5", "#312E81")
    draw_box(ax, 0.05, 0.20, 0.17, 0.17, "Layout.tsx", "공통 헤더 / 네비게이션\n<Outlet /> 자식 페이지\n공통 푸터 프레임", "#FFFFFF", "#4F46E5", "#312E81")

    # Layer 2
    draw_box(ax, 0.29, 0.67, 0.21, 0.11, "Home.tsx & NotFound.tsx", "메인 랜딩(/) · 404 예외(*)", "#FFFFFF", "#059669", "#065F46")
    draw_box(ax, 0.29, 0.51, 0.21, 0.12, "RecruitList.tsx", "공고 목록 · 플랫폼 필터\n실시간 검색 · 카드 뷰", "#FFFFFF", "#059669", "#065F46")
    draw_box(ax, 0.29, 0.35, 0.21, 0.12, "RecruitDetail.tsx", "단건 상세 조회 · 수정 이동\n삭제(DELETE) 처리", "#FFFFFF", "#059669", "#065F46")
    draw_box(ax, 0.29, 0.19, 0.21, 0.12, "RecruitFormPage.tsx", "신규 등록(INSERT) &\n기존 수정(UPDATE) 겸용 폼", "#FFFFFF", "#059669", "#065F46")
    draw_box(ax, 0.29, 0.10, 0.21, 0.07, "공통 UI 9종 (components/)", "Button · Input · Select · Badge · Loading · Error · Empty", "#D1FAE5", "#047857", "#064E3B", title_size=9.3, sub_size=7.6)

    # Layer 3
    draw_box(ax, 0.57, 0.61, 0.17, 0.17, "FilterContext.tsx", "Context API 전역 상태\nplatformFilter / searchTerm\n페이지 이동 시에도 유지", "#FFFFFF", "#D97706", "#92400E")
    draw_box(ax, 0.57, 0.37, 0.17, 0.17, "useRecruits.ts", "비동기 패칭 커스텀 훅\ndata / loading / error\nrefetch 재시도 제공", "#FFFFFF", "#D97706", "#92400E")
    draw_box(ax, 0.57, 0.14, 0.17, 0.16, "lib/supabase.ts", "Supabase 싱글톤 클라이언트\n.env(VITE_SUPABASE_*)\n인증 키로 DB 연결", "#FFFFFF", "#D97706", "#92400E")

    # Layer 4
    draw_box(ax, 0.81, 0.48, 0.14, 0.27, "Supabase\n(PostgreSQL)", "recruits 테이블\nSELECT / INSERT\nUPDATE / DELETE\n실시간 REST API", "#FFFFFF", "#DC2626", "#991B1B")
    draw_box(ax, 0.81, 0.14, 0.14, 0.26, "GitHub Actions\n+ GitHub Pages", "main 푸시 시 자동\nnpm run build\n정적 dist/ 배포", "#FFFFFF", "#DC2626", "#991B1B")

    # 화살표 연결
    draw_arrow(ax, 0.135, 0.66, 0.135, 0.60, "렌더링", "#4F46E5", label_offset=(0.045, 0))
    draw_arrow(ax, 0.135, 0.45, 0.135, 0.37, "공통 틀", "#4F46E5", label_offset=(0.045, 0))
    draw_arrow(ax, 0.22, 0.52, 0.29, 0.57, "URL 매칭", "#059669", label_offset=(0.0, 0.03))
    draw_arrow(ax, 0.22, 0.30, 0.29, 0.25, "", "#059669")
    draw_arrow(ax, 0.50, 0.60, 0.57, 0.68, "필터 공유", "#D97706", label_offset=(0.0, 0.03))
    draw_arrow(ax, 0.50, 0.55, 0.57, 0.47, "목록 요청", "#D97706", label_offset=(0.0, -0.025))
    draw_arrow(ax, 0.50, 0.38, 0.57, 0.24, "상세/삭제", "#B45309", label_offset=(-0.01, 0.01))
    draw_arrow(ax, 0.50, 0.23, 0.57, 0.20, "등록/수정", "#B45309", label_offset=(0.0, -0.025))
    draw_arrow(ax, 0.655, 0.37, 0.655, 0.30, "클라이언트 호출", "#D97706", label_offset=(0.06, 0))
    draw_arrow(ax, 0.74, 0.22, 0.81, 0.56, "HTTPS API", "#DC2626", rad=-0.15, label_offset=(0.0, 0.03))

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "01_system_architecture.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------
# 02. Props 하향 / Event 상향 / Context 전역 상태 흐름도
# ----------------------------------------------------------------------
def make_02_data_flow_state():
    fig, ax = setup_canvas(
        figsize=(13.5, 7.5),
        title="02. React 상태(State) · Props 하향 · Event 상향 · Context 전역 흐름",
        subtitle="데이터는 위에서 아래로(Props), 변경 요청은 아래에서 위로(Event), 페이지 간 공유는 최상위 방송국(Context)으로!"
    )

    # 좌측 패널: 부모-자식 단방향 데이터 흐름 (RecruitFormPage)
    left_bg = FancyBboxPatch((0.03, 0.07), 0.45, 0.78, boxstyle="round,pad=0.01,rounding_size=0.02",
                             facecolor="#EFF6FF", edgecolor="#2563EB", linewidth=1.6, alpha=0.65, zorder=1)
    ax.add_patch(left_bg)
    ax.text(0.255, 0.82, "패널 A: 부모-자식 단방향 흐름 (RecruitFormPage)", ha="center", va="center",
            fontsize=11, fontweight="bold", color="#1D4ED8")

    draw_box(ax, 0.08, 0.60, 0.35, 0.16, "부모: RecruitFormPage.tsx",
             "State 소유: formData { title, platform, reward, content }\nState 소유: errors { title, content }\n핸들러: handleChange(e) -> setFormData()",
             "#FFFFFF", "#2563EB", "#1E3A8A", sub_size=8.6)

    draw_box(ax, 0.07, 0.25, 0.16, 0.16, "자식: Input.tsx",
             "Props 수신:\nvalue, error, onChange\n직접 수정 불가(Read-Only)",
             "#FFFFFF", "#0284C7", "#0C4A6E", sub_size=8.3)

    draw_box(ax, 0.28, 0.25, 0.16, 0.16, "자식: Select.tsx",
             "Props 수신:\nvalue, options, onChange\n선택 변경 시 콜백 호출",
             "#FFFFFF", "#0284C7", "#0C4A6E", sub_size=8.3)

    draw_box(ax, 0.08, 0.10, 0.35, 0.09, "사용자 입력 발생 (키보드 타이핑 / 드롭다운 선택)",
             "onChange 이벤트 실행 -> 부모의 setFormData() 호출 -> 화면 자동 재렌더링",
             "#DBEAFE", "#1D4ED8", "#1E3A8A", title_size=9.5, sub_size=8.2)

    # 화살표 (패널 A)
    draw_arrow(ax, 0.18, 0.60, 0.13, 0.41, "Props 하향\n(value, error)", "#2563EB", rad=0.15, label_offset=(-0.055, 0))
    draw_arrow(ax, 0.17, 0.41, 0.22, 0.60, "Event 상향\n(onChange)", "#DC2626", rad=0.15, label_offset=(0.055, 0))
    draw_arrow(ax, 0.33, 0.60, 0.34, 0.41, "Props 하향", "#2563EB", rad=0.15, label_offset=(-0.04, 0))
    draw_arrow(ax, 0.38, 0.41, 0.37, 0.60, "Event 상향", "#DC2626", rad=0.15, label_offset=(0.045, 0))
    draw_arrow(ax, 0.255, 0.19, 0.15, 0.25, "", "#475569")
    draw_arrow(ax, 0.255, 0.19, 0.36, 0.25, "", "#475569")

    # 우측 패널: Context API 전역 상태 (FilterContext)
    right_bg = FancyBboxPatch((0.52, 0.07), 0.45, 0.78, boxstyle="round,pad=0.01,rounding_size=0.02",
                              facecolor="#FFFBEB", edgecolor="#D97706", linewidth=1.6, alpha=0.65, zorder=1)
    ax.add_patch(right_bg)
    ax.text(0.745, 0.82, "패널 B: 전역 상태 방송국 (FilterContext)", ha="center", va="center",
            fontsize=11, fontweight="bold", color="#B45309")

    draw_box(ax, 0.57, 0.61, 0.35, 0.15, "최상위: FilterProvider (App.tsx 감쌈)",
             "platformFilter ('All' | 'Android' | 'iOS')\nsearchTerm ('금융 앱' 등 검색어)\nuseMemo로 불필요한 리렌더링 방지",
             "#FFFFFF", "#D97706", "#92400E", sub_size=8.6)

    draw_box(ax, 0.56, 0.34, 0.16, 0.17, "RecruitList.tsx",
             "useFilter() 호출\n필터·검색어 읽기\n버튼 클릭 시 갱신",
             "#FFFFFF", "#059669", "#065F46", sub_size=8.4)

    draw_box(ax, 0.77, 0.34, 0.16, 0.17, "RecruitDetail.tsx",
             "상세 페이지 이동!\n(RecruitList는\n화면에서 언마운트)",
             "#FFFFFF", "#7C3AED", "#5B21B6", sub_size=8.4)

    draw_box(ax, 0.57, 0.11, 0.35, 0.14, "핵심 학습 포인트: 왜 Context에 올렸을까?",
             "목록 -> 상세 -> 뒤로가기 시 RecruitList는 새로 생성되지만\n상위 FilterProvider는 살아있어 검색어·필터가 초기화되지 않음!",
             "#FEF3C7", "#B45309", "#78350F", title_size=9.5, sub_size=8.4)

    # 화살표 (패널 B)
    draw_arrow(ax, 0.68, 0.61, 0.63, 0.51, "전역 상태 공급", "#D97706", rad=0.15, label_offset=(-0.055, 0.01))
    draw_arrow(ax, 0.65, 0.51, 0.72, 0.61, "setPlatformFilter", "#DC2626", rad=0.15, label_offset=(0.06, -0.01))
    draw_arrow(ax, 0.72, 0.44, 0.77, 0.44, "카드 클릭", "#7C3AED", label_offset=(0, 0.03))
    draw_arrow(ax, 0.77, 0.39, 0.72, 0.39, "뒤로가기(유지!)", "#059669", label_offset=(0, -0.035))

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "02_data_flow_state.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------
# 03. 비동기 데이터 패칭 & 4가지 UI 상태 분기
# ----------------------------------------------------------------------
def make_03_async_ui_lifecycle():
    fig, ax = setup_canvas(
        figsize=(13.5, 7.2),
        title="03. 비동기 데이터 패칭(useEffect)과 4가지 UI 상태 머신",
        subtitle="컴포넌트 마운트 직후 백그라운드에서 Supabase를 조회하고, 결과에 따라 4가지 안전한 화면으로 분기"
    )

    # 상단 흐름 (단계 1 -> 2 -> 3)
    draw_box(ax, 0.04, 0.66, 0.24, 0.17, "1단계: 화면 먼저 마운트",
             "RecruitList 렌더링 시작\n초기 상태: loading = true\ndata = [], error = null",
             "#EFF6FF", "#2563EB", "#1E3A8A")

    draw_box(ax, 0.36, 0.66, 0.28, 0.17, "2단계: useEffect([], []) 실행",
             "fetchRecruits() 비동기 함수 호출\nsupabase.from('recruits').select('*')\n.order('created_at', { ascending: false })",
             "#FEF3C7", "#D97706", "#92400E", sub_size=8.3)

    draw_box(ax, 0.72, 0.66, 0.24, 0.17, "3단계: try / catch / finally",
             "성공 -> setData(recruits)\n실패 -> setError(err.message)\n공통 -> finally { setLoading(false) }",
             "#F3E8FF", "#7C3AED", "#5B21B6", sub_size=8.4)

    draw_arrow(ax, 0.28, 0.745, 0.36, 0.745, "DOM 완료 후", "#2563EB", label_offset=(0, 0.03))
    draw_arrow(ax, 0.64, 0.745, 0.72, 0.745, "응답 대기", "#D97706", label_offset=(0, 0.03))

    # 하단 4가지 UI 상태 분기
    ax.text(0.5, 0.56, "4단계: 상태 값에 따른 4가지 UI 조건부 렌더링 분기",
            ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#E2E8F0", edgecolor="#94A3B8"))

    states = [
        (0.04, 0.12, 0.21, 0.34, "① 로딩 (Loading)",
         "조건: loading === true\n\n렌더링: <Loading />\n파란 회전 스피너 +\n'불러오는 중입니다...'\n\n사용자 체감:\n멈춘 게 아니라 진행 중!",
         "#EFF6FF", "#3B82F6", "#1D4ED8"),
        (0.28, 0.12, 0.21, 0.34, "② 실패 (Error)",
         "조건: error !== null\n\n렌더링: <ErrorState />\n빨간 경고 박스 +\n[다시 시도] 버튼(refetch)\n\n사용자 체감:\n흰 화면(Crash) 방어!",
         "#FEF2F2", "#EF4444", "#B91C1C"),
        (0.52, 0.12, 0.21, 0.34, "③ 빈 상태 (Empty)",
         "조건: filtered.length === 0\n\n렌더링: <EmptyState />\n'조건에 맞는 공고 없음' +\n[공고 등록하러 가기]\n\n사용자 체감:\n다음 행동(CTA) 안내!",
         "#FFFBEB", "#F59E0B", "#B45309"),
        (0.76, 0.12, 0.20, 0.34, "④ 성공 (Success)",
         "조건: filtered.length > 0\n\n렌더링: 공고 카드 그리드\n배지(Android/iOS) +\n제목 · 내용 · 보상 표시\n\n사용자 체감:\n원하는 공고 탐색 완료!",
         "#ECFDF5", "#10B981", "#047857"),
    ]
    for sx, sy, sw, sh, stitle, ssub, fc, ec, tc in states:
        draw_box(ax, sx, sy, sw, sh, stitle, ssub, fc, ec, tc, title_size=10.5, sub_size=8.4)

    # 분기 화살표
    for tx, col in [(0.145, "#3B82F6"), (0.385, "#EF4444"), (0.625, "#F59E0B"), (0.86, "#10B981")]:
        draw_arrow(ax, 0.5, 0.52, tx, 0.46, "", col, lw=1.6)

    # 다시 시도 순환 화살표
    draw_arrow(ax, 0.385, 0.12, 0.48, 0.66, "onRetry -> refetch()", "#DC2626", rad=-0.25, ls="--", label_offset=(-0.03, -0.05))

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "03_async_ui_lifecycle.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------
# 04. 하나의 기능 완주 사이클 (공고 등록/수정 RecruitFormPage)
# ----------------------------------------------------------------------
def make_04_crud_feature_cycle():
    fig, ax = setup_canvas(
        figsize=(13.5, 7.2),
        title="04. 하나의 기능 완주 사이클 (라우팅 → 컴포넌트 → 상태 → 이벤트 → DB 반영)",
        subtitle="RecruitFormPage.tsx 하나가 신규 등록(/recruits/new)과 기존 수정(/recruits/:id/edit)을 모두 처리하는 흐름"
    )

    # 6단계 파이프라인 (2행 x 3열 S자 흐름)
    steps = [
        (0.05, 0.54, 0.26, 0.25, "STEP 1. 라우팅 (Routing)",
         "URL 감지 (App.tsx)\n• /recruits/new (신규)\n• /recruits/5/edit (수정)\nuseParams()로 id 추출\nisEdit = Boolean(id)",
         "#EEF2FF", "#4F46E5", "#312E81"),
        (0.37, 0.54, 0.26, 0.25, "STEP 2. 초기 상태 준비",
         "• 신규(isEdit=false):\n  빈 formData로 즉시 시작\n• 수정(isEdit=true):\n  useEffect로 기존 글 조회 후\n  setFormData(data) 채우기",
         "#ECFDF5", "#059669", "#065F46"),
        (0.69, 0.54, 0.26, 0.25, "STEP 3. 입력 이벤트 동기화",
         "사용자 타이핑 -> onChange\nhandleChange(e) 실행:\nsetFormData(prev =>\n  ({ ...prev, [name]: value }))\n해당 필드 에러 즉시 초기화",
         "#FFFBEB", "#D97706", "#92400E"),
        (0.69, 0.14, 0.26, 0.25, "STEP 4. 제출 & 유효성 검사",
         "[저장] 클릭 -> onSubmit\ne.preventDefault() (새로고침 방지)\nvalidate() 실행:\n• 제목 5자 이상 필수\n• 내용 10자 이상 필수",
         "#FEF2F2", "#DC2626", "#991B1B"),
        (0.37, 0.14, 0.26, 0.25, "STEP 5. Supabase DB 전송",
         "setSubmitting(true) (중복 클릭 방지)\n• 수정: .update(...).eq('id', id)\n• 신규: .insert([...])\n에러 시 catch -> alert 안내\nfinally -> setSubmitting(false)",
         "#F3E8FF", "#7C3AED", "#5B21B6"),
        (0.05, 0.14, 0.26, 0.25, "STEP 6. 완료 & 페이지 이동",
         "성공 알림(alert) 출력 후\nuseNavigate() 자동 이동:\n• 수정 완료 -> /recruits/:id\n• 신규 등록 -> /recruits\n최신 데이터로 화면 갱신!",
         "#E0F2FE", "#0284C7", "#0C4A6E"),
    ]

    for x, y, w, h, t, s, fc, ec, tc in steps:
        draw_box(ax, x, y, w, h, t, s, fc, ec, tc, title_size=10.5, sub_size=8.4)

    # S자 연결 화살표
    draw_arrow(ax, 0.31, 0.665, 0.37, 0.665, "id 판별", "#4F46E5", label_offset=(0, 0.03))
    draw_arrow(ax, 0.63, 0.665, 0.69, 0.665, "폼 렌더링", "#059669", label_offset=(0, 0.03))
    draw_arrow(ax, 0.82, 0.54, 0.82, 0.39, "저장 클릭", "#D97706", label_offset=(0.055, 0))
    draw_arrow(ax, 0.69, 0.265, 0.63, 0.265, "통과(true)", "#DC2626", label_offset=(0, 0.035))
    draw_arrow(ax, 0.37, 0.265, 0.31, 0.265, "DB 성공", "#7C3AED", label_offset=(0, 0.035))

    # 유효성 실패 되돌아가기 점선 화살표
    draw_arrow(ax, 0.77, 0.39, 0.77, 0.54, "실패 시 에러 표시", "#EF4444", rad=0.25, ls="--", label_offset=(-0.085, 0))

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "04_crud_feature_cycle.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------
# 05. React.lazy 코드 스플리팅 & GitHub Actions CI/CD 파이프라인
# ----------------------------------------------------------------------
def make_05_lazy_and_cicd():
    fig, ax = setup_canvas(
        figsize=(13.5, 7.2),
        title="05. 성능 최적화(React.lazy) & 자동 배포(GitHub Actions CI/CD) 원리",
        subtitle="초기 로딩 속도를 높이는 분할 로딩(상단)과 git push만으로 전 세계에 배포되는 자동화 파이프라인(하단)"
    )

    # 상단 패널: React.lazy 코드 스플리팅
    top_bg = FancyBboxPatch((0.03, 0.49), 0.94, 0.36, boxstyle="round,pad=0.01,rounding_size=0.02",
                            facecolor="#EFF6FF", edgecolor="#2563EB", linewidth=1.5, alpha=0.65, zorder=1)
    ax.add_patch(top_bg)
    ax.text(0.5, 0.82, "상단 패널: React.lazy + Suspense 코드 스플리팅 (필요한 페이지 조각만 다운로드)",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#1D4ED8")

    draw_box(ax, 0.06, 0.54, 0.22, 0.22, "기존 방식 (일반 import)",
             "Home + List + Detail + Form\n모든 JS 코드를 1개 큰 덩어리로\n첫 접속 시 한꺼번에 다운로드\n(초기 로딩 느림)",
             "#FEE2E2", "#DC2626", "#991B1B", sub_size=8.3)

    draw_box(ax, 0.36, 0.54, 0.24, 0.22, "적용 방식 (React.lazy)",
             "App.tsx에서 페이지별 분할:\n• Home.chunk.js (첫 접속)\n• RecruitList.chunk.js (클릭 시)\n• RecruitForm.chunk.js (등록 시)",
             "#DCFCE7", "#16A34A", "#166534", sub_size=8.3)

    draw_box(ax, 0.68, 0.54, 0.26, 0.22, "<Suspense fallback={...}>",
             "페이지 조각을 받아오는 0.1초 동안\n빈 화면 대신 <Loading /> 스피너 표시\n-> 빠르고 매끄러운 사용자 경험!",
             "#FFFFFF", "#2563EB", "#1E3A8A", sub_size=8.3)

    draw_arrow(ax, 0.28, 0.65, 0.36, 0.65, "개선", "#16A34A", label_offset=(0, 0.03))
    draw_arrow(ax, 0.60, 0.65, 0.68, 0.65, "로딩 방어", "#2563EB", label_offset=(0, 0.03))

    # 하단 패널: GitHub Actions CI/CD
    bot_bg = FancyBboxPatch((0.03, 0.07), 0.94, 0.36, boxstyle="round,pad=0.01,rounding_size=0.02",
                            facecolor="#F0FDF4", edgecolor="#059669", linewidth=1.5, alpha=0.65, zorder=1)
    ax.add_patch(bot_bg)
    ax.text(0.5, 0.40, "하단 패널: GitHub Actions -> GitHub Pages 자동 배포 파이프라인 (.github/workflows/deploy.yml)",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#047857")

    cicd_boxes = [
        (0.05, 0.12, 0.16, 0.22, "1. git push main", "개발자가 코드를\nGitHub main 브랜치에\n푸시 (트리거 발동)", "#FFFFFF", "#475569", "#0F172A"),
        (0.25, 0.12, 0.16, 0.22, "2. Node 20 & npm ci", "우분투 가상 서버 준비\npackage-lock.json 기준\n동일 패키지 설치", "#FFFFFF", "#0284C7", "#0C4A6E"),
        (0.45, 0.12, 0.17, 0.22, "3. 비밀키 주입 & 빌드", "GitHub Secrets에서\nVITE_SUPABASE_* 주입\ntsc -b && vite build", "#FEF3C7", "#D97706", "#92400E"),
        (0.66, 0.12, 0.13, 0.22, "4. dist/ 업로드", "컴파일된 정적 파일\nHTML/CSS/JS 번들\n아티팩트 패키징", "#FFFFFF", "#7C3AED", "#5B21B6"),
        (0.83, 0.12, 0.12, 0.22, "5. Pages 배포", "전 세계 접속 가능!\n/codyssey-b1-02_1\n라이브 반영 완료", "#DCFCE7", "#059669", "#065F46"),
    ]
    for x, y, w, h, t, s, fc, ec, tc in cicd_boxes:
        draw_box(ax, x, y, w, h, t, s, fc, ec, tc, title_size=9.6, sub_size=8.0)

    draw_arrow(ax, 0.21, 0.23, 0.25, 0.23, "", "#059669")
    draw_arrow(ax, 0.41, 0.23, 0.45, 0.23, "", "#059669")
    draw_arrow(ax, 0.62, 0.23, 0.66, 0.23, "", "#059669")
    draw_arrow(ax, 0.79, 0.23, 0.83, 0.23, "", "#059669")

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "05_lazy_and_cicd.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------
# 06. 파생 상태(Derived State) 5단계 연쇄 작동 흐름도
# ----------------------------------------------------------------------
def make_06_derived_state_comparison():
    fig, ax = setup_canvas(
        figsize=(14.0, 7.6),
        title="06. [Android] 클릭 시 파생 상태(filteredRecruits)가 자동 갱신되는 5단계 흐름",
        subtitle="사용자의 클릭 1번이 어떤 코드와 React 엔진을 거쳐 화면의 [iOS] 글을 [Android] 글로 바꾸는지 단계별로 보기"
    )

    # 윗줄: STEP 1 -> STEP 2 -> STEP 3 (좌 -> 우)
    draw_box(ax, 0.04, 0.54, 0.27, 0.29, "STEP 1. 클릭 전 현재 상태",
             "• 원본 ① recruits (DB 전체 3개):\n  1.[Android] 가계부 / 2.[iOS] 가계부 / 3.[iOS] 게임\n• 원본 ② platformFilter = 'iOS'\n• 원본 ③ searchTerm = '가계부'\n-> 현재 화면: [ 2.[iOS] 가계부 ] 표시 중",
             "#F8FAFC", "#64748B", "#0F172A", title_size=10.5, sub_size=8.1)

    draw_box(ax, 0.365, 0.54, 0.27, 0.29, "STEP 2. 사용자 클릭 (트리거!)",
             "사용자가 [Android] 탭 버튼 클릭!\n\n[작용하는 코드]\nonClick={() => setPlatformFilter('Android')}\n-> 개발자가 적는 코드는 딱 이 1줄뿐!",
             "#EFF6FF", "#2563EB", "#1E3A8A", title_size=10.5, sub_size=8.3)

    draw_box(ax, 0.69, 0.54, 0.27, 0.29, "STEP 3. 원본 변경 & React 감지",
             "[작용하는 주체: FilterContext + React]\n• platformFilter: 'iOS' -> 'Android' 변경!\n• React가 원본 변경을 즉시 감지:\n  '어? 필터가 바뀌었네!\n   RecruitList 화면을 다시 계산하자!'",
             "#F3E8FF", "#7C3AED", "#5B21B6", title_size=10.5, sub_size=8.3)

    # 아랫줄: STEP 4 (우) -> STEP 5 (좌)
    draw_box(ax, 0.53, 0.16, 0.43, 0.28, "STEP 4. 파생 공식 자동 재실행 (useMemo + .filter)",
             "[작용하는 코드: recruits.filter(...) 자동 재계산!]\n조건: platform === 'Android' && title.includes('가계부')\n• 1.[Android] 금융 가계부 -> 조건 일치! [통과 O]\n• 2.[iOS] 금융 가계부 -> iOS라서 [탈락 X]\n• 3.[iOS] 강아지 게임 -> iOS/제목 불일치 [탈락 X]",
             "#FFFBEB", "#D97706", "#92400E", title_size=10.5, sub_size=8.3)

    draw_box(ax, 0.04, 0.16, 0.42, 0.28, "STEP 5. 새 파생 상태 완성 & 화면 자동 교체!",
             "[결과: filteredRecruits = [ 1.[Android] 금융 가계부 ]]\n• React가 바뀐 결과 배열을 화면에 즉시 렌더링!\n• 옛날 [2.[iOS] 가계부]는 사라지고\n  새 [1.[Android] 가계부] 카드만 화면에 표시 완료!",
             "#ECFDF5", "#059669", "#065F46", title_size=10.5, sub_size=8.4)

    # 하단 핵심 결론 배너
    draw_box(ax, 0.04, 0.03, 0.92, 0.085,
             "핵심: 개발자가 목록 갱신(setFilteredRecruits)을 따로 챙길 필요 없이, STEP 2 -> 3 -> 4 -> 5가 자동 연쇄 작동해 버그가 원천 차단됨!",
             "", "#0F172A", "#0F172A", "#FFFFFF", title_size=10.2)

    # S자 연쇄 화살표
    draw_arrow(ax, 0.31, 0.685, 0.365, 0.685, "클릭", "#2563EB", label_offset=(0, 0.03))
    draw_arrow(ax, 0.635, 0.685, 0.69, 0.685, "상태 변경", "#7C3AED", label_offset=(0, 0.03))
    draw_arrow(ax, 0.825, 0.54, 0.825, 0.44, "자동 호출", "#D97706", label_offset=(0.055, 0))
    draw_arrow(ax, 0.53, 0.30, 0.46, 0.30, "새 배열 완성", "#059669", label_offset=(0, 0.035))

    fig.tight_layout()
    fig.savefig(DIAGRAMS_DIR / "06_derived_state_comparison.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_01_system_architecture()
    make_02_data_flow_state()
    make_03_async_ui_lifecycle()
    make_04_crud_feature_cycle()
    make_05_lazy_and_cicd()
    make_06_derived_state_comparison()
    print(f"총 6개의 고해상도 다이어그램이 생성되었습니다: {DIAGRAMS_DIR}")
