import { api } from "./client";

export const aiApi = {
  chat: (message: string, conversation?: string) =>
    api.post("/ai/chat/", { message, conversation }).then((r) => r.data as { conversation: string; answer: string }),
  conversations: () => api.get("/ai/conversations/").then((r) => r.data.results),
};
