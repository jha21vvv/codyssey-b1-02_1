import { useCallback, useState } from "react";
import { supabase } from "../lib/supabase";
import type { Recruit, RecruitFormValues } from "../types/recruit";

interface UseRecruitMutationsResult {
  submitting: boolean;
  deleting: boolean;
  createRecruit: (values: RecruitFormValues) => Promise<Recruit>;
  updateRecruit: (id: string, values: RecruitFormValues) => Promise<Recruit>;
  deleteRecruit: (id: string) => Promise<Recruit>;
}

export function useRecruitMutations(): UseRecruitMutationsResult {
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [deleting, setDeleting] = useState<boolean>(false);

  const createRecruit = useCallback(async (values: RecruitFormValues): Promise<Recruit> => {
    try {
      setSubmitting(true);
      const { data, error } = await supabase
        .from("recruits")
        .insert([
          {
            title: values.title.trim(),
            platform: values.platform,
            reward: values.reward.trim(),
            content: values.content.trim(),
          },
        ])
        .select()
        .single();

      if (error || !data) {
        throw new Error(error?.message || "공고 등록 결과를 확인할 수 없습니다.");
      }
      return data as Recruit;
    } finally {
      setSubmitting(false);
    }
  }, []);

  const updateRecruit = useCallback(
    async (id: string, values: RecruitFormValues): Promise<Recruit> => {
      try {
        setSubmitting(true);
        const { data, error } = await supabase
          .from("recruits")
          .update({
            title: values.title.trim(),
            platform: values.platform,
            reward: values.reward.trim(),
            content: values.content.trim(),
          })
          .eq("id", id)
          .select()
          .single();

        if (error || !data) {
          throw new Error(
            error?.message || "수정 권한이 없거나 대상 공고를 찾을 수 없습니다."
          );
        }
        return data as Recruit;
      } finally {
        setSubmitting(false);
      }
    },
    []
  );

  const deleteRecruit = useCallback(async (id: string): Promise<Recruit> => {
    try {
      setDeleting(true);
      const { data, error } = await supabase
        .from("recruits")
        .delete()
        .eq("id", id)
        .select()
        .single();

      if (error || !data) {
        throw new Error(
          error?.message || "삭제 권한이 없거나 대상 공고를 찾을 수 없습니다."
        );
      }
      return data as Recruit;
    } finally {
      setDeleting(false);
    }
  }, []);

  return {
    submitting,
    deleting,
    createRecruit,
    updateRecruit,
    deleteRecruit,
  };
}
