import { useCallback, useEffect, useState } from "react";
import { supabase } from "../lib/supabase";
import type { Recruit } from "../types/recruit";

interface UseRecruitDetailResult {
  recruit: Recruit | null;
  loading: boolean;
  error: string | null;
  refetch: () => Promise<void>;
}

export function useRecruitDetail(id?: string): UseRecruitDetailResult {
  const [recruit, setRecruit] = useState<Recruit | null>(null);
  const [loading, setLoading] = useState<boolean>(Boolean(id));
  const [error, setError] = useState<string | null>(null);

  const fetchDetail = useCallback(async () => {
    if (!id) {
      setLoading(false);
      return;
    }

    try {
      setLoading(true);
      setError(null);
      const { data, error: fetchErr } = await supabase
        .from("recruits")
        .select("*")
        .eq("id", id)
        .single();

      if (fetchErr) throw fetchErr;
      setRecruit(data as Recruit);
    } catch (err: unknown) {
      const message =
        err instanceof Error ? err.message : "공고 정보를 불러올 수 없습니다.";
      setError(message);
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    void fetchDetail();
  }, [fetchDetail]);

  return { recruit, loading, error, refetch: fetchDetail };
}
