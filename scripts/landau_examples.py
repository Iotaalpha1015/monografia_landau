#!/usr/bin/env python3
"""
landau_examples.py
==================
Physical scales for a GaAs/AlGaAs two-dimensional electron gas (2DEG)
under a perpendicular magnetic field B in [0, 10] T.

Computed quantities
-------------------
1. Cyclotron energy     ℏω_c  =  ℏ e B / m*       [meV]
2. Zeeman splitting     ΔE_Z  = |g*| μ_B B         [meV]
3. Magnetic length      ℓ_B   = √(ℏ / eB)          [nm]
4. Landau degeneracy    n_B   = eB / h = B / Φ_0   [cm⁻²]
5. Integer filling      ν     = n_e / n_B           [dimensionless]

Material parameters (GaAs)
--------------------------
  Effective mass   m* = 0.067 m_e
  Effective g-fac  g* = −0.44
  2DEG density     n_e = 2.0 × 10¹¹ cm⁻²  (representative Hall bar value)

Output
------
  output/plots/gaas_scales.pdf   (4-panel, publication-ready PDF)

Usage
-----
  python scripts/landau_examples.py
"""

import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ── Ensure output directory exists ───────────────────────────────────────────
OUT_DIR = os.path.join("output", "plots")
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
#   SECTION 1 — Physical constants (SI)
# ============================================================
HBAR   = 1.054571817e-34    # J·s       reduced Planck constant
H_P    = 6.626070040e-34    # J·s       Planck constant
E_ELEM = 1.602176634e-19    # C         elementary charge
M_E    = 9.1093837015e-31   # kg        free-electron mass
MU_B   = 9.2740100783e-24   # J/T       Bohr magneton
K_B    = 8.617333262e-5     # eV/K      Boltzmann constant (used as meV reference)
PHI_0  = H_P / E_ELEM       # Wb = V·s  magnetic flux quantum  h/e ≈ 4.136×10⁻¹⁵ Wb

# ============================================================
#   SECTION 2 — GaAs/AlGaAs material parameters
# ============================================================
M_STAR   = 0.067 * M_E      # kg        GaAs effective mass
G_STAR   = -0.44            # —         GaAs effective g-factor (orbital quenching)
N_E_CM2  = 2.0e11           # cm⁻²      representative 2DEG sheet density
N_E      = N_E_CM2 * 1e4    # m⁻²       converted to SI

# ============================================================
#   SECTION 3 — Magnetic field arrays (vectorized, no loops)
# ============================================================
# Use a non-zero lower bound for quantities that diverge at B = 0 (ℓ_B, ν)
N_PTS  = 2000
B      = np.linspace(0.05, 10.0, N_PTS)   # T   (ℓ_B, n_B, ν)
B_FULL = np.linspace(0.00, 10.0, N_PTS)   # T   (linear quantities: ℏω_c, ΔE_Z)

# ============================================================
#   SECTION 4 — Derived physical quantities (all vectorized)
# ============================================================

# 4.1  Cyclotron energy  ℏω_c = ℏ e B / m*   [meV]
omega_c    = E_ELEM * B_FULL / M_STAR          # rad/s  (cyclotron angular frequency)
E_cyc_meV  = HBAR * omega_c / (E_ELEM * 1e-3)  # meV

# 4.2  Zeeman splitting  ΔE_Z = |g*| μ_B B   [meV]
E_Z_meV    = abs(G_STAR) * MU_B * B_FULL / (E_ELEM * 1e-3)   # meV

# 4.3  Magnetic length   ℓ_B = √(ℏ / eB)    [nm]
ell_B_nm   = np.sqrt(HBAR / (E_ELEM * B)) * 1e9               # nm

# 4.4  Landau level degeneracy per unit area  n_B = eB / h    [cm⁻²]
n_B_cm2    = (E_ELEM * B / H_P) * 1e-4                        # cm⁻²

# 4.5  Integer filling factor  ν = n_e / n_B  (dimensionless)
nu         = N_E / (E_ELEM * B / H_P)

