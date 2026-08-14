import { useQuery } from "@tanstack/react-query";
import { profileApi } from "@/api/profile.api";
import { useAuthStore } from "@/store/auth.store";

export default function Profile() {
  const user = useAuthStore((s) => s.user);
  const { data } = useQuery({ queryKey: ["profile"], queryFn: profileApi.get });
  return (
    <div className="p-6 md:p-8">
      <h1 className="mb-6 text-2xl font-bold">Mon profil</h1>
      <div className="card max-w-lg space-y-2 text-sm">
        <Row k="Email" v={user?.email} />
        <Row k="Prénom" v={data?.first_name} />
        <Row k="Âge" v={data?.age} />
        <Row k="Taille" v={data?.height_cm ? `${data.height_cm} cm` : "—"} />
        <Row k="Poids" v={data?.weight_kg ? `${data.weight_kg} kg` : "—"} />
        <Row k="Niveau" v={data?.fitness_level} />
        <Row k="Séances/semaine" v={data?.sessions_per_week} />
      </div>
    </div>
  );
}
function Row({ k, v }: { k: string; v: any }) {
  return <div className="flex justify-between border-b py-2 last:border-0"><span className="text-gray-500">{k}</span><span className="font-medium">{v ?? "—"}</span></div>;
}
