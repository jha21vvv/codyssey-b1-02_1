"""
Google NotebookLM 업로드용 순수 프로덕션 소스 코드 통합 스크립트.
NotebookLM은 .ts / .tsx / .yml 확장자의 직접 업로드를 제한하므로,
실제 핵심 구현 소스 코드만 선별해 단일 텍스트 파일(`study/NOTEBOOKLM_FULL_SOURCE.txt`)로 통합합니다.
"""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT_DIR / "study" / "NOTEBOOKLM_FULL_SOURCE.txt"

# 통합 대상 핵심 프로덕션 소스 파일 목록 (순서: 진입점 -> 설정/연동 -> 상태/훅 -> 페이지 -> 공통 UI -> 배포)
SOURCE_FILES = [
    "tsconfig.app.json",
    "src/vite-env.d.ts",
    "src/types/recruit.ts",
    "src/main.tsx",
    "src/App.tsx",
    "src/lib/supabase.ts",
    "src/context/FilterContext.tsx",
    "src/hooks/useRecruits.ts",
    "src/hooks/useRecruitDetail.ts",
    "src/pages/Home.tsx",
    "src/pages/RecruitList.tsx",
    "src/pages/RecruitDetail.tsx",
    "src/pages/RecruitFormPage.tsx",
    "src/pages/NotFound.tsx",
    "src/components/Layout.tsx",
    "src/components/Button.tsx",
    "src/components/Input.tsx",
    "src/components/Select.tsx",
    "src/components/Badge.tsx",
    "src/components/Loading.tsx",
    "src/components/ErrorState.tsx",
    "src/components/EmptyState.tsx",
    "src/components/Modal.tsx",
    "vite.config.ts",
    ".github/workflows/deploy.yml",
]


def build_source_bundle() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    sections = [
        "======================================================================",
        "DevTester (codyssey-b1-02_1) — NotebookLM 전용 순수 프로덕션 소스 코드 모음",
        "기술 스택: React 19, TypeScript, Vite, Tailwind CSS, Supabase, GitHub Pages",
        "======================================================================\n",
    ]

    included_count = 0
    for rel_path in SOURCE_FILES:
        file_path = ROOT_DIR / rel_path
        if not file_path.exists():
            print(f"[경고] 파일을 찾을 수 없어 건너뜁니다: {rel_path}")
            continue
        content = file_path.read_text(encoding="utf-8")
        sections.append(f"### FILE: {rel_path}")
        sections.append("-" * 70)
        sections.append(content.rstrip())
        sections.append("\n")
        included_count += 1

    OUTPUT_FILE.write_text("\n".join(sections), encoding="utf-8")
    print(f"총 {included_count}개 핵심 소스 파일 통합 완료 -> {OUTPUT_FILE}")


if __name__ == "__main__":
    build_source_bundle()