# ============================================================
#   SECTION 5 — Sanity checks (printed to stdout)
# ============================================================
B1 = 1.0  # T reference field
print("=" * 55)
print(f"  Sanity checks at B = {B1} T")
print("=" * 55)
print(f"  ℏω_c  = {HBAR * E_ELEM * B1 / M_STAR / (E_ELEM*1e-3):.4f} meV"
      "  (expected ≈ 1.7276 meV)")
print(f"  ΔE_Z  = {abs(G_STAR)*MU_B*B1/(E_ELEM*1e-3):.5f} meV"
      "  (expected ≈ 0.02550 meV)")
print(f"  ℓ_B   = {np.sqrt(HBAR/(E_ELEM*B1))*1e9:.4f} nm"
      "   (expected ≈ 25.6563 nm)")
print(f"  n_B   = {E_ELEM*B1/H_P*1e-4:.4e} cm⁻²"
      " (expected ≈ 2.418×10¹⁰ cm⁻²)")
print(f"  ν(B=B₁,n_e=2×10¹¹) = {N_E/(E_ELEM*B1/H_P):.2f}")
print()

# QHE plateau positions for the chosen n_e
print(f"  Integer QHE crossings for n_e = {N_E_CM2:.1e} cm⁻²:")
for nu_int in range(1, 9):
    B_nu = N_E * H_P / (E_ELEM * nu_int)
    if B_nu <= 10.0:
        print(f"    ν = {nu_int}  →  B = {B_nu:.3f} T")
print("=" * 55)

# ============================================================
#   SECTION 6 — Publication-quality figure
# ============================================================
matplotlib.rcParams.update({
    "font.family":        "serif",
    "font.size":          11,
    "axes.labelsize":     12,
    "axes.titlesize":     12,
    "xtick.labelsize":    10,
    "ytick.labelsize":    10,
    "legend.fontsize":    9.5,
    "legend.framealpha":  0.85,
    "figure.dpi":         150,
    "axes.linewidth":     1.2,
    "axes.grid":          True,
    "grid.alpha":         0.30,
    "grid.linestyle":     "--",
    "grid.linewidth":     0.7,
    "axes.spines.top":    False,
    "axes.spines.right":  False,
    "pdf.fonttype":       42,   # Type-3 → Type-42: embed fonts for IEEE/APS
    "ps.fonttype":        42,
})

# Color palette — colorblind-accessible
C = {
    "cyc":     "#1a6faf",   # steel blue
    "zeeman":  "#c0392b",   # crimson
    "mag_len": "#27ae60",   # emerald green
    "filling": "#7d3c98",   # violet
    "ref":     "#7f8c8d",   # neutral gray
}

fig, axes = plt.subplots(2, 2, figsize=(10.5, 7.8))
fig.suptitle(
    r"GaAs/AlGaAs 2DEG: Landau level scales"
    "\n"
    r"($m^* = 0.067\,m_e$, $\;g^* = -0.44$, $\;n_e = 2\times10^{11}\,\mathrm{cm}^{-2}$)",
    fontsize=12.5,
    fontweight="bold",
)

ax1, ax2, ax3, ax4 = axes.flat

# ── Panel (a): Cyclotron energy ──────────────────────────────────────────────
ax1.plot(B_FULL, E_cyc_meV, color=C["cyc"], lw=2.2,
         label=r"$\hbar\omega_c = \hbar e B / m^*$")

kBT_4K  = K_B * 4.2  * 1e3   # meV
kBT_77K = K_B * 77.0 * 1e3   # meV
ax1.axhline(kBT_4K,  ls=":",  color=C["ref"], lw=1.4,
            label=rf"$k_B T$ (4.2 K) = {kBT_4K:.3f} meV")
ax1.axhline(kBT_77K, ls="-.", color=C["ref"], lw=1.4,
            label=rf"$k_B T$ (77 K) = {kBT_77K:.2f} meV")
