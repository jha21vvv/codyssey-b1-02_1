import { useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useRecruitDetail } from "../hooks/useRecruitDetail";
import { getPlatformBadgeColor, getPlatformLabel } from "../types/recruit";
import Loading from "../components/Loading";
import ErrorState from "../components/ErrorState";
import Badge from "../components/Badge";
import Button from "../components/Button";
import Modal from "../components/Modal";

export default function RecruitDetail() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { recruit, loading, error, refetch } = useRecruitDetail(id);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState<boolean>(false);
  const [deleting, setDeleting] = useState<boolean>(false);

  const handleConfirmDelete = async () => {
    if (!id) return;
    try {
      setDeleting(true);
      const { error: delErr } = await supabase.from("recruits").delete().eq("id", id);
      if (delErr) throw delErr;
      setIsDeleteModalOpen(false);
      navigate("/recruits");
    } catch (err: unknown) {
      const message = err instanceof Error ? err.message : "삭제 중 오류가 발생했습니다.";
      alert("삭제 실패: " + message);
    } finally {
      setDeleting(false);
    }
  };

  if (loading) return <Loading message="공고 상세 내용을 불러오는 중입니다..." />;
  if (error) return <ErrorState message={error} onRetry={refetch} />;
  if (!recruit) return <ErrorState message="존재하지 않는 공고입니다." />;

  return (
    <div className="bg-white p-8 rounded-lg shadow-sm border border-gray-200 max-w-2xl mx-auto">
      <div className="flex justify-between items-center mb-4">
        <Badge color={getPlatformBadgeColor(recruit.platform)}>
          {getPlatformLabel(recruit.platform)}
        </Badge>
        <span className="text-xs text-gray-400">
          {new Date(recruit.created_at).toLocaleDateString()}
        </span>
      </div>

      <h1 className="text-2xl font-bold text-gray-900 mb-4">{recruit.title}</h1>

      <div className="p-4 bg-gray-50 rounded-md border border-gray-100 mb-6">
        <span className="text-xs font-semibold text-gray-500 uppercase tracking-wide">
          참여 보상
        </span>
        <p className="text-base font-medium text-gray-800 mt-1">
          {recruit.reward || "별도 리워드 없음"}
        </p>
      </div>

      <div className="mb-8">
        <h2 className="text-sm font-semibold text-gray-700 mb-2">
          테스트 안내 및 요청사항
        </h2>
        <p className="text-gray-700 whitespace-pre-line leading-relaxed">
          {recruit.content}
        </p>
      </div>

      <div className="flex justify-between border-t pt-4">
        <Button variant="secondary" onClick={() => navigate("/recruits")}>
          목록으로
        </Button>
        <div className="flex gap-2">
          <Link to={`/recruits/${id}/edit`}>
            <Button variant="secondary">수정</Button>
          </Link>
          <Button variant="danger" onClick={() => setIsDeleteModalOpen(true)}>
            삭제
          </Button>
        </div>
      </div>

      <Modal
        isOpen={isDeleteModalOpen}
        title="공고 삭제 확인"
        onClose={() => !deleting && setIsDeleteModalOpen(false)}
      >
        <p className="text-sm text-gray-600 mb-6">
          <strong>"{recruit.title}"</strong> 공고를 정말 삭제하시겠습니까? 삭제된 공고는
          복구할 수 없습니다.
        </p>
        <div className="flex justify-end gap-2">
          <Button
            variant="secondary"
            onClick={() => setIsDeleteModalOpen(false)}
            disabled={deleting}
          >
            취소
          </Button>
          <Button variant="danger" onClick={handleConfirmDelete} disabled={deleting}>
            {deleting ? "삭제 중..." : "삭제하기"}
          </Button>
        </div>
      </Modal>
    </div>
  );
}
