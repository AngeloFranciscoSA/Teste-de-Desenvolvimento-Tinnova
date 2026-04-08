# Tinnova Veículos — Frontend

Interface web para gerenciamento de veículos, desenvolvida com React + TypeScript + Vite.

## Tecnologias

- [React 19](https://react.dev/)
- [TypeScript](https://www.typescriptlang.org/)
- [Vite](https://vite.dev/)
- [Tailwind CSS v4](https://tailwindcss.com/)
- [TanStack Query v5](https://tanstack.com/query/latest)
- [React Router v6](https://reactrouter.com/)
- [Axios](https://axios-http.com/)
- [React Hook Form](https://react-hook-form.com/)

---

## Pré-requisitos

- Node.js 18+
- Backend da API rodando (ver `../backend/README.md`)

---

## Instalação

```bash
npm install
```

---

## Configuração

O frontend se comunica com a API via proxy do Vite. Por padrão aponta para `http://localhost:8000`.

Para alterar o endereço da API, edite `vite.config.ts`:

```ts
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
    },
  },
},
```

---

## Servidor de desenvolvimento

```bash
# Subir o frontend em modo desenvolvimento (reload automático)
npm run dev
```

Acesse: http://localhost:5173

---

## Credenciais para login

As mesmas do seeder do backend:

| username | password | role  |
|----------|----------|-------|
| admin    | admin123 | ADMIN |
| user     | user123  | USER  |

> **ADMIN** tem acesso total (criar, editar, excluir).
> **USER** tem acesso somente leitura.

---

## Funcionalidades

- Login com JWT
- Listagem de veículos com filtros por marca, ano, cor e faixa de preço
- Ordenação por coluna (ID, Marca, Ano, Preço)
- Paginação
- Cadastro, edição e exclusão de veículos (somente ADMIN)

---

## Build de produção

```bash
# Gerar os arquivos estáticos em dist/
npm run build

# Visualizar o build localmente
npm run preview
```

---

## Qualidade de código

```bash
# Verificar problemas de lint
npm run lint
```
