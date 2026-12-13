# -*- coding: utf-8 -*-
"""把公式渲染成 PNG 图片，存到 images/ 目录。"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["mathtext.fontset"] = "cm"
plt.rcParams["font.family"] = "DejaVu Sans"

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(OUT_DIR, "images")
os.makedirs(IMG_DIR, exist_ok=True)

FORMULAS = {
    "hbar":     r"$\hbar = \frac{h}{2\pi} \approx 1.055 \times 10^{-34}\,\mathrm{J\cdot s}$",
    "norm":     r"$\int_{-\infty}^{+\infty} |\Psi(x,t)|^2\, dx = 1$",
    "op_x":     r"$\hat{x} = x$",
    "op_p":     r"$\hat{p} = -i\hbar\,\frac{\partial}{\partial x}$",
    "op_h":     r"$\hat{H} = -\frac{\hbar^2}{2m}\,\frac{\partial^2}{\partial x^2} + V(x)$",
    "meas":     r"$P(a_n) = |c_n|^2,\qquad c_n = \langle\phi_n|\psi\rangle$",
    "collapse": r"$\hat{A}|\psi\rangle \;\rightarrow\; a_n\,|\phi_n\rangle$",
    "tdse":     r"$\hat{H}\,\Psi(x,t) = i\hbar\,\frac{\partial \Psi(x,t)}{\partial t}$",
    "stationary": r"$\Psi(x,t) = \psi(x)\, e^{-iEt/\hbar}$",
    "tidse":    r"$-\frac{\hbar^2}{2m}\,\frac{d^2\psi}{dx^2} + V(x)\psi(x) = E\,\psi(x)$",
    "well_wf":  r"$\psi_n(x) = \sqrt{\frac{2}{L}}\,\sin\left(\frac{n\pi x}{L}\right),\qquad n=1,2,3,\dots$",
    "well_E":   r"$E_n = \frac{n^2\pi^2\hbar^2}{2mL^2}$",
    "ho_E":     r"$E_n = \left(n+\frac{1}{2}\right)\hbar\omega,\qquad n=0,1,2,\dots$",
    "hyd_E":    r"$E_n = -\frac{13.6\,\mathrm{eV}}{n^2},\qquad n=1,2,3,\dots$",
    "uncert":   r"$\Delta x\,\Delta p \geq \frac{\hbar}{2}$",
    "comm":     r"$[\hat{x},\hat{p}] = \hat{x}\hat{p}-\hat{p}\hat{x} = i\hbar$",
    "gen_uncert": r"$\Delta A\,\Delta B \geq \frac{1}{2}\,|\langle[\hat{A},\hat{B}]\rangle|$",
    "matrix":   r"$|\psi\rangle = \sum_n c_n |\phi_n\rangle,\qquad \langle\phi_m|\phi_n\rangle = \delta_{mn}$",
    "qubit":    r"$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$",
}


def render(name, tex, dpi=150, fontsize=24):
    fig = plt.figure()
    t = fig.text(0.5, 0.5, tex, fontsize=fontsize, color="black",
                 ha="center", va="center")
    fig.savefig(os.path.join(IMG_DIR, name + ".png"), format="png",
                dpi=dpi, transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


if __name__ == "__main__":
    for k, v in FORMULAS.items():
        render(k, v)
    print("rendered", len(FORMULAS), "formulas into", IMG_DIR)