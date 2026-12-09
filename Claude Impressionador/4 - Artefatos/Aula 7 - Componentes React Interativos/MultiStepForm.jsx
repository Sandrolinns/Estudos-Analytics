import { useState } from "react";
import * as XLSX from "xlsx";

const STEPS = ["Dados pessoais", "Perfil profissional", "Confirmação"];
const AREAS = [
  "Tecnologia",
  "Logística",
  "Saúde",
  "Educação",
  "Financeiro",
  "Marketing",
  "Vendas",
  "Outra",
];
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const INITIAL = { nome: "", email: "", cargo: "", area: "" };

// Valida apenas os campos da etapa atual. Retorna objeto { campo: "mensagem" }.
function validate(step, data) {
  const errors = {};
  if (step === 0) {
    if (data.nome.trim().length < 3) errors.nome = "Informe seu nome completo (mín. 3 caracteres).";
    if (!data.email.trim()) errors.email = "Informe seu e-mail.";
    else if (!EMAIL_RE.test(data.email.trim())) errors.email = "E-mail inválido.";
  }
  if (step === 1) {
    if (!data.cargo.trim()) errors.cargo = "Informe seu cargo.";
    if (!data.area) errors.area = "Selecione uma área de atuação.";
  }
  return errors;
}

// Gera um .xlsx no navegador com uma linha de cabeçalho + uma linha de dados
// e dispara o download. Abre normalmente no ONLYOFFICE.
function downloadXlsx(data) {
  const rows = [
    ["Nome", "E-mail", "Cargo", "Área de atuação", "Data do cadastro"],
    [data.nome, data.email, data.cargo, data.area, new Date().toLocaleString("pt-BR")],
  ];
  const ws = XLSX.utils.aoa_to_sheet(rows);
  ws["!cols"] = [{ wch: 28 }, { wch: 32 }, { wch: 24 }, { wch: 22 }, { wch: 20 }];
  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, ws, "Cadastro");
  XLSX.writeFile(wb, "cadastro.xlsx");
}

