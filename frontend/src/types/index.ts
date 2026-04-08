export interface VehicleResponse {
  id: number;
  marca: string;
  modelo: string;
  ano: number;
  cor: string;
  placa: string;
  preco_usd: number;
  criado_em: string;
  atualizado_em: string | null;
}

export interface VehicleListResponse {
  total: number;
  items: VehicleResponse[];
}

export interface VehicleFormData {
  marca: string;
  modelo: string;
  ano: number | string;
  cor: string;
  placa: string;
  preco_brl: number | string;
}

export interface VehicleFilters {
  marca: string;
  ano: string;
  cor: string;
  minPreco: string;
  maxPreco: string;
  ordenar_por: string;
}

export interface AuthUser {
  username: string;
  roles: string[];
}
