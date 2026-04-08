import { useEffect } from 'react';
import { useForm } from 'react-hook-form';
import type { VehicleResponse, VehicleFormData } from '../types';

interface Props {
  veiculo?: VehicleResponse | null;
  onClose: () => void;
  onSubmit: (data: VehicleFormData) => Promise<unknown>;
  isLoading: boolean;
  error?: string | null;
}

const EMPTY: VehicleFormData = {
  marca: '',
  modelo: '',
  ano: new Date().getFullYear(),
  cor: '',
  placa: '',
  preco_brl: '',
};

export default function VeiculoModal({ veiculo, onClose, onSubmit, isLoading, error }: Props) {
  const { register, handleSubmit, reset, formState: { errors } } = useForm<VehicleFormData>();

  useEffect(() => {
    if (veiculo) {
      reset({
        marca: veiculo.marca,
        modelo: veiculo.modelo,
        ano: veiculo.ano,
        cor: veiculo.cor,
        placa: veiculo.placa,
        preco_brl: '',
      });
    } else {
      reset(EMPTY);
    }
  }, [veiculo, reset]);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50">
      <div className="bg-white rounded-xl shadow-xl w-full max-w-md mx-4 p-6">
        <h2 className="text-xl font-semibold text-gray-800 mb-5">
          {veiculo ? 'Editar Veículo' : 'Novo Veículo'}
        </h2>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Marca</label>
              <input
                {...register('marca', { required: 'Obrigatório' })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.marca && <p className="text-red-500 text-xs mt-1">{errors.marca.message}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Modelo</label>
              <input
                {...register('modelo', { required: 'Obrigatório' })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.modelo && <p className="text-red-500 text-xs mt-1">{errors.modelo.message}</p>}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Ano</label>
              <input
                type="number"
                {...register('ano', { required: 'Obrigatório', min: 1886 })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.ano && <p className="text-red-500 text-xs mt-1">Ano inválido</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Cor</label>
              <input
                {...register('cor', { required: 'Obrigatório' })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.cor && <p className="text-red-500 text-xs mt-1">{errors.cor.message}</p>}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Placa</label>
              <input
                {...register('placa', { required: 'Obrigatório' })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm uppercase focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.placa && <p className="text-red-500 text-xs mt-1">{errors.placa.message}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Preço (R$)</label>
              <input
                type="number"
                step="0.01"
                {...register('preco_brl', { required: 'Obrigatório', min: { value: 0.01, message: 'Deve ser maior que zero' } })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              {errors.preco_brl && <p className="text-red-500 text-xs mt-1">{errors.preco_brl.message}</p>}
            </div>
          </div>

          {error && (
            <p className="text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
              {error}
            </p>
          )}

          <div className="flex justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-sm text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors"
            >
              Cancelar
            </button>
            <button
              type="submit"
              disabled={isLoading}
              className="px-4 py-2 text-sm text-white bg-blue-600 rounded-lg hover:bg-blue-700 disabled:opacity-60 transition-colors"
            >
              {isLoading ? 'Salvando...' : 'Salvar'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
