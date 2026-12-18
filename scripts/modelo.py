"""Datos, transformación por cuantiles y modelos de densidad condicional para el estudio de ceros de zeta.
Nunca toca la partición de prueba salvo que se pida explícitamente con parte="prueba"."""

import numpy as np

TRAMO, PURGA, PATRON = 20_000, 512, "EEEVP"  # E entrenamiento, V validación, P prueba


def segmentos_zeta(s, logt):
    """Tramos contiguos asignados por el patrón fijo, con purga donde cambia la partición."""
    tramos = [(i, min(i + TRAMO, len(s))) for i in range(0, len(s), TRAMO)]
    parte = [PATRON[k % len(PATRON)] for k in range(len(tramos))]
    out = {"E": [], "V": [], "P": []}
    for k, (a, b) in enumerate(tramos):
        if k > 0 and parte[k - 1] != parte[k]:
            a += PURGA
        if k + 1 < len(tramos) and parte[k + 1] != parte[k]:
            b -= PURGA
        if b - a > 0:
            out[parte[k]].append((s[a:b], logt[a:b], k))
    return out


def segmentos_cue(filas):
    """Matrices completas asignadas 60/20/20 por índice; altura constante (0)."""
    n = len(filas)
    corte = [int(0.6 * n), int(0.8 * n)]
    out = {"E": [], "V": [], "P": []}
    for k, f in enumerate(filas):
        p = "E" if k < corte[0] else ("V" if k < corte[1] else "P")
        out[p].append((f, np.zeros_like(f), k))
    return out


class Cuantiles:
    """CDF empírica condicionada a la altura (deciles de log t), ajustada solo con entrenamiento."""

    def __init__(self, segs, nbins=10):
        s = np.concatenate([x[0] for x in segs])
        lt = np.concatenate([x[1] for x in segs])
        self.cortes = np.unique(np.quantile(lt, np.linspace(0, 1, nbins + 1)[1:-1]))
        b = np.searchsorted(self.cortes, lt)
        self.tablas = [np.sort(s[b == j]) for j in range(len(self.cortes) + 1)]

    def __call__(self, s, lt):
        b = np.searchsorted(self.cortes, lt)
        y = np.empty_like(s)
        for j, t in enumerate(self.tablas):
            m = b == j
            y[m] = (np.searchsorted(t, s[m]) + 0.5) / (len(t) + 1)
        return np.clip(y, 1e-6, 1 - 1e-6)


def ventanas(segs, cuant, ctx, lt_media, lt_desv):
    """Ventanas (historial de ctx separaciones → siguiente) dentro de cada segmento, sin cruzarlos."""
    X, A, Y, G = [], [], [], []
    for s, lt, k in segs:
        y = cuant(s, lt)
        z = np.log(y / (1 - y))
        if len(z) <= ctx:
            continue
        idx = np.arange(ctx, len(z))
        X.append(np.stack([z[i - ctx : i] for i in idx]).astype(np.float32))
        A.append(((lt[idx] - lt_media) / lt_desv).astype(np.float32))
        Y.append(y[idx].astype(np.float32))
        G.append(np.full(len(idx), k))
    return np.concatenate(X), np.concatenate(A), np.concatenate(Y), np.concatenate(G)


def construir(tipo, ctx, ancho=128, capas=4, K=8):
    import torch
    from torch import nn

    class Red(nn.Module):
        def __init__(self):
            super().__init__()
            self.tipo = tipo
            if tipo == "lineal":
                self.cabeza = nn.Linear(ctx + 1, 3 * K)
            else:
                self.entrada = nn.Linear(2, ancho)
                self.pos = nn.Parameter(torch.zeros(ctx, ancho))
                capa = nn.TransformerEncoderLayer(ancho, 4, 2 * ancho, dropout=0.0, batch_first=True)
                self.enc = nn.TransformerEncoder(capa, capas)
                self.cabeza = nn.Linear(ancho, 3 * K)

        def forward(self, x, a):
            if self.tipo == "lineal":
                return self.cabeza(torch.cat([x, a[:, None]], 1))
            if self.tipo == "sin_historial":
                x = torch.zeros_like(x)
            h = self.entrada(torch.stack([x, a[:, None].expand_as(x)], -1)) + self.pos
            return self.cabeza(self.enc(h)[:, -1])

    return Red()


def log2_densidad(params, y):
    """Densidad en y∈(0,1) de una mezcla de K logísticas sobre z = logit(y), en bits."""
    import torch

    K = params.shape[1] // 3
    w, mu, ls = params[:, :K], params[:, K : 2 * K], params[:, 2 * K :].clamp(-7, 5)
    z = torch.log(y / (1 - y))[:, None]
    u = (z - mu) * torch.exp(-ls)
    logpz = torch.logsumexp(torch.log_softmax(w, 1) - ls + u - 2 * torch.nn.functional.softplus(u), 1)
    return (logpz - torch.log(y * (1 - y))) / np.log(2)


def entrenar_y_evaluar(tipo, ent, eva, ctx, pasos, lr, capas, semilla, lote=1024, disp="cpu"):
    """Entrena con ent y devuelve log2 densidad por ventana en eva (y su grupo)."""
    import torch

    torch.manual_seed(semilla)
    rng = np.random.default_rng(semilla)
    red = construir(tipo, ctx, capas=capas).to(disp)
    opt = torch.optim.AdamW(red.parameters(), lr=lr, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, lr, total_steps=pasos, pct_start=0.05)
    X, A, Y = (torch.from_numpy(v).to(disp) for v in ent[:3])
    for _ in range(pasos):
        i = torch.from_numpy(rng.integers(0, len(Y), lote)).to(disp)
        perdida = -log2_densidad(red(X[i], A[i]), Y[i]).mean()
        opt.zero_grad()
        perdida.backward()
        opt.step()
        sched.step()
    red.eval()
    salida = []
    with torch.no_grad():
        Xe, Ae, Ye = (torch.from_numpy(v).to(disp) for v in eva[:3])
        for j in range(0, len(Ye), 8192):
            salida.append(log2_densidad(red(Xe[j : j + 8192], Ae[j : j + 8192]), Ye[j : j + 8192]).cpu().numpy())
    return np.concatenate(salida), eva[3]
