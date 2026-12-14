import React, { useState } from 'react';
import { Calculator } from 'lucide-react';

export function FormulaCalculators() {
  // 1. Fertilizer Dose & Oxide Conversion
  const [reqN, setReqN] = useState(120);
  const [fertPct, setFertPct] = useState(46); // Urea 46%
  const [pOxide, setPOxide] = useState(60);
  const [kOxide, setKOxide] = useState(40);

  // 2. Soil Available Water Depth
  const [fc, setFc] = useState(0.24);
  const [pwp, setPwp] = useState(0.12);
  const [bd, setBd] = useState(1.3);
  const [depthM, setDepthM] = useState(0.6);

  // 3. Gypsum Requirement
  const [cec, setCec] = useState(20);
  const [espInit, setEspInit] = useState(30);
  const [espTarget, setEspTarget] = useState(10);
  const [grBd, setGrBd] = useState(1.3);
  const [grDepth, setGrDepth] = useState(0.15);

  // 4. USLE & Rational Runoff
  const [rF, setRF] = useState(400);
  const [kF, setKF] = useState(0.03);
  const [lsF, setLSF] = useState(1.2);
  const [cF, setCF] = useState(0.2);
  const [pF, setPF] = useState(0.5);

  const [runC, setRunC] = useState(0.4);
  const [runI, setRunI] = useState(30);
  const [runA, setRunA] = useState(20);

  // 5. Pure Live Seed & Irrigation GIR
  const [physP, setPhysP] = useState(96);
  const [germ, setGerm] = useState(85);
  const [nir, setNir] = useState(60);
  const [ae, setAe] = useState(0.75);

  const fertMass = fertPct > 0 ? (100 * reqN) / fertPct : 0;
  const dawMm = (fc - pwp) * bd * depthM * 1000;
  const naCmol = ((espInit - espTarget) / 100) * cec;
  const soilMassHa = grBd * 1000 * 10000 * grDepth; // kg/ha
  const pureGypsumTha = (naCmol / 100) * 86.09 * (soilMassHa / 1e6);
  const usleLoss = rF * kF * lsF * cF * pF;
  const peakQ = (runC * runI * runA) / 360;
  const plsPct = (physP * germ) / 100;
  const girMm = ae > 0 ? nir / ae : 0;

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#2E6A3E]">
        <Calculator className="w-4 h-4" /> Interactive ICAR Exam Numerical Lab (Change Any Input Live)
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {/* Fertilizer & P/K Oxide */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            Fertilizer Mass & Oxide Converter
          </div>
          <div className="grid grid-cols-2 gap-2">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Nutrient Req (kg/ha)</span>
              <input
                type="number"
                value={reqN}
                onChange={(e) => setReqN(Number(e.target.value))}
                className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code"
              />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Product % (Urea=46)</span>
              <input
                type="number"
                value={fertPct}
                onChange={(e) => setFertPct(Number(e.target.value))}
                className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code"
              />
            </label>
          </div>
          <div className="p-2.5 rounded-xl bg-[#E8F1EA]/70 dark:bg-[#2E6A3E]/20 font-mono-code font-bold text-[#2E6A3E] dark:text-emerald-300">
            Product Mass = {fertMass.toFixed(2)} kg/ha
          </div>
          <div className="grid grid-cols-2 gap-2 pt-1 border-t border-[var(--border-subtle)]">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">P₂O₅ → P (×0.44)</span>
              <input
                type="number"
                value={pOxide}
                onChange={(e) => setPOxide(Number(e.target.value))}
                className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code"
              />
              <div className="font-mono-code text-[11px] font-semibold text-[var(--ink-primary)]">
                = {(pOxide * 0.44).toFixed(2)} kg P
              </div>
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">K₂O → K (×0.83)</span>
              <input
                type="number"
                value={kOxide}
                onChange={(e) => setKOxide(Number(e.target.value))}
                className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code"
              />
              <div className="font-mono-code text-[11px] font-semibold text-[var(--ink-primary)]">
                = {(kOxide * 0.83).toFixed(2)} kg K
              </div>
            </label>
          </div>
        </div>

        {/* Soil Available Water Depth */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            Available Soil-Water Depth (d_aw)
          </div>
          <div className="grid grid-cols-2 gap-2">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">FC (g/g)</span>
              <input type="number" step="0.01" value={fc} onChange={(e) => setFc(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">PWP (g/g)</span>
              <input type="number" step="0.01" value={pwp} onChange={(e) => setPwp(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Bulk Density (Mg/m³)</span>
              <input type="number" step="0.05" value={bd} onChange={(e) => setBd(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Root Depth D (m)</span>
              <input type="number" step="0.1" value={depthM} onChange={(e) => setDepthM(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
          </div>
          <div className="p-2.5 rounded-xl bg-[#F6EBE3]/80 dark:bg-[#8B4724]/20 font-mono-code font-bold text-[#8B4724] dark:text-amber-300">
            d_aw = {dawMm.toFixed(1)} mm ({(dawMm * 10).toFixed(0)} m³/ha)
          </div>
        </div>

        {/* Gypsum Requirement */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            Alkali Soil Gypsum Equivalent
          </div>
          <div className="grid grid-cols-3 gap-2">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">CEC</span>
              <input type="number" value={cec} onChange={(e) => setCec(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">ESP_i %</span>
              <input type="number" value={espInit} onChange={(e) => setEspInit(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">ESP_f %</span>
              <input type="number" value={espTarget} onChange={(e) => setEspTarget(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">BD (Mg/m³)</span>
              <input type="number" step="0.05" value={grBd} onChange={(e) => setGrBd(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1 col-span-2">
              <span className="text-[var(--ink-muted)]">Depth (m)</span>
              <input type="number" step="0.05" value={grDepth} onChange={(e) => setGrDepth(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
          </div>
          <div className="p-2.5 rounded-xl bg-[#F6EBE3]/80 dark:bg-[#8B4724]/20 font-mono-code font-bold text-[#8B4724] dark:text-amber-300">
            Na displaced = {naCmol.toFixed(2)} cmol_c/kg · Pure Gypsum ≈ {pureGypsumTha.toFixed(2)} t/ha
          </div>
        </div>

        {/* USLE Soil Erosion */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            USLE Soil Loss (A = R·K·LS·C·P)
          </div>
          <div className="grid grid-cols-5 gap-1.5">
            {[
              { l: 'R', v: rF, s: setRF, step: 10 },
              { l: 'K', v: kF, s: setKF, step: 0.01 },
              { l: 'LS', v: lsF, s: setLSF, step: 0.1 },
              { l: 'C', v: cF, s: setCF, step: 0.05 },
              { l: 'P', v: pF, s: setPF, step: 0.05 },
            ].map((item) => (
              <label key={item.l} className="space-y-1">
                <span className="text-[var(--ink-muted)] font-mono-code">{item.l}</span>
                <input
                  type="number"
                  step={item.step}
                  value={item.v}
                  onChange={(e) => item.s(Number(e.target.value))}
                  className="w-full px-1.5 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code text-[11px]"
                />
              </label>
            ))}
          </div>
          <div className="p-2.5 rounded-xl bg-[#E6EEF6]/80 dark:bg-[#2C5880]/20 font-mono-code font-bold text-[#2C5880] dark:text-sky-300">
            Annual Soil Loss A = {usleLoss.toFixed(2)} t ha⁻¹ yr⁻¹
          </div>
        </div>

        {/* Rational Runoff */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            Rational Peak Runoff (Q_p = CIA / 360)
          </div>
          <div className="grid grid-cols-3 gap-2">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">C (coeff)</span>
              <input type="number" step="0.05" value={runC} onChange={(e) => setRunC(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">I (mm/h)</span>
              <input type="number" value={runI} onChange={(e) => setRunI(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Area (ha)</span>
              <input type="number" value={runA} onChange={(e) => setRunA(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
          </div>
          <div className="p-2.5 rounded-xl bg-[#E6EEF6]/80 dark:bg-[#2C5880]/20 font-mono-code font-bold text-[#2C5880] dark:text-sky-300">
            Peak Discharge Q_p = {peakQ.toFixed(3)} m³ s⁻¹
          </div>
        </div>

        {/* Pure Live Seed & GIR */}
        <div className="p-4 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3 text-xs">
          <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
            Pure Live Seed (PLS) & Irrigation GIR
          </div>
          <div className="grid grid-cols-2 gap-2">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Physical Purity %</span>
              <input type="number" value={physP} onChange={(e) => setPhysP(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">Germination %</span>
              <input type="number" value={germ} onChange={(e) => setGerm(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
          </div>
          <div className="p-2 rounded-lg bg-[#F0E9F6]/80 dark:bg-[#6A3E87]/20 font-mono-code font-bold text-[#6A3E87] dark:text-purple-300">
            PLS = {plsPct.toFixed(2)}%
          </div>
          <div className="grid grid-cols-2 gap-2 pt-1 border-t border-[var(--border-subtle)]">
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">NIR (mm)</span>
              <input type="number" value={nir} onChange={(e) => setNir(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
            <label className="space-y-1">
              <span className="text-[var(--ink-muted)]">AE (fraction)</span>
              <input type="number" step="0.05" value={ae} onChange={(e) => setAe(Number(e.target.value))} className="w-full px-2 py-1 rounded-lg bg-[var(--bg-subtle)] font-mono-code" />
            </label>
          </div>
          <div className="font-mono-code text-[11px] font-bold text-[#2C5880] dark:text-sky-300">
            GIR = NIR / AE = {girMm.toFixed(1)} mm
          </div>
        </div>
      </div>
    </div>
  );
}
