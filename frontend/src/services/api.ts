const API_URL = (import.meta as ImportMeta & { env?: { VITE_API_URL?: string } }).env?.VITE_API_URL ?? "http://localhost:8000/api/v1";
export type Usuario = { id:number; company_id:number; branch_id:number|null; name:string; email:string; active:boolean; created_at:string; roles:string[] };
export type Filial = { id:number; company_id:number; name:string; code:string; city:string|null; state:string|null; active:boolean; created_at:string };
export type Empresa = { id:number; name:string; slug:string; active:boolean; created_at:string };

let token: string | null = sessionStorage.getItem("cs_erp_token");
export function setToken(value: string | null) {
  token = value;
  if (value) sessionStorage.setItem("cs_erp_token", value);
  else sessionStorage.removeItem("cs_erp_token");
}
export async function api<T>(path:string, options:RequestInit = {}):Promise<T> {
  const headers = new Headers(options.headers);
  headers.set("Content-Type","application/json");
  if (token) headers.set("Authorization",`Bearer ${token}`);
  const response = await fetch(`${API_URL}${path}`,{...options,headers});
  if (response.status === 204) return undefined as T;
  const data = await response.json().catch(()=>({detail:"Resposta inválida do servidor"}));
  if (!response.ok) throw new Error(data.detail ?? "Não foi possível concluir a operação");
  return data as T;
}