export default function MultiStepForm({ onSubmit }) {
  const [step, setStep] = useState(0);
  const [data, setData] = useState(INITIAL);
  const [errors, setErrors] = useState({});
  const [done, setDone] = useState(false);

  const progress = ((step + 1) / STEPS.length) * 100;

  function handleChange(e) {
    const { name, value } = e.target;
    setData((d) => ({ ...d, [name]: value }));
    // limpa o erro do campo assim que o usuário corrige
    if (errors[name]) setErrors((er) => ({ ...er, [name]: undefined }));
  }

  function next() {
    const errs = validate(step, data);
    setErrors(errs);
    if (Object.keys(errs).length === 0) setStep((s) => s + 1);
  }

  function back() {
    setErrors({});
    setStep((s) => s - 1);
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (step < STEPS.length - 1) return next(); // Enter nas etapas 1 e 2 = "Próximo"
    onSubmit?.(data);
    setDone(true);
  }

  function reset() {
    setData(INITIAL);
    setErrors({});
    setStep(0);
    setDone(false);
  }

  if (done) {
    return (
      <div className="msf">
        <style>{css}</style>
        <div className="msf-card msf-success">
          <div className="msf-check">✓</div>
          <h2>Cadastro concluído!</h2>
          <p>Obrigado, {data.nome.split(" ")[0]}. Enviamos a confirmação para {data.email}.</p>
          <div style={{ display: "flex", gap: 10, justifyContent: "center", flexWrap: "wrap" }}>
            <button type="button" className="msf-btn msf-primary" onClick={() => downloadXlsx(data)}>
              Baixar planilha (.xlsx)
            </button>
            <button type="button" className="msf-btn" onClick={reset}>
              Novo cadastro
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="msf">
      <style>{css}</style>
      <form className="msf-card" onSubmit={handleSubmit} noValidate>
        {/* Barra de progresso */}
        <div className="msf-progress-head">
          <span>
            Etapa {step + 1} de {STEPS.length}
          </span>
          <strong>{STEPS[step]}</strong>
        </div>
        <div
          className="msf-bar"
          role="progressbar"
          aria-valuemin={1}
          aria-valuemax={STEPS.length}
          aria-valuenow={step + 1}
          aria-label={`Etapa ${step + 1} de ${STEPS.length}`}
        >
          <div className="msf-bar-fill" style={{ width: `${progress}%` }} />
        </div>
        <ol className="msf-steps">
          {STEPS.map((label, i) => (
            <li key={label} className={i < step ? "done" : i === step ? "active" : ""}>
              <span>{i < step ? "✓" : i + 1}</span>
              {label}
            </li>
          ))}
        </ol>

        {/* Etapa 1 */}
        {step === 0 && (
          <>
            <Field label="Nome completo" error={errors.nome}>
              <input name="nome" value={data.nome} onChange={handleChange} autoComplete="name" autoFocus />
            </Field>
            <Field label="E-mail" error={errors.email}>
              <input name="email" type="email" value={data.email} onChange={handleChange} autoComplete="email" />
            </Field>
          </>
        )}

        {/* Etapa 2 */}
        {step === 1 && (
          <>
            <Field label="Cargo" error={errors.cargo}>
              <input name="cargo" value={data.cargo} onChange={handleChange} autoComplete="organization-title" autoFocus />
            </Field>
            <Field label="Área de atuação" error={errors.area}>
              <select name="area" value={data.area} onChange={handleChange}>
                <option value="">Selecione...</option>
                {AREAS.map((a) => (
                  <option key={a} value={a}>
                    {a}
                  </option>
                ))}
              </select>
            </Field>
          </>
        )}

        {/* Etapa 3 */}
        {step === 2 && (
          <dl className="msf-summary">
            <Row label="Nome" value={data.nome} onEdit={() => setStep(0)} />
            <Row label="E-mail" value={data.email} onEdit={() => setStep(0)} />
            <Row label="Cargo" value={data.cargo} onEdit={() => setStep(1)} />
            <Row label="Área de atuação" value={data.area} onEdit={() => setStep(1)} />
          </dl>
        )}

        {/* Navegação */}
        <div className="msf-actions">
          <button type="button" className="msf-btn" onClick={back} disabled={step === 0}>
            Voltar
          </button>
          {step < STEPS.length - 1 ? (
            <button type="button" className="msf-btn msf-primary" onClick={next}>
              Próximo
            </button>
          ) : (
            <button type="submit" className="msf-btn msf-primary">
              Confirmar cadastro
            </button>
          )}
        </div>
      </form>
    </div>
  );
}

function Field({ label, error, children }) {
  return (
    <label className={`msf-field ${error ? "has-error" : ""}`}>
      <span>{label}</span>
      {children}
      {error && <small role="alert">{error}</small>}
    </label>
  );
}

function Row({ label, value, onEdit }) {
  return (
    <div className="msf-row">
      <dt>{label}</dt>
      <dd>{value}</dd>
      <button type="button" className="msf-link" onClick={onEdit}>
        Editar
      </button>
    </div>
  );
}

const css = `
.msf{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;display:flex;justify-content:center;padding:24px;color:#1f2937}
.msf *{box-sizing:border-box}
.msf-card{width:100%;max-width:460px;background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:24px;box-shadow:0 4px 18px rgba(0,0,0,.06)}
.msf-progress-head{display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;color:#6b7280}
.msf-progress-head strong{color:#111827}
.msf-bar{height:8px;background:#e5e7eb;border-radius:99px;overflow:hidden}
.msf-bar-fill{height:100%;background:#4f46e5;border-radius:99px;transition:width .3s ease}
.msf-steps{display:flex;justify-content:space-between;list-style:none;padding:0;margin:14px 0 22px;font-size:12px;color:#9ca3af;gap:6px}
.msf-steps li{display:flex;align-items:center;gap:6px}
.msf-steps li span{display:inline-flex;width:20px;height:20px;border-radius:50%;background:#e5e7eb;color:#6b7280;align-items:center;justify-content:center;font-size:11px;font-weight:600}
.msf-steps li.active{color:#111827;font-weight:600}
.msf-steps li.active span{background:#4f46e5;color:#fff}
.msf-steps li.done span{background:#10b981;color:#fff}
.msf-field{display:flex;flex-direction:column;gap:6px;margin-bottom:16px;font-size:14px}
.msf-field span{font-weight:600}
.msf-field input,.msf-field select{padding:10px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:15px;background:#fff}
.msf-field input:focus,.msf-field select:focus{outline:2px solid #c7d2fe;border-color:#4f46e5}
.msf-field.has-error input,.msf-field.has-error select{border-color:#dc2626}
.msf-field small{color:#dc2626}
.msf-summary{margin:0 0 8px}
.msf-row{display:grid;grid-template-columns:120px 1fr auto;gap:8px;align-items:baseline;padding:10px 0;border-bottom:1px solid #f3f4f6;font-size:14px}
.msf-row dt{color:#6b7280}
.msf-row dd{margin:0;font-weight:600;word-break:break-word}
.msf-link{background:none;border:0;color:#4f46e5;cursor:pointer;font-size:13px}
.msf-actions{display:flex;justify-content:space-between;margin-top:22px}
.msf-btn{padding:10px 18px;border-radius:8px;border:1px solid #d1d5db;background:#fff;font-size:15px;cursor:pointer}
.msf-btn:disabled{opacity:.45;cursor:not-allowed}
.msf-primary{background:#4f46e5;border-color:#4f46e5;color:#fff}
.msf-primary:hover{background:#4338ca}
.msf-success{text-align:center}
.msf-check{width:56px;height:56px;margin:0 auto 12px;border-radius:50%;background:#10b981;color:#fff;font-size:28px;display:flex;align-items:center;justify-content:center}
`;
