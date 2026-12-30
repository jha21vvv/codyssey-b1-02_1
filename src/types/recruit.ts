export type RecruitPlatform = "Android" | "iOS" | "Cross";

export type PlatformFilter = "All" | "Android" | "iOS";

export interface Recruit {
  id: number;
  title: string;
  platform: RecruitPlatform | "All" | string;
  reward: string | null;
  content: string;
  created_at: string;
}

export interface RecruitFormValues {
  title: string;
  platform: RecruitPlatform;
  reward: string;
  content: string;
}

export type RecruitFormErrors = Partial<Record<keyof RecruitFormValues, string>>;

export function normalizePlatform(platform?: string | null): RecruitPlatform {
  if (platform === "Android" || platform === "iOS" || platform === "Cross") {
    return platform;
  }
  return "Cross";
}

export function getPlatformBadgeColor(platform?: string | null): "purple" | "green" | "blue" {
  if (platform === "iOS") return "purple";
  if (platform === "Android") return "green";
  return "blue";
}

export function getPlatformLabel(platform?: string | null): string {
  if (platform === "Android" || platform === "iOS") return platform;
  return "전체 (Cross)";
}
