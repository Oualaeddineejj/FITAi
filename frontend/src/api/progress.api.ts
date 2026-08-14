import { api } from "./client";

export const progressApi = {
  records: () => api.get("/progress/").then((r) => r.data.results),
  addRecord: (data: any) => api.post("/progress/", data).then((r) => r.data),
  measurements: () => api.get("/measurements/").then((r) => r.data.results),
  addMeasurement: (data: any) => api.post("/measurements/", data).then((r) => r.data),
};
