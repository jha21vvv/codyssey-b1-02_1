import { createContext, useContext, useMemo, useState } from "react";
import type { ReactNode } from "react";
import type { PlatformFilter } from "../types/recruit";

interface FilterContextValue {
  platformFilter: PlatformFilter;
  setPlatformFilter: (platform: PlatformFilter) => void;
  searchTerm: string;
  setSearchTerm: (term: string) => void;
  resetFilters: () => void;
}

const FilterContext = createContext<FilterContextValue | null>(null);

interface FilterProviderProps {
  children: ReactNode;
}

export function FilterProvider({ children }: FilterProviderProps) {
  const [platformFilter, setPlatformFilter] = useState<PlatformFilter>("All");
  const [searchTerm, setSearchTerm] = useState<string>("");

  const value = useMemo<FilterContextValue>(
    () => ({
      platformFilter,
      setPlatformFilter,
      searchTerm,
      setSearchTerm,
      resetFilters: () => {
        setPlatformFilter("All");
        setSearchTerm("");
      },
    }),
    [platformFilter, searchTerm]
  );

  return <FilterContext.Provider value={value}>{children}</FilterContext.Provider>;
}

export function useFilter(): FilterContextValue {
  const context = useContext(FilterContext);
  if (!context) {
    throw new Error("useFilter must be used within a FilterProvider");
  }
  return context;
}
