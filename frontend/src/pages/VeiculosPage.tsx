import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useAuth } from '../hooks/useAuth';
import api from '../api/client';
import type { AxiosError } from 'axios';
import VeiculoModal from '../components/VeiculoModal';
import type { VehicleResponse, VehicleListResponse, VehicleFilters, VehicleFormData } from '../types';

const PAGE_SIZE = 10;

const FILTER_EMPTY: VehicleFilters = {
  marca: '',
  ano: '',
  cor: '',
  minPreco: '',
  maxPreco: '',
  ordenar_por: 'id',
};

const SORTABLE_COLUMNS = [
  { key: 'id', label: 'ID' },
  { key: 'marca', label: 'Marca' },
  { key: 'ano', label: 'Ano' },
  { key: 'preco_usd', label: 'Preço (USD)' },
] as const;

async function fetchVeiculos(filters: VehicleFilters, skip: number): Promise<VehicleListResponse> {
  const params = new URLSearchParams();
  if (filters.marca) params.append('marca', filters.marca);
  if (filters.ano) params.append('ano', filters.ano);
  if (filters.cor) params.append('cor', filters.cor);
  if (filters.minPreco) params.append('minPreco', filters.minPreco);
  if (filters.maxPreco) params.append('maxPreco', filters.maxPreco);
  params.append('ordenar_por', filters.ordenar_por);
  params.append('skip', String(skip));
  params.append('limit', String(PAGE_SIZE));
  const { data } = await api.get(`/veiculos?${params}`);
  return data;
}

function SortIcon({ active }: { active: boolean }) {
  return (
    <svg
      className={`inline-block ml-1 w-3 h-3 transition-colors ${active ? 'text-blue-500' : 'text-gray-300'}`}
      viewBox="0 0 10 12"
      fill="currentColor"
    >
      <path d="M5 0L9 4H1L5 0Z" />
      <path d="M5 12L1 8H9L5 12Z" />
    </svg>
  );
}

