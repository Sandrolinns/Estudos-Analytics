import { useMemo, useState } from "react";

const PAISES = [
  { nome: "Brasil", bandeira: "🇧🇷" },
  { nome: "Argentina", bandeira: "🇦🇷" },
  { nome: "Chile", bandeira: "🇨🇱" },
  { nome: "Peru", bandeira: "🇵🇪" },
  { nome: "Colômbia", bandeira: "🇨🇴" },
  { nome: "Uruguai", bandeira: "🇺🇾" },
  { nome: "Bolívia", bandeira: "🇧🇴" },
  { nome: "Paraguai", bandeira: "🇵🇾" },
  { nome: "Venezuela", bandeira: "🇻🇪" },
  { nome: "Equador", bandeira: "🇪🇨" },
  { nome: "Guiana", bandeira: "🇬🇾" },
  { nome: "Suriname", bandeira: "🇸🇷" },
];

// Remove acentos e ignora maiúsculas: "colombia" encontra "Colômbia"
const normalizar = (texto) =>
  texto.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();

export default function ListaPaises() {
  const [busca, setBusca] = useState("");

  const filtrados = useMemo(() => {
    const termo = normalizar(busca);
    return PAISES.filter((p) => normalizar(p.nome).includes(termo));
  }, [busca]);

  return (
    <div className="paises">
      <style>{CSS}</style>

      <input
        type="search"
        className="paises__busca"
        placeholder="Buscar país..."
        value={busca}
        onChange={(e) => setBusca(e.target.value)}
        aria-label="Buscar país"
      />

      {filtrados.length > 0 ? (
        <ul className="paises__grade">
          {filtrados.map((p) => (
            <li key={p.nome} className="paises__card">
              <span className="paises__bandeira" aria-hidden="true">
                {p.bandeira}
              </span>
              <span className="paises__nome">{p.nome}</span>
            </li>
          ))}
        </ul>
      ) : (
        <p className="paises__vazio">Nenhum resultado</p>
      )}
    </div>
  );
}

const CSS = `
.paises { max-width: 720px; margin: 2rem auto; padding: 0 1rem; font-family: system-ui, sans-serif; }
.paises__busca { width: 100%; box-sizing: border-box; padding: .75rem 1rem; font-size: 1rem;
  border: 1px solid #ccc; border-radius: 8px; margin-bottom: 1.25rem; }
.paises__busca:focus { outline: 2px solid #4f7cff; border-color: transparent; }
.paises__grade { list-style: none; margin: 0; padding: 0; display: grid;
  grid-template-columns: repeat(auto-fill, minmax(160px, 1fr)); gap: 12px; }
.paises__card { display: flex; align-items: center; gap: .75rem; padding: .85rem 1rem;
  border: 1px solid #e2e2e2; border-radius: 10px; background: #fff; box-shadow: 0 1px 2px rgba(0,0,0,.05); }
.paises__bandeira { font-size: 2rem; line-height: 1; }
.paises__nome { font-weight: 600; color: #222; }
.paises__vazio { text-align: center; color: #777; padding: 2rem 0; }
`;
