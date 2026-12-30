import { useEffect, useId, useState } from "react";
import type { ChangeEvent, FormEvent } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useRecruitDetail } from "../hooks/useRecruitDetail";
import {
  normalizePlatform,
  type RecruitFormErrors,
  type RecruitFormValues,
} from "../types/recruit";
import Input from "../components/Input";
import Select from "../components/Select";
import Button from "../components/Button";
import Loading from "../components/Loading";
import ErrorState from "../components/ErrorState";

const PLATFORM_OPTIONS = [
  { label: "Android", value: "Android" },
  { label: "iOS", value: "iOS" },
  { label: "전체 (Cross-Platform)", value: "Cross" },
];

export default function RecruitFormPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const contentId = useId();
  const isEdit = Boolean(id);

  const {
    recruit,
    loading: loadingDetail,
    error: detailError,
    refetch,
  } = useRecruitDetail(isEdit ? id : undefined);

  const [formData, setFormData] = useState<RecruitFormValues>({
    title: "",
    platform: "Android",
    reward: "",
    content: "",
  });
  const [errors, setErrors] = useState<RecruitFormErrors>({});
  const [submitting, setSubmitting] = useState<boolean>(false);

  useEffect(() => {
    if (!isEdit || !recruit) return;
    setFormData({
      title: recruit.title || "",
      platform: normalizePlatform(recruit.platform),
      reward: recruit.reward || "",
      content: recruit.content || "",
    });
  }, [isEdit, recruit]);

  const validate = (): boolean => {
    const errs: RecruitFormErrors = {};
    if (!formData.title.trim()) {
      errs.title = "공고 제목을 반드시 입력해주세요.";
    } else if (formData.title.trim().length < 5) {
      errs.title = "제목은 최소 5자 이상 입력해주세요.";
    }

    if (!formData.content.trim()) {
      errs.content = "테스트 내용 및 안내를 입력해주세요.";
    } else if (formData.content.trim().length < 10) {
      errs.content = "내용은 10자 이상 구체적으로 작성해주세요.";
    }

    setErrors(errs);
    return Object.keys(errs).length === 0;
  };

  const handleChange = (
    e: ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
  ) => {
    const { name, value } = e.target;
    const field = name as keyof RecruitFormValues;

    setFormData((prev) => ({ ...prev, [field]: value }));
    if (errors[field]) {
      setErrors((prev) => {
        const next = { ...prev };
        delete next[field];
        return next;
      });
    }
  };

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!validate()) return;

    try {
      setSubmitting(true);

      if (isEdit && id) {
        const { error } = await supabase
          .from("recruits")
          .update({
            title: formData.title.trim(),
            platform: formData.platform,
            reward: formData.reward.trim(),
            content: formData.content.trim(),
          })
          .eq("id", id);

        if (error) throw error;
        alert("공고가 성공적으로 수정되었습니다.");
        navigate(`/recruits/${id}`);
      } else {
        const { error } = await supabase.from("recruits").insert([
          {
            title: formData.title.trim(),
            platform: formData.platform,
            reward: formData.reward.trim(),
            content: formData.content.trim(),
          },
        ]);

        if (error) throw error;
        alert("공고가 성공적으로 등록되었습니다.");
        navigate("/recruits");
      }
    } catch (err: unknown) {
      const message = err instanceof Error ? err.message : "저장에 실패했습니다.";
      alert("저장 실패: " + message);
    } finally {
      setSubmitting(false);
    }
  };

  if (loadingDetail) return <Loading message="기존 공고 정보를 불러오는 중입니다..." />;
  if (isEdit && detailError) return <ErrorState message={detailError} onRetry={refetch} />;

  return (
    <div className="max-w-xl mx-auto bg-white p-8 rounded-lg shadow-sm border border-gray-200">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">
        {isEdit ? "테스터 모집 공고 수정" : "새 테스터 모집 공고 등록"}
      </h1>

      <form onSubmit={handleSubmit} className="space-y-5">
        <Input
          label="공고 제목"
          name="title"
          value={formData.title}
          onChange={handleChange}
          placeholder="예: 신규 금융 가계부 앱 베타 테스터를 모십니다"
          error={errors.title}
        />

        <Select
          label="대상 플랫폼"
          name="platform"
          value={formData.platform}
          onChange={handleChange}
          options={PLATFORM_OPTIONS}
        />

        <Input
          label="참여 보상 (선택)"
          name="reward"
          value={formData.reward}
          onChange={handleChange}
          placeholder="예: 스타벅스 기프티콘, 테스터 크레딧 지급 등"
        />

        <div className="flex flex-col gap-1 w-full text-left">
          <label htmlFor={contentId} className="text-sm font-semibold text-gray-700">
            상세 내용 및 요청사항
          </label>
          <textarea
            id={contentId}
            name="content"
            rows={5}
            value={formData.content}
            onChange={handleChange}
            aria-invalid={Boolean(errors.content)}
            placeholder="앱 기능, 테스트 기간, 필수 미션 등을 적어주세요."
            className={`border rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              errors.content ? "border-red-500" : "border-gray-300"
            }`}
          />
          {errors.content && (
            <span className="text-xs text-red-500">{errors.content}</span>
          )}
        </div>

        <div className="flex justify-end gap-3 pt-4 border-t">
          <Button
            type="button"
            variant="secondary"
            onClick={() => navigate(-1)}
            disabled={submitting}
          >
            취소
          </Button>
          <Button type="submit" variant="primary" disabled={submitting}>
            {submitting ? "저장 중..." : isEdit ? "수정 완료" : "공고 등록"}
          </Button>
        </div>
      </form>
    </div>
  );
}