export default function VeiculosPage() {
  const { user, isAdmin, logout } = useAuth();
  const queryClient = useQueryClient();

  const [filters, setFilters] = useState<VehicleFilters>(FILTER_EMPTY);
  const [activeFilters, setActiveFilters] = useState<VehicleFilters>(FILTER_EMPTY);
  const [page, setPage] = useState(0);

  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<VehicleResponse | null>(null);
  const [deleteTarget, setDeleteTarget] = useState<VehicleResponse | null>(null);
  const [mutationError, setMutationError] = useState<string | null>(null);

  const { data, isLoading, isError } = useQuery({
    queryKey: ['veiculos', activeFilters, page],
    queryFn: () => fetchVeiculos(activeFilters, page * PAGE_SIZE),
  });

  const saveMutation = useMutation({
    mutationFn: async (payload: { id?: number; data: VehicleFormData }) => {
      const body = {
        ...payload.data,
        ano: Number(payload.data.ano),
        preco_brl: Number(payload.data.preco_brl),
      };
      if (payload.id) return api.put(`/veiculos/${payload.id}`, body);
      return api.post('/veiculos', body);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['veiculos'] });
      setModalOpen(false);
      setEditing(null);
      setMutationError(null);
    },
    onError: (err: AxiosError<{ detail: string }>) => {
      const detail = err.response?.data?.detail;
      setMutationError(detail ?? 'Erro ao salvar veículo.');
    },
  });

  const deleteMutation = useMutation({
    mutationFn: (id: number) => api.delete(`/veiculos/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['veiculos'] });
      setDeleteTarget(null);
    },
  });

  const totalPages = data ? Math.ceil(data.total / PAGE_SIZE) : 0;

  function applyFilters() {
    setActiveFilters(filters);
    setPage(0);
  }

  function clearFilters() {
    setFilters(FILTER_EMPTY);
    setActiveFilters(FILTER_EMPTY);
    setPage(0);
  }

  function handleSort(col: string) {
    const next = { ...activeFilters, ordenar_por: col };
    setActiveFilters(next);
    setFilters(next);
    setPage(0);
  }

  function openCreate() {
    setEditing(null);
    setMutationError(null);
    setModalOpen(true);
  }

  function openEdit(v: VehicleResponse) {
    setEditing(v);
    setMutationError(null);
    setModalOpen(true);
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between">
        <h1 className="text-xl font-bold text-gray-900">Tinnova Veículos</h1>
        <div className="flex items-center gap-4">
          <span className="text-sm text-gray-500">
            {user?.username}
            {isAdmin && (
              <span className="ml-2 text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded-full font-medium">
                ADMIN
              </span>
            )}
          </span>
          <button onClick={logout} className="text-sm text-gray-500 hover:text-gray-800 transition-colors">
            Sair
          </button>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-6 space-y-4">
        {/* Filters */}
        <div className="bg-white rounded-xl border border-gray-200 p-5">
          <h2 className="text-xs font-semibold text-gray-400 uppercase tracking-wider mb-4">Filtros</h2>

          <div className="grid grid-cols-5 gap-4">
            <div className="flex flex-col gap-1">
              <label className="text-xs text-gray-500 font-medium">Marca</label>
              <input
                placeholder="ex: Toyota"
                value={filters.marca}
                onChange={(e) => setFilters({ ...filters, marca: e.target.value })}
                onKeyDown={(e) => e.key === 'Enter' && applyFilters()}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div className="flex flex-col gap-1">
              <label className="text-xs text-gray-500 font-medium">Ano</label>
              <input
                placeholder="ex: 2022"
                type="number"
                value={filters.ano}
                onChange={(e) => setFilters({ ...filters, ano: e.target.value })}
                onKeyDown={(e) => e.key === 'Enter' && applyFilters()}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div className="flex flex-col gap-1">
              <label className="text-xs text-gray-500 font-medium">Cor</label>
              <input
                placeholder="ex: Branco"
                value={filters.cor}
                onChange={(e) => setFilters({ ...filters, cor: e.target.value })}
                onKeyDown={(e) => e.key === 'Enter' && applyFilters()}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div className="flex flex-col gap-1">
              <label className="text-xs text-gray-500 font-medium">Preço mín (R$)</label>
              <input
                placeholder="ex: 50000"
                type="number"
                value={filters.minPreco}
                onChange={(e) => setFilters({ ...filters, minPreco: e.target.value })}
                onKeyDown={(e) => e.key === 'Enter' && applyFilters()}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div className="flex flex-col gap-1">
              <label className="text-xs text-gray-500 font-medium">Preço máx (R$)</label>
              <input
                placeholder="ex: 200000"
                type="number"
                value={filters.maxPreco}
                onChange={(e) => setFilters({ ...filters, maxPreco: e.target.value })}
                onKeyDown={(e) => e.key === 'Enter' && applyFilters()}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>

          <div className="flex justify-end gap-2 mt-4">
            <button
              onClick={clearFilters}
              className="px-4 py-2 text-sm text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors"
            >
              Limpar
            </button>
            <button
              onClick={applyFilters}
              className="px-4 py-2 text-sm text-white bg-blue-600 rounded-lg hover:bg-blue-700 transition-colors"
            >
              Filtrar
            </button>
          </div>
        </div>

        {/* Table */}
        <div className="bg-white rounded-xl border border-gray-200 overflow-hidden">
          <div className="px-5 py-4 flex items-center justify-between border-b border-gray-100">
            <p className="text-sm text-gray-500">
              {data ? `${data.total} veículo(s) encontrado(s)` : ''}
            </p>
            {isAdmin && (
              <button
                onClick={openCreate}
                className="px-4 py-2 text-sm text-white bg-green-600 rounded-lg hover:bg-green-700 transition-colors"
              >
                + Novo Veículo
              </button>
            )}
          </div>

          {isLoading && (
            <div className="py-16 text-center text-sm text-gray-400">Carregando...</div>
          )}
          {isError && (
            <div className="py-16 text-center text-sm text-red-500">Erro ao carregar veículos.</div>
          )}

          {!isLoading && !isError && (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="bg-gray-50 text-xs text-gray-500 uppercase tracking-wide">
                  <tr>
                    {SORTABLE_COLUMNS.map(({ key, label }) => (
                      <th
                        key={key}
                        onClick={() => handleSort(key)}
                        className={`px-4 py-3 text-left cursor-pointer select-none hover:bg-gray-100 transition-colors ${
                          key === 'preco_usd' ? 'text-right' : ''
                        }`}
                      >
                        {label}
                        <SortIcon active={activeFilters.ordenar_por === key} />
                      </th>
                    ))}
                    <th className="px-4 py-3 text-left">Modelo</th>
                    <th className="px-4 py-3 text-left">Cor</th>
                    <th className="px-4 py-3 text-left">Placa</th>
                    {isAdmin && <th className="px-4 py-3 text-center">Ações</th>}
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-100">
                  {data?.items.length === 0 && (
                    <tr>
                      <td colSpan={isAdmin ? 8 : 7} className="py-12 text-center text-gray-400">
                        Nenhum veículo encontrado.
                      </td>
                    </tr>
                  )}
                  {data?.items.map((v) => (
                    <tr key={v.id} className="hover:bg-gray-50 transition-colors">
                      <td className="px-4 py-3 text-gray-400">#{v.id}</td>
                      <td className="px-4 py-3 font-medium text-gray-800">{v.marca}</td>
                      <td className="px-4 py-3 text-gray-700">{v.ano}</td>
                      <td className="px-4 py-3 text-right text-gray-700">
                        ${v.preco_usd.toLocaleString('en-US', { minimumFractionDigits: 2 })}
                      </td>
                      <td className="px-4 py-3 text-gray-700">{v.modelo}</td>
                      <td className="px-4 py-3 text-gray-700 capitalize">{v.cor}</td>
                      <td className="px-4 py-3">
                        <span className="font-mono text-xs bg-gray-100 px-2 py-1 rounded">
                          {v.placa}
                        </span>
                      </td>
                      {isAdmin && (
                        <td className="px-4 py-3 text-center whitespace-nowrap">
                          <button
                            onClick={() => openEdit(v)}
                            title="Editar"
                            className="inline-flex items-center justify-center w-8 h-8 rounded-lg text-blue-600 hover:bg-blue-50 transition-colors mr-1"
                          >
                            <svg xmlns="http://www.w3.org/2000/svg" className="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                              <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/>
                              <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>
                            </svg>
                          </button>
                          <button
                            onClick={() => setDeleteTarget(v)}
                            title="Excluir"
                            className="inline-flex items-center justify-center w-8 h-8 rounded-lg text-red-500 hover:bg-red-50 transition-colors"
                          >
                            <svg xmlns="http://www.w3.org/2000/svg" className="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                              <polyline points="3 6 5 6 21 6"/>
                              <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/>
                              <path d="M10 11v6M14 11v6"/>
                              <path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
                            </svg>
                          </button>
                        </td>
                      )}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {/* Pagination */}
          {totalPages > 1 && (
            <div className="px-5 py-4 border-t border-gray-100 flex items-center justify-between">
              <button
                onClick={() => setPage((p) => Math.max(0, p - 1))}
                disabled={page === 0}
                className="px-3 py-1.5 text-sm border border-gray-300 rounded-lg disabled:opacity-40 hover:bg-gray-50 transition-colors"
              >
                Anterior
              </button>
              <span className="text-sm text-gray-500">
                Página {page + 1} de {totalPages}
              </span>
              <button
                onClick={() => setPage((p) => Math.min(totalPages - 1, p + 1))}
                disabled={page >= totalPages - 1}
                className="px-3 py-1.5 text-sm border border-gray-300 rounded-lg disabled:opacity-40 hover:bg-gray-50 transition-colors"
              >
                Próxima
              </button>
            </div>
          )}
        </div>
      </main>

      {/* Create/Edit Modal */}
      {modalOpen && (
        <VeiculoModal
          veiculo={editing}
          onClose={() => { setModalOpen(false); setEditing(null); }}
          onSubmit={(formData) => saveMutation.mutateAsync({ id: editing?.id, data: formData })}
          isLoading={saveMutation.isPending}
          error={mutationError}
        />
      )}

      {/* Delete Confirmation */}
      {deleteTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50">
          <div className="bg-white rounded-xl shadow-xl w-full max-w-sm mx-4 p-6">
            <h2 className="text-lg font-semibold text-gray-800 mb-2">Excluir veículo</h2>
            <p className="text-sm text-gray-600 mb-6">
              Deseja excluir{' '}
              <span className="font-medium">{deleteTarget.marca} {deleteTarget.modelo}</span>{' '}
              (<span className="font-mono">{deleteTarget.placa}</span>)?
            </p>
            <div className="flex justify-end gap-3">
              <button
                onClick={() => setDeleteTarget(null)}
                className="px-4 py-2 text-sm text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors"
              >
                Cancelar
              </button>
              <button
                onClick={() => deleteMutation.mutate(deleteTarget.id)}
                disabled={deleteMutation.isPending}
                className="px-4 py-2 text-sm text-white bg-red-600 rounded-lg hover:bg-red-700 disabled:opacity-60 transition-colors"
              >
                {deleteMutation.isPending ? 'Excluindo...' : 'Excluir'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
