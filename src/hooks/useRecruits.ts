import { useCallback, useEffect, useState } from "react";
import { supabase } from "../lib/supabase";
import type { Recruit } from "../types/recruit";

interface UseRecruitsResult {
  data: Recruit[];
  loading: boolean;
  error: string | null;
  refetch: () => Promise<void>;
}

export function useRecruits(): UseRecruitsResult {
  const [data, setData] = useState<Recruit[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const fetchRecruits = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const { data: recruits, error: fetchErr } = await supabase
        .from("recruits")
        .select("*")
        .order("created_at", { ascending: false });

      if (fetchErr) throw fetchErr;
      setData((recruits as Recruit[] | null) ?? []);
    } catch (err: unknown) {
      const message =
        err instanceof Error ? err.message : "데이터를 불러오지 못했습니다.";
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void fetchRecruits();
  }, [fetchRecruits]);

  return { data, loading, error, refetch: fetchRecruits };
}