ax1.set_xlabel(r"$B$ (T)")
ax1.set_ylabel(r"$\hbar\omega_c$ (meV)")
ax1.set_title(r"(a) Cyclotron energy")
ax1.set_xlim(0, 10)
ax1.set_ylim(0, None)
ax1.legend(loc="upper left")

# ── Panel (b): Zeeman splitting ──────────────────────────────────────────────
ax2.plot(B_FULL, E_Z_meV, color=C["zeeman"], lw=2.2,
         label=r"$|\Delta E_Z| = |g^*|\,\mu_B B$")
ax2.annotate(
    rf"$\Delta E_Z / \hbar\omega_c = {abs(G_STAR)*MU_B*M_STAR/(HBAR*E_ELEM):.4f}$",
    xy=(8.0, abs(G_STAR) * MU_B * 8.0 / (E_ELEM * 1e-3)),
    xytext=(4.5, 0.19),
    fontsize=9,
    color=C["zeeman"],
    arrowprops=dict(arrowstyle="->", color=C["zeeman"], lw=1.0),
)
ax2.set_xlabel(r"$B$ (T)")
ax2.set_ylabel(r"$|\Delta E_Z|$ (meV)")
ax2.set_title(r"(b) Zeeman splitting ($g^* = -0.44$)")
ax2.set_xlim(0, 10)
ax2.set_ylim(0, None)
ax2.legend(loc="upper left")

# ── Panel (c): Magnetic length ───────────────────────────────────────────────
ax3.plot(B, ell_B_nm, color=C["mag_len"], lw=2.2,
         label=r"$\ell_B = \sqrt{\hbar / eB}$")
ax3.axhline(np.sqrt(HBAR / (E_ELEM * 1.0)) * 1e9, ls=":", color=C["ref"], lw=1.4,
            label=r"$\ell_B(1\,\mathrm{T}) \approx 25.66\,\mathrm{nm}$")
ax3.set_xlabel(r"$B$ (T)")
ax3.set_ylabel(r"$\ell_B$ (nm)")
ax3.set_title(r"(c) Magnetic length")
ax3.set_xlim(0, 10)
ax3.set_ylim(0, None)
ax3.legend(loc="upper right")

# ── Panel (d): Integer filling factor ───────────────────────────────────────
ax4.plot(B, nu, color=C["filling"], lw=2.2,
         label=rf"$n_e = {N_E_CM2:.0e}\ \mathrm{{cm}}^{{-2}}$")

# Dashed horizontal lines at each integer ν with B-crossing annotations
for nu_int in range(1, 9):
    B_nu = N_E * H_P / (E_ELEM * nu_int)
    if 0.05 < B_nu <= 10.0:
        ax4.axhline(nu_int, ls="--", color=C["ref"], lw=0.85, alpha=0.55)
        ax4.axvline(B_nu,   ls=":",  color=C["ref"], lw=0.85, alpha=0.40)
        offset_x = 0.25 if B_nu < 9.0 else -1.2
        ax4.text(B_nu + offset_x, nu_int + 0.25,
                 rf"$\nu={nu_int}$, $B={B_nu:.2f}\,\mathrm{{T}}$",
                 fontsize=7.5, color="#4a235a", va="bottom")

ax4.set_xlabel(r"$B$ (T)")
ax4.set_ylabel(r"Filling factor $\nu = n_e h / eB$")
ax4.set_title(r"(d) Integer filling factor (IQHE)")
ax4.set_xlim(0, 10)
ax4.set_ylim(0, 10)
ax4.legend(loc="upper right")
ax4.yaxis.set_major_locator(ticker.MultipleLocator(1))

# ── Save ─────────────────────────────────────────────────────────────────────
fig.tight_layout()
out_path = os.path.join(OUT_DIR, "gaas_scales.pdf")
fig.savefig(out_path, bbox_inches="tight", dpi=200)
print(f"Plot saved  →  {out_path}")
plt.close(fig)
