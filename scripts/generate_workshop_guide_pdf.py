"""Generate the updated Workshop & Electronics PDF Guide (Rev 17 — 2026-12-26).

Outputs:
    docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf
"""

from pathlib import Path
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PDF = REPO_ROOT / "docs" / "references" / "Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf"

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Módulo LED COB 12,4 W — Montaje, Cableado y Mediciones</title>
<style>
  @page {
    size: A4;
    margin: 14mm 14mm 15mm 14mm;
    @top-left { content: none; }
    @top-center { content: none; }
    @top-right { content: none; }
    @bottom-left {
      content: "Guía de Montaje Físico y Electrónica — Módulo COB 12,4 W (Mini Leko · Rev. 17)";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.5pt;
      color: #6b7280;
    }
    @bottom-right {
      content: "Página " counter(page) " de " counter(pages);
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.5pt;
      color: #6b7280;
    }
  }
  * { box-sizing: border-box; }
  body {
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.44;
    color: #1f2937;
    margin: 0;
    padding: 0;
  }
  .kicker {
    font-size: 8pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #15803d;
    text-transform: uppercase;
    margin-bottom: 4px;
  }
  h1 {
    font-size: 19pt;
    line-height: 1.15;
    color: #0f172a;
    margin: 0 0 6px 0;
  }
  .subtitle {
    font-size: 9.5pt;
    color: #475569;
    margin: 0 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1.5px solid #e2e8f0;
  }
  h2 {
    font-size: 12pt;
    color: #0f172a;
    margin: 14px 0 7px 0;
    page-break-after: avoid;
  }
  h3 {
    font-size: 10pt;
    color: #15803d;
    margin: 10px 0 5px 0;
    page-break-after: avoid;
  }
  p { margin: 0 0 7px 0; }
  code {
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.6pt;
    background: #f1f5f9;
    color: #0f172a;
    padding: 1px 4px;
    border-radius: 3px;
    border: 0.5px solid #cbd5e1;
  }
  .cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0 12px 0;
  }
  .card {
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 8px 9px;
    background: #f8fafc;
    text-align: center;
  }
  .card svg { display: block; margin: 0 auto 5px auto; }
  .card-title { font-weight: 700; font-size: 8.8pt; color: #0f172a; margin-bottom: 2px; }
  .card-sub { font-size: 7.7pt; color: #475569; line-height: 1.3; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 10px 0;
    font-size: 8.5pt;
  }
  th {
    background: #0f172a;
    color: #ffffff;
    text-align: left;
    padding: 5.5px 7px;
    font-weight: 600;
  }
  th code {
    background: rgba(255,255,255,0.16);
    color: #ffffff;
    border-color: rgba(255,255,255,0.35);
  }
  td {
    border: 0.75px solid #cbd5e1;
    padding: 4.0px 6px;
    vertical-align: top;
  }
  tr:nth-child(even) td { background: #f8fafc; }
  .callout-warn {
    background: #fffbeb;
    border-left: 3.5px solid #d97706;
    border-top: 0.75px solid #fde68a;
    border-right: 0.75px solid #fde68a;
    border-bottom: 0.75px solid #fde68a;
    padding: 7px 10px;
    border-radius: 0 5px 5px 0;
    margin: 8px 0;
    font-size: 8.8pt;
  }
  .callout-danger {
    background: #fef2f2;
    border-left: 3.5px solid #dc2626;
    border-top: 0.75px solid #fecaca;
    border-right: 0.75px solid #fecaca;
    border-bottom: 0.75px solid #fecaca;
    padding: 7px 10px;
    border-radius: 0 5px 5px 0;
    margin: 8px 0;
    font-size: 8.8pt;
  }
  .callout-info {
    background: #f0fdf4;
    border-left: 3.5px solid #16a34a;
    border-top: 0.75px solid #bbf7d0;
    border-right: 0.75px solid #bbf7d0;
    border-bottom: 0.75px solid #bbf7d0;
    padding: 5.5px 9px;
    border-radius: 0 5px 5px 0;
    margin: 6px 0;
    font-size: 8.2pt;
    line-height: 1.35;
    page-break-inside: avoid;
  }
  .diagram-box {
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 8px 9px 7px 9px;
    background: #ffffff;
    margin: 8px 0 10px 0;
    page-break-inside: avoid;
  }
  .diagram-caption {
    font-size: 8.2pt;
    color: #334155;
    margin-top: 5px;
    line-height: 1.35;
  }
  ol, ul { margin: 4px 0 8px 0; padding-left: 18px; }
  li { margin-bottom: 4.5px; }
  .page-break { page-break-before: always; }
  .avoid-break { page-break-inside: avoid; }
  .badge {
    display: inline-block;
    font-size: 7.4pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    background: #dcfce7;
    color: #166534;
    vertical-align: middle;
  }
  .badge-red { background: #fee2e2; color: #991b1b; }
  .badge-amber { background: #fef3c7; color: #92400e; }
  .small-table td, .small-table th { padding: 4.5px 6px; font-size: 8.2pt; }
</style>
</head>
<body>

<!-- ==================== PAGE 1 ==================== -->
<div class="kicker">Documento 2 de 2 · Guía de Taller y Electrónica (Actualizada — Source Follower &amp; Sin Interruptor)</div>
<h1>Módulo LED COB 12,4 W — Montaje, Cableado y Mediciones</h1>
<div class="subtitle">
  Disipador Pentium III entero (<b>verificado sin cortar</b>) + Hosyond <code>ZK-5KX</code> (<code>LVP = 6,2 V</code>) + Elevador <code>LM2577</code> (<b>15,3 V</b>) + Controlador suave <b>Source Follower</b> (<code>NTC 10 kΩ</code> en el valle central bajo el ventilador + <code>IRLZ24N</code>)
</div>

<p>
  Esta guía reúne el montaje y estado real del <b>Módulo 3A</b> del proyector Mini Leko (<b>Rev 17</b>): disipador Pentium III <b>entero sin cortar</b> (4 pines de latón de fábrica + ventilador enrasado, <b>sin rejilla trasera</b>), pegado del LED COB (<code>LES Ø 9,3 mm</code> verificado, <b>distancia óptica bloqueada en <code>40,0 mm</code></b>), NTC de <code>10 kΩ</code> en el <b>valle central bajo el cubo del ventilador</b>, calibración de <code>LM2577</code> a <b><code>15,3 V</code></b>, placa perforada de baquelita soldada a mano (<code>30×27×20 mm</code>), chasis dorsal de <code>88,0 mm</code> con <b><code>13× insertos M3 × Ø 4,5 mm</code></b>, portagobos reutilizable <code>Cartucho B</code> (discos <code>Ø 34,0 × 1,00 mm</code>) y prueba de resistencia térmica superada (<b>37 min sin ventilador → máx. 45 °C</b>).
</p>

<h2>1. Componentes principales y lista de materiales</h2>

<div class="cards">
  <div class="card">
    <svg width="78" height="44" viewBox="0 0 78 44">
      <rect x="19" y="4" width="40" height="36" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1.4"/>
      <circle cx="39" cy="22" r="12" fill="#facc15" stroke="#ca8a04" stroke-width="1.4"/>
      <text x="23" y="13" font-size="8" font-weight="700" fill="#dc2626">+</text>
      <text x="51" y="36" font-size="9" font-weight="700" fill="#0f172a">−</text>
    </svg>
    <div class="card-title">LED COB 12,4 W (Verificado)</div>
    <div class="card-sub">6500 K · LES Ø 9,3 mm · 32,2–37,4 V<br>13,5 × 13,5 × 1,7 mm · 0,35 A CC</div>
  </div>
  <div class="card">
    <svg width="78" height="44" viewBox="0 0 78 44">
      <rect x="7" y="10" width="64" height="24" rx="2" fill="#1e293b" stroke="#0f172a" stroke-width="1.2"/>
      <line x1="7" y1="15" x2="71" y2="15" stroke="#64748b" stroke-width="1"/>
      <line x1="7" y1="20" x2="71" y2="20" stroke="#64748b" stroke-width="1"/>
      <line x1="7" y1="25" x2="71" y2="25" stroke="#64748b" stroke-width="1"/>
      <line x1="7" y1="30" x2="71" y2="30" stroke="#64748b" stroke-width="1"/>
      <circle cx="39" cy="22" r="10" fill="#334155" stroke="#94a3b8" stroke-width="1.2"/>
      <circle cx="39" cy="22" r="3.5" fill="#94a3b8"/>
    </svg>
    <div class="card-title">Disipador Pentium III + Fan 50 mm</div>
    <div class="card-sub">103,4 / 134,3 × 47,3 × 29,5 mm<br><b>Sin cortar · 4 pines latón · Sin rejilla</b></div>
  </div>
  <div class="card">
    <svg width="78" height="44" viewBox="0 0 78 44">
      <rect x="8" y="6" width="62" height="32" rx="3" fill="#334155" stroke="#0f172a" stroke-width="1.4"/>
      <rect x="13" y="11" width="33" height="22" rx="1.5" fill="#0ea5e9" stroke="#bae6fd" stroke-width="0.9"/>
      <text x="29.5" y="20" text-anchor="middle" font-size="6.8" font-weight="700" fill="#ffffff">35.5V</text>
      <text x="29.5" y="29" text-anchor="middle" font-size="6.2" fill="#e0f2fe">0.35A</text>
      <circle cx="58" cy="18" r="5" fill="#0f172a" stroke="#94a3b8" stroke-width="1"/>
      <rect x="52" y="27" width="12" height="5" rx="1.5" fill="#22c55e"/>
    </svg>
    <div class="card-title">Hosyond ZK-5KX (Verificado)</div>
    <div class="card-sub">Buck-Boost 0,6–36 V / 5 A · 71,45×38,85<br><b>LVP = 6,2 V obligatorio</b> · Arranque OFF</div>
  </div>
</div>

<table>
  <thead>
    <tr>
      <th style="width:23%">Componente</th>
      <th style="width:52%">Especificación clave</th>
      <th style="width:14%">Origen</th>
      <th style="width:11%">Precio</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>LED COB plano 12,4 W</b></td>
      <td>6500 K (blanco frío), 1610 lm nominales, 120°, <code>32,2–37,4 V DC</code>, <code>13,5 × 13,5 × 1,7 mm</code></td>
      <td>Conectrol (En casa)</td>
      <td>5,20 €</td>
    </tr>
    <tr>
      <td><b>Disipador Pentium III Slot 1</b></td>
      <td><b>VERIFICADO SIN CORTAR:</b> <code>60,9</code> centro / <code>103,4</code> aletas / <code>134,3</code> pestañas × <code>47,3 × 29,5 mm</code> (base <code>4,0 mm</code>, aletas centrales verticales <code>±Z</code>, ventilador <code>50×50×10 mm</code> enrasado <code>0,9 mm</code>). 4 pines latón <code>Ø 2,4 × 15,3 mm</code>.</td>
      <td>Conectrol (En casa)</td>
      <td>5,99 €</td>
    </tr>
    <tr>
      <td><b>Convertidor ZK-5KX (Hosyond)</b></td>
      <td>Buck-Boost CC/CV <code>0,6–36 V / 5 A</code>. Programar <b><code>35,5–36,0 V</code></b>, <b><code>0,34–0,36 A</code> CC</b>, <b><code>LVP = 6,2 V</code></b> (<code>6,0 V</code> autonomía máx.) y encendido por defecto <b><code>OFF</code></b>.</td>
      <td>Amazon (En casa)</td>
      <td>17,99 €</td>
    </tr>
    <tr>
      <td><b>Elevador Step-Up <code>LM2577</code></b></td>
      <td><b><code>43,0 × 21,0 × 13,0 mm</code></b> (vertical). Entrada <code>3,5–34 V</code> → <b>Salida calibrada a <code>15,3 V</code></b> (arranque en frío fiable del ventilador de 50 mm en Source Follower).</td>
      <td>Conectrol (En casa)</td>
      <td>5,00 €</td>
    </tr>
    <tr>
      <td><b>Controlador térmico suave (Source Follower)</b></td>
      <td><b>Conectrol (En casa):</b> MOSFET <code>IRLZ24N</code> (1,30 €) + Trimmer <code>3296Y 10k</code> (0,45 €).<br><b>Kit Elegoo + placa baquelita:</b> Termistor <code>NTC 10 kΩ</code> + Condensador <code>100 µF / 50 V</code> + Diodo <code>1N4007</code> + perfboard <b><code>30×27×20 mm</code></b> vertical soldada a mano.</td>
      <td>Conectrol + Casa</td>
      <td>1,75 €</td>
    </tr>
    <tr>
      <td><b>Contactos batería <code>NP-FZ100</code></b></td>
      <td><b><code>TERMINAL FASTON 2,8 mm HEMBRA LATÓN</code></b> (<b><code>0,40 × 6,0 × 4,40 mm</code></b> sin recortar, fundidos en calor en el suelo con rebaje de <code>1,25 mm</code> en la pared plana; termorretráctil ya hecha).</td>
      <td>En casa (Conectrol)</td>
      <td>0,00 €</td>
    </tr>
    <tr>
      <td><b>Omitidos (decisión cerrada)</b></td>
      <td><b>Sin interruptor general</b> (apagar COB con botón <code>SW</code> del <code>ZK-5KX</code> y sacar <code>NP-FZ100</code> hacia arriba para corte <code>0,00 mA</code>), <b>sin rejilla trasera de ventilador</b>, <b>sin PCB EasyEDA</b> y <b>sin <code>KSD9700</code></b>.</td>
      <td>—</td>
      <td>0,00 €</td>
    </tr>
  </tbody>
</table>

<div class="callout-info">
  <b>¿Por qué cambiamos el regulador a <i>Source Follower</i> (15,3 V) con las MISMAS piezas?</b><br>
  En el esquema antiguo por masa (12 V), la altísima ganancia del <code>IRLZ24N</code> hacía que el ventilador saltara del mínimo al 100 % en solo <code>3–6 °C</code> (muy difícil de ajustar). Al poner exactamente los mismos componentes en <b>Seguidor de Fuente (Source Follower)</b> con <code>LM2577 = 15,3 V</code>, el MOSFET tiene realimentación negativa <code>1:1</code>: la curva se estira a una <b>rampa lineal y suave de ~45 °C</b> (<code>~5,7 V</code> en frío a <code>25 °C</code> → <code>~9,9–11,1 V</code> a <code>55–70 °C</code>), con arranque fiable en frío, <b>CERO piezas extra</b> y <b>CERO cruces de pistas</b>.
</div>

<!-- ==================== PAGE 2 ==================== -->
<div class="page-break"></div>

<h2>2. Preparación mecánica y térmica del disipador (VERIFICADO — Sin cortar)</h2>
<ol>
  <li><b>Disipador Pentium III entero (sin cortar):</b> Se conservan completas las aletas inclinadas laterales (<code>103,4 mm</code> de ancho en aletas, <code>134,3 mm</code> con pestañas) y los <b>4 pines de latón de fábrica (<code>Ø 2,40 × 15,3 mm</code> @ <code>48,0 × 33,9 mm</code> C-a-C)</b> para encajar directamente en el soporte del Módulo 3A (compensado <code>+0,25 mm Y, +1,68 mm Z</code> según la foto para centrar el <code>LES Ø 9,3 mm</code> del COB en el eje óptico).</li>
  <li><b>Ventilador de <code>50 × 50 × 10 mm</code> sin rejilla trasera:</b> El ventilador queda <b><code>0,9 mm</code> enrasado</b> dentro de las paredes de <code>29,5 mm</code> del disipador. Se omite la rejilla trasera impresa (ahorra 4 insertos y tornillos <code>M3</code>) y los canales verticales <code>±Z</code> quedan totalmente libres.</li>
  <li><b>Conectores desmontables del COB:</b> Usa conectores bala rojos aislados (macho en <code>+</code> y hembra en <code>−</code> del COB para evitar invertir polaridad). La distancia óptica óptima ya está bloqueada en <b><code>40,0 mm</code></b> (cara amarilla del COB → ápice trasero de la condensadora).</li>
  <li><b>Pegado del COB y del termistor <code>NTC 10 kΩ</code> (posición definitiva):</b> Limpia la base con alcohol isopropílico y fija el COB con <code>STARS-922</code>. Desatornilla el ventilador 2 minutos y pega la gota negra de la <b><code>NTC 10 kΩ</code> plana sobre el suelo del valle de aleta central, justo debajo del cubo del motor del ventilador</b>, cubierta con una pequeña cúpula de <code>STARS-922</code> (bloquea al 100 % la luz del COB, queda a <code>&lt; 1 °C</code> de la base y protegida del chorro de aire). Aísla sus patas con termorretráctil fina y saca los cables junto a los del ventilador.</li>
</ol>

<h2>3. Cableado seguro y controlador suave (Topología Source Follower)</h2>

<div class="callout-danger">
  <b>REGLA CRÍTICA DE CABLEADO (DISEÑO SIN INTERRUPTOR):</b> Nunca conectes el ventilador ni el circuito regulador a la salida de <code>35 V</code> del <code>ZK-5KX</code>. Bifurca la alimentación directamente desde los contactos de la batería <code>NP-FZ100</code> (<code>7,2–8,4 V</code>): una rama entra directa a <code>IN+ / IN−</code> del <code>ZK-5KX</code> (programado en <b><code>LVP = 6,2 V</code></b> y arranque <b><code>OFF</code></b>) y la otra rama entra al elevador <code>LM2577</code> (calibrado antes en vacío a <b><code>15,3 V</code></b>) para el controlador del ventilador. <b>Nota de seguridad: el <code>LVP = 6,2 V</code> del <code>ZK-5KX</code> solo apaga el COB; el <code>LM2577</code> + ventilador siguen consumiendo (~150–250 mA) hasta que extraes la batería <code>NP-FZ100</code>.</b>
</div>

<div class="diagram-box">
  <svg width="100%" viewBox="0 0 740 288" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>
      </marker>
    </defs>

    <!-- Background subtle sections -->
    <rect x="8" y="34" width="234" height="216" rx="6" fill="#fff7ed" stroke="#fed7aa" stroke-width="1"/>
    <rect x="252" y="34" width="480" height="216" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1"/>

    <!-- Top rail left: Battery +V -->
    <line x1="20" y1="22" x2="298" y2="22" stroke="#dc2626" stroke-width="3"/>
    <text x="20" y="14" font-size="9.2" font-weight="700" fill="#b91c1c">+V Batería NP-FZ100 (7,2–8,4 V · Sin interruptor)</text>

    <!-- Top rail right: +15.3V LM2577 -->
    <line x1="358" y1="22" x2="720" y2="22" stroke="#ea580c" stroke-width="3"/>
    <text x="415" y="14" font-size="9.2" font-weight="700" fill="#c2410c">+15,3 V Constantes (Salida OUT+ LM2577)</text>

    <!-- Bottom rail: GND -->
    <line x1="20" y1="264" x2="720" y2="264" stroke="#0f172a" stroke-width="3"/>
    <text x="20" y="280" font-size="9.1" font-weight="700" fill="#0f172a">GND / Negativo Común (−) compartido: Batería NP-FZ100 · ZK-5KX · LM2577 · Trimmer · 1N4007 · 100 µF · Fan (−)</text>

    <!-- Branch 1: ZK-5KX -> COB -->
    <line x1="78" y1="22" x2="78" y2="96" stroke="#dc2626" stroke-width="2"/>
    <circle cx="78" cy="22" r="3.5" fill="#dc2626"/>
    <line x1="78" y1="168" x2="78" y2="264" stroke="#0f172a" stroke-width="2"/>
    <circle cx="78" cy="264" r="3.5" fill="#0f172a"/>

    <rect x="24" y="96" width="108" height="72" rx="5" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="78" y="114" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e3a8a">ZK-5KX</text>
    <text x="78" y="128" text-anchor="middle" font-size="8.2" fill="#334155">35,5–36,0 V · 0,35 A CC</text>
    <text x="78" y="142" text-anchor="middle" font-size="8.2" font-weight="700" fill="#b91c1c">LVP = 6,2 V (Oblig.)</text>
    <text x="78" y="156" text-anchor="middle" font-size="7.8" fill="#475569">Arranque: OFF (botón SW)</text>

    <!-- ZK-5KX OUT to COB -->
    <line x1="132" y1="118" x2="162" y2="118" stroke="#dc2626" stroke-width="2"/>
    <text x="147" y="113" text-anchor="middle" font-size="7.5" font-weight="700" fill="#dc2626">OUT+</text>
    <line x1="132" y1="146" x2="162" y2="146" stroke="#0f172a" stroke-width="2"/>
    <text x="147" y="158" text-anchor="middle" font-size="7.5" font-weight="700" fill="#0f172a">OUT−</text>

    <rect x="162" y="96" width="68" height="72" rx="5" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.8"/>
    <text x="196" y="122" text-anchor="middle" font-size="10.5" font-weight="700" fill="#854d0e">COB</text>
    <text x="196" y="137" text-anchor="middle" font-size="8.5" fill="#854d0e">12,4 W</text>
    <text x="196" y="151" text-anchor="middle" font-size="7.6" fill="#a16207">en disipador</text>

    <!-- LM2577 -->
    <line x1="298" y1="22" x2="298" y2="96" stroke="#dc2626" stroke-width="2"/>
    <circle cx="298" cy="22" r="3.5" fill="#dc2626"/>
    <line x1="358" y1="22" x2="358" y2="96" stroke="#ea580c" stroke-width="2"/>
    <circle cx="358" cy="22" r="3.5" fill="#ea580c"/>
    <line x1="328" y1="168" x2="328" y2="264" stroke="#0f172a" stroke-width="2"/>
    <circle cx="328" cy="264" r="3.5" fill="#0f172a"/>

    <rect x="272" y="96" width="112" height="72" rx="5" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
    <text x="328" y="114" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">LM2577</text>
    <text x="328" y="129" text-anchor="middle" font-size="8.4" font-weight="700" fill="#c2410c">Step-Up → 15,3 V</text>
    <text x="328" y="144" text-anchor="middle" font-size="7.8" fill="#475569">IN: 6,2–8,4 V</text>
    <text x="328" y="157" text-anchor="middle" font-size="7.8" fill="#475569">OUT: 15,3 V (verificado)</text>
    <text x="291" y="91" text-anchor="end" font-size="7.3" font-weight="700" fill="#dc2626">IN+</text>
    <text x="364" y="91" text-anchor="start" font-size="7.3" font-weight="700" fill="#ea580c">OUT+</text>

    <!-- Divider: NTC 10k (top) + Trimmer 3296Y 10k (bottom) -->
    <line x1="440" y1="22" x2="440" y2="74" stroke="#ea580c" stroke-width="2"/>
    <circle cx="440" cy="22" r="3.5" fill="#ea580c"/>
    <rect x="404" y="74" width="72" height="44" rx="4" fill="#ffffff" stroke="#2563eb" stroke-width="1.6"/>
    <text x="440" y="93" text-anchor="middle" font-size="9" font-weight="700" fill="#1e40af">NTC 10 kΩ</text>
    <text x="440" y="107" text-anchor="middle" font-size="7.6" fill="#475569">(en disipador)</text>

    <!-- Gate node line -->
    <line x1="440" y1="118" x2="440" y2="164" stroke="#1d4ed8" stroke-width="2.2"/>
    <line x1="440" y1="140" x2="508" y2="140" stroke="#1d4ed8" stroke-width="2.2" marker-end="url(#arr-b)"/>
    <circle cx="440" cy="140" r="3.5" fill="#1d4ed8"/>
    <text x="475" y="133" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1d4ed8">Gate (1)</text>
    <text x="475" y="152" text-anchor="middle" font-size="7.2" fill="#334155">7,65–13,0 V</text>

    <!-- Trimmer 3296Y -->
    <rect x="404" y="164" width="72" height="44" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>
    <text x="440" y="182" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1e40af">Trimmer</text>
    <text x="440" y="196" text-anchor="middle" font-size="8" fill="#1e40af">3296Y 10k</text>
    <line x1="440" y1="208" x2="440" y2="264" stroke="#0f172a" stroke-width="2"/>
    <circle cx="440" cy="264" r="3.5" fill="#0f172a"/>

    <!-- IRLZ24N Source Follower -->
    <line x1="552" y1="22" x2="552" y2="106" stroke="#ea580c" stroke-width="2.4"/>
    <circle cx="552" cy="22" r="3.5" fill="#ea580c"/>
    <text x="560" y="84" font-size="8.4" font-weight="700" fill="#c2410c">D (2) = +15,3 V</text>

    <rect x="510" y="106" width="84" height="68" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.9"/>
    <text x="552" y="125" text-anchor="middle" font-size="10" font-weight="700" fill="#14532d">IRLZ24N</text>
    <text x="552" y="139" text-anchor="middle" font-size="7.8" font-weight="700" fill="#166534">1:G · 2:D · 3:S</text>
    <text x="552" y="153" text-anchor="middle" font-size="7.6" fill="#166534">Source Follower</text>
    <text x="552" y="165" text-anchor="middle" font-size="7.2" fill="#15803d">Vfan ≈ Vg − 1,9 V</text>

    <!-- Source output rail (+5.7..11.1V regulated) -->
    <line x1="594" y1="140" x2="700" y2="140" stroke="#16a34a" stroke-width="2.6"/>
    <text x="647" y="131" text-anchor="middle" font-size="8.2" font-weight="700" fill="#15803d">S (3) → +5,7..11,1 V</text>

    <!-- 1N4007 across Source -> GND (cathode/stripe UP to Source!) -->
    <line x1="612" y1="140" x2="612" y2="176" stroke="#16a34a" stroke-width="1.8"/>
    <circle cx="612" cy="140" r="3.2" fill="#16a34a"/>
    <line x1="604" y1="176" x2="620" y2="176" stroke="#0f172a" stroke-width="2.4"/>
    <polygon points="612,176 604,193 620,193" fill="#0f172a"/>
    <line x1="612" y1="193" x2="612" y2="264" stroke="#0f172a" stroke-width="1.8"/>
    <circle cx="612" cy="264" r="3.2" fill="#0f172a"/>
    <rect x="593" y="210" width="38" height="24" rx="2" fill="#f0fdf4"/>
    <text x="612" y="220" text-anchor="middle" font-size="7.4" font-weight="700" fill="#0f172a">1N4007</text>
    <text x="612" y="230" text-anchor="middle" font-size="6.8" fill="#475569">franja ↑</text>

    <!-- 100uF cap across Source -> GND -->
    <line x1="654" y1="140" x2="654" y2="179" stroke="#16a34a" stroke-width="1.8"/>
    <circle cx="654" cy="140" r="3.2" fill="#16a34a"/>
    <line x1="645" y1="179" x2="663" y2="179" stroke="#0f172a" stroke-width="2.4"/>
    <line x1="645" y1="187" x2="663" y2="187" stroke="#0f172a" stroke-width="2.4"/>
    <text x="642" y="174" font-size="8.5" font-weight="700" fill="#dc2626">+</text>
    <text x="642" y="198" font-size="9" font-weight="700" fill="#0f172a">−</text>
    <line x1="654" y1="187" x2="654" y2="264" stroke="#0f172a" stroke-width="1.8"/>
    <circle cx="654" cy="264" r="3.2" fill="#0f172a"/>
    <rect x="636" y="210" width="36" height="24" rx="2" fill="#f0fdf4"/>
    <text x="654" y="220" text-anchor="middle" font-size="7.4" font-weight="700" fill="#0f172a">100 µF</text>
    <text x="654" y="230" text-anchor="middle" font-size="6.8" fill="#475569">50 V</text>

    <!-- Fan 12V box (Source -> GND) -->
    <line x1="700" y1="140" x2="700" y2="162" stroke="#16a34a" stroke-width="2"/>
    <rect x="678" y="162" width="44" height="52" rx="4" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="700" y="182" text-anchor="middle" font-size="9" font-weight="700" fill="#9a3412">Fan</text>
    <text x="700" y="195" text-anchor="middle" font-size="7.8" fill="#9a3412">12 V</text>
    <text x="700" y="208" text-anchor="middle" font-size="7" font-weight="700" fill="#dc2626">+ / −</text>
    <line x1="700" y1="214" x2="700" y2="264" stroke="#0f172a" stroke-width="2"/>
    <circle cx="700" cy="264" r="3.2" fill="#0f172a"/>

    <!-- Crisp top section header pills drawn LAST so no wire crosses them! -->
    <rect x="14" y="38" width="174" height="16" rx="3" fill="#ffedd5" stroke="#fdba74" stroke-width="0.8"/>
    <text x="101" y="49" text-anchor="middle" font-size="8" font-weight="700" fill="#c2410c">RAMA 1: POTENCIA COB (35,5 V CC)</text>

    <rect x="260" y="38" width="332" height="16" rx="3" fill="#dcfce7" stroke="#86efac" stroke-width="0.8"/>
    <text x="426" y="49" text-anchor="middle" font-size="8" font-weight="700" fill="#15803d">RAMA 2: VENTILADOR REGULADO SUAVE — SOURCE FOLLOWER (+15,3 V)</text>
  </svg>
  <div class="diagram-caption">
    <b>Diagrama 1 — Esquema eléctrico actualizado (Source Follower, sin interruptor):</b> Izquierda: la batería <code>NP-FZ100</code> entra directa al <code>ZK-5KX</code> (<code>35,5 V / 0,35 A / LVP = 6,2 V</code>) para el COB. Derecha: el <code>LM2577</code> fija <b><code>15,3 V</code></b> constantes en el <b>Drain (2)</b> del <code>IRLZ24N</code> y la <code>NTC 10 kΩ</code>. El <b>Source (3)</b> entrega una tensión regulada suavemente (<code>Vfan ≈ Vgate − 1,9 V</code>) al cable <b>rojo (+)</b> del ventilador, con <code>1N4007</code> (franja hacia Source) y <code>100 µF</code> (pata <code>+</code> hacia Source) cerrando a <code>GND</code>.
  </div>
</div>

<!-- ==================== PAGE 3 ==================== -->
<div class="page-break"></div>

<h2>3.1 Placa de prototipado — Vista superior (CERO CRUCES DE PISTAS)</h2>

<div class="diagram-box">
  <svg width="100%" viewBox="0 0 740 315" xmlns="http://www.w3.org/2000/svg">
    <!-- Perfboard background -->
    <rect x="10" y="8" width="720" height="299" rx="7" fill="#fffdf5" stroke="#d6c7a9" stroke-width="1.5"/>

    <!-- Subtle perfboard dot grid -->
    <g fill="#e5dcc5">
      <circle cx="40" cy="70" r="1.4"/><circle cx="70" cy="70" r="1.4"/><circle cx="100" cy="70" r="1.4"/><circle cx="130" cy="70" r="1.4"/><circle cx="160" cy="70" r="1.4"/><circle cx="190" cy="70" r="1.4"/><circle cx="220" cy="70" r="1.4"/><circle cx="250" cy="70" r="1.4"/><circle cx="280" cy="70" r="1.4"/><circle cx="310" cy="70" r="1.4"/><circle cx="340" cy="70" r="1.4"/><circle cx="370" cy="70" r="1.4"/><circle cx="400" cy="70" r="1.4"/><circle cx="430" cy="70" r="1.4"/><circle cx="460" cy="70" r="1.4"/><circle cx="490" cy="70" r="1.4"/><circle cx="520" cy="70" r="1.4"/><circle cx="550" cy="70" r="1.4"/><circle cx="580" cy="70" r="1.4"/><circle cx="610" cy="70" r="1.4"/><circle cx="640" cy="70" r="1.4"/><circle cx="670" cy="70" r="1.4"/><circle cx="700" cy="70" r="1.4"/>
      <circle cx="40" cy="240" r="1.4"/><circle cx="70" cy="240" r="1.4"/><circle cx="100" cy="240" r="1.4"/><circle cx="130" cy="240" r="1.4"/><circle cx="160" cy="240" r="1.4"/><circle cx="190" cy="240" r="1.4"/><circle cx="220" cy="240" r="1.4"/><circle cx="250" cy="240" r="1.4"/><circle cx="280" cy="240" r="1.4"/><circle cx="310" cy="240" r="1.4"/><circle cx="340" cy="240" r="1.4"/><circle cx="370" cy="240" r="1.4"/><circle cx="400" cy="240" r="1.4"/><circle cx="430" cy="240" r="1.4"/><circle cx="460" cy="240" r="1.4"/><circle cx="490" cy="240" r="1.4"/><circle cx="520" cy="240" r="1.4"/><circle cx="550" cy="240" r="1.4"/><circle cx="580" cy="240" r="1.4"/><circle cx="610" cy="240" r="1.4"/><circle cx="640" cy="240" r="1.4"/><circle cx="670" cy="240" r="1.4"/><circle cx="700" cy="240" r="1.4"/>
    </g>

    <!-- TOP RAIL (+15.3 V) -->
    <line x1="24" y1="36" x2="716" y2="36" stroke="#ea580c" stroke-width="4"/>
    <text x="370" y="25" text-anchor="middle" font-size="9.2" font-weight="700" fill="#c2410c">
      RAÍL SUPERIOR (+15,3 V): Salida OUT+ LM2577 · Hilo A NTC 10 kΩ · Pata 2 Drain (central) del IRLZ24N
    </text>

    <!-- BOTTOM RAIL (GND) -->
    <line x1="24" y1="274" x2="716" y2="274" stroke="#0f172a" stroke-width="4"/>
    <text x="370" y="295" text-anchor="middle" font-size="9.2" font-weight="700" fill="#0f172a">
      RAÍL INFERIOR (GND): Batería (−) · OUT− LM2577 · Pata ext. Trimmer · Negro 1N4007 · Pata (−) 100 µF · Negro Fan (−)
    </text>

    <!-- ===== 1. NTC 10k block (left) ===== -->
    <rect x="28" y="92" width="124" height="106" rx="5" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.6"/>
    <!-- NTC Wire A -> TOP RAIL (routed cleanly up left side of card!) -->
    <polyline points="46,154 46,36" fill="none" stroke="#ea580c" stroke-width="2.4"/>
    <circle cx="46" cy="36" r="4" fill="#ea580c"/>
    <rect x="36" y="97" width="110" height="32" rx="3" fill="#f0f9ff"/>
    <text x="91" y="111" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0369a1">Cable NTC 10 kΩ</text>
    <text x="91" y="124" text-anchor="middle" font-size="7.5" fill="#475569">(sin polaridad · disipador)</text>

    <circle cx="46" cy="154" r="4.5" fill="#f59e0b" stroke="#92400e" stroke-width="1"/>
    <text x="57" y="158" font-size="8.4" font-weight="700" fill="#b45309">Hilo A (+15,3 V)</text>

    <!-- NTC Wire B -> GATE NODE (blue) -->
    <circle cx="46" cy="182" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="1"/>
    <text x="57" y="186" font-size="8.4" font-weight="700" fill="#1d4ed8">Hilo B (Gate)</text>
    <polyline points="46,186 46,216 192,216" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>

    <!-- ===== 2. Trimmer 3296Y 10k ===== -->
    <rect x="172" y="146" width="84" height="52" rx="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="1.6"/>
    <circle cx="188" cy="160" r="6" fill="#fde047" stroke="#a16207" stroke-width="1.1"/>
    <line x1="184" y1="160" x2="192" y2="160" stroke="#713f12" stroke-width="1.2"/>
    <text x="219" y="169" text-anchor="middle" font-size="9" font-weight="700" fill="#ffffff">Trimmer</text>
    <text x="219" y="183" text-anchor="middle" font-size="8.4" fill="#dbeafe">3296Y 10k</text>
    <!-- Trimmer legs: Left+Center tied to GATE, Right to GND -->
    <circle cx="192" cy="198" r="3.2" fill="#1d4ed8"/>
    <circle cx="214" cy="198" r="3.2" fill="#1d4ed8"/>
    <polyline points="192,198 192,216 214,216 214,198" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
    <polyline points="214,216 296,216 296,174" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
    <circle cx="205" cy="216" r="3.5" fill="#1d4ed8"/>

    <!-- Trimmer right outer leg -> GND -->
    <line x1="238" y1="198" x2="238" y2="274" stroke="#0f172a" stroke-width="2.4"/>
    <circle cx="238" cy="274" r="4" fill="#0f172a"/>

    <!-- Gate node label cleanly on a white pill to the left of x=238! -->
    <rect x="30" y="226" width="198" height="16" rx="3" fill="#eff6ff" stroke="#93c5fd" stroke-width="0.8"/>
    <text x="129" y="237" text-anchor="middle" font-size="7.6" font-weight="700" fill="#1d4ed8">Pista GATE (azul): NTC B + Trimmer + G(1)</text>

    <!-- ===== 3. IRLZ24N (TO-220, printed face facing viewer!) ===== -->
    <!-- Draw Drain (2) underside copper trace FIRST so it passes cleanly BEHIND the TO-220 body! -->
    <line x1="334" y1="36" x2="334" y2="178" stroke="#ea580c" stroke-width="2.8"/>
    <circle cx="334" cy="36" r="4.2" fill="#ea580c"/>
    <text x="344" y="68" font-size="8.2" font-weight="700" fill="#c2410c">D (2) ↑ +15,3 V (pista por debajo)</text>

    <!-- Metal tab behind top of TO-220 -->
    <rect x="292" y="88" width="84" height="16" rx="2" fill="#cbd5e1" stroke="#64748b" stroke-width="1.3"/>
    <circle cx="334" cy="96" r="4" fill="#fffdf5" stroke="#64748b" stroke-width="1.2"/>
    <!-- Black plastic body (hides trace passing underneath!) -->
    <rect x="288" y="104" width="92" height="58" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.6"/>
    <text x="334" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">IRLZ24N</text>
    <text x="334" y="138" text-anchor="middle" font-size="7.8" fill="#cbd5e1">(cara impresa al frente)</text>
    <text x="334" y="152" text-anchor="middle" font-size="7.4" fill="#fde047">¡Aleta metálica = +15,3 V!</text>

    <!-- Pin 1: Gate (left) -->
    <line x1="296" y1="162" x2="296" y2="178" stroke="#1d4ed8" stroke-width="2.6"/>
    <circle cx="296" cy="178" r="3.5" fill="#1d4ed8"/>
    <text x="296" y="193" text-anchor="middle" font-size="8.4" font-weight="700" fill="#1d4ed8">G (1)</text>

    <!-- Pin 2: Drain (center) visible pad below body -->
    <circle cx="334" cy="178" r="3.5" fill="#ea580c"/>
    <text x="334" y="193" text-anchor="middle" font-size="8.4" font-weight="700" fill="#c2410c">D (2)</text>

    <!-- Pin 3: Source (right) -> STRAIGHT RIGHT to SOURCE OUTPUT RAIL (green!) -->
    <line x1="372" y1="162" x2="372" y2="178" stroke="#16a34a" stroke-width="2.6"/>
    <circle cx="372" cy="178" r="3.5" fill="#16a34a"/>
    <text x="372" y="193" text-anchor="middle" font-size="8.4" font-weight="700" fill="#15803d">S (3)</text>

    <!-- ===== SOURCE OUTPUT BUS (Green) ===== -->
    <polyline points="372,178 408,178 408,112 632,112" fill="none" stroke="#16a34a" stroke-width="3"/>
    <text x="546" y="102" text-anchor="middle" font-size="8.2" font-weight="700" fill="#15803d">
      Pista SOURCE (verde · +5,7..11,1 V regulados) — ¡CERO CRUCES!
    </text>

    <!-- ===== 4. 1N4007 Diode (Stripe UP to Source, Black DOWN to GND) ===== -->
    <line x1="454" y1="112" x2="454" y2="152" stroke="#16a34a" stroke-width="2.2"/>
    <circle cx="454" cy="112" r="3.8" fill="#16a34a"/>
    <rect x="438" y="152" width="32" height="58" rx="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
    <!-- Silver cathode band at TOP -->
    <rect x="438" y="158" width="32" height="7" fill="#e2e8f0"/>
    <text x="454" y="183" text-anchor="middle" font-size="7.6" font-weight="700" fill="#ffffff">1N4007</text>
    <text x="454" y="197" text-anchor="middle" font-size="7.2" fill="#cbd5e1">franja ↑</text>
    <line x1="454" y1="210" x2="454" y2="274" stroke="#0f172a" stroke-width="2.2"/>
    <circle cx="454" cy="274" r="3.8" fill="#0f172a"/>

    <!-- ===== 5. 100 uF / 50 V Electrolytic Cap (+ UP to Source, - DOWN to GND) ===== -->
    <line x1="540" y1="112" x2="540" y2="152" stroke="#16a34a" stroke-width="2.2"/>
    <circle cx="540" cy="112" r="3.8" fill="#16a34a"/>
    <circle cx="540" cy="180" r="26" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
    <text x="540" y="177" text-anchor="middle" font-size="8.6" font-weight="700" fill="#ffffff">100 µF</text>
    <text x="540" y="190" text-anchor="middle" font-size="7.8" fill="#cbd5e1">50 V</text>
    <text x="553" y="145" font-size="10.5" font-weight="700" fill="#dc2626">+</text>
    <text x="553" y="224" font-size="11" font-weight="700" fill="#0f172a">−</text>
    <line x1="540" y1="206" x2="540" y2="274" stroke="#0f172a" stroke-width="2.2"/>
    <circle cx="540" cy="274" r="3.8" fill="#0f172a"/>

    <!-- ===== 6. Fan 12 V Output Block (right) ===== -->
    <rect x="606" y="128" width="110" height="106" rx="5" fill="#fff7ed" stroke="#ea580c" stroke-width="1.6"/>
    <!-- Black (-) -> GND rail drawn first cleanly at x=626 -->
    <line x1="626" y1="198" x2="626" y2="274" stroke="#0f172a" stroke-width="2.4"/>
    <circle cx="626" cy="274" r="4" fill="#0f172a"/>
    <!-- Red (+) -> Source bus at x=626 -->
    <line x1="626" y1="112" x2="626" y2="168" stroke="#16a34a" stroke-width="2.4"/>

    <rect x="612" y="133" width="98" height="18" rx="2" fill="#fff7ed"/>
    <text x="661" y="146" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9a3412">Salida Fan 12 V</text>

    <circle cx="626" cy="168" r="4.5" fill="#dc2626" stroke="#7f1d1d" stroke-width="1"/>
    <text x="637" y="172" font-size="8.6" font-weight="700" fill="#b91c1c">Rojo (+)</text>

    <circle cx="626" cy="198" r="4.5" fill="#0f172a"/>
    <text x="637" y="202" font-size="8.6" font-weight="700" fill="#0f172a">Negro (−)</text>

    <text x="637" y="224" font-size="7.1" fill="#64748b">Amarillo: aislar</text>
  </svg>
  <div class="diagram-caption">
    <b>Diagrama 2 — Placa de prototipado (vista superior, CERO CRUCES):</b> Al colocar los componentes de izquierda a derecha (<code>NTC → Trimmer → IRLZ24N → 1N4007 → 100 µF → Fan</code>), las 3 patas del <code>IRLZ24N</code> miran exactamente hacia su pista: <b><code>G(1)</code> a la izquierda</b>, <b><code>D(2)</code> recto arriba a <code>+15,3 V</code></b> y <b><code>S(3)</code> recto a la derecha</b> hacia el diodo, condensador y cable rojo del ventilador. Deja el cable amarillo (RPM) suelto y aislado.
  </div>
</div>

<h3>Cableado explicado paso a paso (con palabras)</h3>
<p>Monta los 4 componentes de izquierda a derecha en tu placa perforada siguiendo estas <b>4 pistas directas (sin puentes)</b>:</p>
<ol>
  <li><b>Raíl superior (<code>+15,3 V</code> desde <code>OUT+</code> del <code>LM2577</code>):</b> Crea una pista continua en el borde superior y une ahí: el cable <code>OUT+</code> del <code>LM2577</code>, <b>un hilo</b> del termistor <code>NTC 10 kΩ</code> y la <b>Pata 2 (Drain, central)</b> del <code>IRLZ24N</code>.</li>
  <li><b>Raíl inferior (<code>GND</code> común):</b> Crea una pista continua en el borde inferior y une ahí: el negativo de la batería, <code>OUT−</code> del <code>LM2577</code>, <b>una pata exterior</b> del trimmer <code>3296Y 10k</code>, el <b>extremo negro (sin franja)</b> del diodo <code>1N4007</code>, la <b>pata corta (<code>−</code>, franja gris/blanca)</b> del condensador <code>100 µF / 50 V</code> y el <b>cable negro (<code>−</code>)</b> del ventilador.</li>
  <li><b>Nodo de control (<code>Gate</code> del MOSFET — pista azul):</b> Une en un mismo nodo el <b>segundo hilo</b> de la <code>NTC 10 kΩ</code>, la <b>pata central + la otra pata exterior</b> del trimmer <code>3296Y</code> y la <b>Pata 1 (Gate, izquierda)</b> del <code>IRLZ24N</code>.</li>
  <li><b>Salida regulada al ventilador (<code>Source</code> del MOSFET — pista verde):</b> Une en otra pista intermedia la <b>Pata 3 (Source, derecha)</b> del <code>IRLZ24N</code>, el <b>extremo de la franja plateada</b> del diodo <code>1N4007</code>, la <b>pata larga (<code>+</code>)</b> del condensador <code>100 µF / 50 V</code> y el <b>cable rojo (<code>+</code>)</b> del ventilador. Aísla el cable amarillo (RPM).</li>
</ol>

<div class="callout-warn">
  <b>¡ATENCIÓN CON LA ALETA METÁLICA DEL <code>IRLZ24N</code>!</b> La pestaña metálica trasera del encapsulado <code>TO-220</code> está unida internamente al <b>Drain (<code>+15,3 V</code>)</b>. Monta el <code>IRLZ24N</code> vertical y aireado, asegurándote de que su espalda metálica <b>nunca toque masa, cables pelados ni el aluminio del disipador</b>.
</div>

<!-- ==================== PAGE 4 ==================== -->
<div class="page-break"></div>

<h2 style="margin-top:4px">4. Orden exacto de realización y calibraciones previas</h2>
<p style="margin-bottom:4px">Sigue esta secuencia estricta para evitar sobrevoltajes o dañar la batería <code>NP-FZ100</code> o el COB:</p>

<ol style="font-size:8.7pt; line-height:1.36; margin-bottom:6px">
  <li style="margin-bottom:3px"><b>Paso 1 — Calibrar en vacío el elevador <code>LM2577</code> (HECHO — <code>15,3 V</code>):</b> Conecta solo la batería <code>NP-FZ100</code> a <code>IN+ / IN−</code> del <code>LM2577</code>, pon el multímetro en <code>OUT+ / OUT−</code> y ajusta a <b><code>15,3 V</code></b> <i>(valor real verificado para arranque en frío fiable del ventilador de 50 mm)</i>. Desconecta la batería.</li>
  <li style="margin-bottom:3px"><b>Paso 2 — Calibrar en vacío el <code>ZK-5KX</code> (obligatorio antes de conectar el COB):</b> Conecta la batería a <code>IN+ / IN−</code> del <code>ZK-5KX</code> y fija <b>4 ajustes</b> antes de enchufar el LED: <code>CV = 35,5–36,0 V</code> · <code>CC = 0,34–0,36 A</code> (~12,4 W máx.) · <b><code>LVP = 6,2 V</code></b> <span class="badge badge-red">OBLIGATORIO</span> <i>(rebota a <code>7,03 V</code> en reposo; <code>6,0 V</code> autonomía máx.)</i> · <b>Arranque por defecto: <code>OFF</code></b>. Apaga y desconecta.</li>
  <li style="margin-bottom:3px"><b>Paso 3 — Pegado térmico (HECHO — disipador entero sin cortar):</b> Pega el COB centrado con <code>STARS-922</code> y la <b><code>NTC 10 kΩ</code> plana en el suelo del valle de aleta central bajo el cubo del ventilador</b> (encapsulada en <code>STARS-922</code>). Conserva los 4 pines de latón de fábrica para encajar el disipador en el Módulo 3A.</li>
  <li style="margin-bottom:3px"><b>Paso 4 — Soldar la placa reguladora y comprobar continuidad:</b> Suelda según el <b>Diagrama 2</b> en tu perfboard de baquelita. Con el multímetro en pitido verifica <b>cero cortos</b> entre <code>+15,3 V</code> y <code>GND</code>, y entre <code>Source</code> y <code>GND</code>. Revisa dos veces que la <b>franja plateada del <code>1N4007</code></b> y la <b>pata larga (<code>+</code>) del <code>100 µF</code></b> vayan a <b>Source (verde)</b>.</li>
  <li style="margin-bottom:3px"><b>Paso 5 — Ajustar la curva suave en frío:</b> Conecta el <code>LM2577</code> (a <code>15,3 V</code>) a la placa en frío (~25 °C) con el ventilador enchufado. Gira el trimmer <code>3296Y</code> (~<code>10 kΩ</code>) hasta dejar un arranque en frío <b>fiable y suave</b> (<b><code>~5,7 V</code></b> en el ventilador). Al calentar la NTC con secador/dedos, acelerará progresivamente hacia <code>~9,9–11,1 V</code>.</li>
  <li style="margin-bottom:3px"><b>Paso 6 — Uso seguro sin interruptor:</b> Para encender: inserta la <code>NP-FZ100</code> (ventilador suave, COB apagado) y pulsa <b><code>SW</code></b> en el <code>ZK-5KX</code>. Para apagar: pulsa <b><code>SW</code></b> (enfriamiento gratis 15–30 s) y <b>extrae la <code>NP-FZ100</code> hacia arriba</b> para corte total <code>0,00 mA</code>. <b>El <code>LVP = 6,2 V</code> del <code>ZK-5KX</code> solo apaga el COB (no desconecta el <code>LM2577</code> + ventilador) — nunca dejes la batería puesta tras el corte ni toda la noche.</b></li>
</ol>

<h3 style="margin:6px 0 4px 0">Curva térmica esperada (Source Follower · <code>LM2577 = 15,3 V</code> · <code>3296Y ≈ 10 kΩ</code>)</h3>
<table class="small-table" style="margin-bottom:8px">
  <thead>
    <tr>
      <th>Temp. base aluminio</th>
      <th>NTC 10 kΩ (B≈3950)</th>
      <th>Tensión Gate (<code>V_G</code>)</th>
      <th>Tensión Ventilador (<code>V_fan</code>)</th>
      <th>Comportamiento esperado</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><b>25 °C</b> (frío)</td><td>10,0 kΩ</td><td>~7,65 V</td><td><b>~5,75 V</b> <i>(arranque fiable)</i></td><td>Giro continuo suave y estable</td></tr>
    <tr><td><b>40 °C</b> (tibio)</td><td>5,3 kΩ</td><td>~10,0 V</td><td><b>~8,1 V</b></td><td>Brisa activa moderada</td></tr>
    <tr><td><b>55 °C</b> (trabajo)</td><td>3,0 kΩ</td><td>~11,8 V</td><td><b>~9,9 V</b></td><td>Refrigeración activa firme</td></tr>
    <tr><td><b>70 °C</b> (caliente)</td><td>1,75 kΩ</td><td>~13,0 V</td><td><b>~11,1 V</b></td><td>Casi al máximo (protege PETG)</td></tr>
    <tr><td><b>Fallo NTC en corto</b></td><td>0 Ω</td><td>15,3 V</td><td><b>~13,4 V máx.</b></td><td>Límite seguro (corto puntual tolerado)</td></tr>
  </tbody>
</table>

<h2 style="margin:8px 0 4px 0">5. Consumo real auditado y autonomía (Sony <code>NP-FZ100</code>)</h2>
<table class="small-table">
  <thead>
    <tr>
      <th>Carga</th>
      <th>Voltaje</th>
      <th>Corriente batería</th>
      <th>Potencia real</th>
      <th>Nota térmica / autonomía</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>COB 12,4 W + pérdidas <code>ZK-5KX</code></b> (~75 % efic. 7,2→36 V)</td>
      <td>7,2–8,4 V (in)</td>
      <td>~2,0–2,5 A</td>
      <td>~16,2–16,8 W</td>
      <td>~8–9 W de calor en disipador; ~4 W en <code>ZK-5KX</code></td>
    </tr>
    <tr>
      <td><b>Ventilador 50 mm + <code>LM2577</code> (15,3 V) + MOSFET</b></td>
      <td>7,2–8,4 V (in)</td>
      <td>~0,12–0,25 A</td>
      <td>~1,0–1,9 W</td>
      <td>Disipación máx. <code>IRLZ24N</code> ≤ 0,73 W (seguro sin disipador)</td>
    </tr>
    <tr>
      <td><b>Total al 100 % (<code>NP-FZ100</code>, 16,4 Wh)</b></td>
      <td><b>6,2–8,4 V</b></td>
      <td><b>~2,1–2,95 A</b></td>
      <td><b>~17,5–18,3 W</b></td>
      <td><b>~33–35 min reales con fan</b> hasta <code>LVP = 6,2 V</code> (verificados <b>37 min sin fan</b>, rebota a <code>7,03 V</code>)</td>
    </tr>
  </tbody>
</table>

<!-- ==================== PAGE 5 ==================== -->
<div class="page-break"></div>

<h2>6. Estado final de mediciones (Rev 17 — Listo para ferretería y piezas de prueba)</h2>
<p>
  Ya están <b>100 % verificados e integrados en el CAD Rev 17</b>: Reflecta 90 mm (con rebaje <code>Ø 48×3 mm</code>), condensadora <code>Ø 37,90 × 13,01 mm</code>, batería <code>NP-FZ100</code> (y polaridad), iris <code>SK23</code> (<code>1,80/5,20 mm</code>), <b>portagobos reutilizable <code>Cartucho B</code> (bayoneta 3 pestañas + discos intercambiables <code>Ø 34,0 × 1,00 mm</code>)</b>, módulo <code>ZK-5KX</code>, disipador Pentium III entero + 4 pines + offset COB (<code>LES Ø 9,3 mm</code>), <b>distancia óptica bloqueada en <code>40,0 mm</code></b>, prueba térmica (<b>37 min sin ventilador → 45 °C máx.</b>), <b><code>LM2577 = 43×21×13 mm (15,3 V)</code></b>, perfboard <b><code>30×27×20 mm</code></b>, Faston <b><code>0,40×6,0×4,4 mm</code></b> sin recortar e insertos unificados <b><code>13× M3 × Ø 4,5 mm</code></b>. Solo falta comprar los tornillos <code>M3</code> y la rosca <code>1/4"-20</code>:
</p>

<table class="small-table">
  <thead>
    <tr>
      <th style="width:27%">Estado / Medición</th>
      <th style="width:49%">Detalle o cómo medirlo</th>
      <th style="width:24%">Valor / Estado</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1. Disipador Pentium III + 4 pines</b> <span class="badge">HECHO</span></td>
      <td>Entero sin cortar (aletas verticales <code>±Z</code>, ventilador enrasado <code>0,9 mm</code>, sin rejilla trasera) + compensación COB <code>(+0,25 Y, +1,68 Z)</code>.</td>
      <td>103,4/134,3 × 47,3 × 29,5<br>Pines Ø 2,4 × 15,3 mm<br>48,0 × 33,9 C-a-C</td>
    </tr>
    <tr>
      <td><b>2. COB 12,4 W + NTC central</b> <span class="badge">HECHO</span></td>
      <td>COB con <code>STARS-922</code> y conectores bala; NTC <code>10 kΩ</code> en valle central. Prueba <b>37 min sin ventilador</b>: máx. <code>45 °C</code> disipador / <code>61 °C</code> ZK.</td>
      <td>LES Ø 9,3 mm<br>LM2577 = 15,3 V<br>LVP = 6,2 V</td>
    </tr>
    <tr>
      <td><b>3. Prueba óptica COB → condensadora</b> <span class="badge">HECHO</span></td>
      <td>Barrido lineal <code>22–40 mm</code> (<code>ISO 100, f/4, 1/50 s</code>): ganador absoluto <b><code>40,0 mm</code></b> (<code>99,0 %</code> uniformidad, +12,5 % brillo vs. 30 mm).</td>
      <td><b>40,0 mm BLOQUEADO</b><br>(cara COB → ápice)<br>Sin alargar chasis</td>
    </tr>
    <tr>
      <td><b>4. Contactos <code>Faston 2,8 mm</code> latón</b> <span class="badge">HECHO</span></td>
      <td>Sin recortar, fundidos en calor en suelo PETG con rebaje de <code>1,25 mm</code> en pared plana (holgura <code>+0,15 mm</code> incluso con tolerancia Fase 4).</td>
      <td>0,40 × 6,0 × 4,40 mm<br>Termorretráctil hecha</td>
    </tr>
    <tr>
      <td><b>5. Módulo <code>LM2577</code> + perfboard</b> <span class="badge">HECHO</span></td>
      <td>Montados en vertical en el chasis dorsal de <code>88,0 mm</code> con rib central de <code>2,0 mm</code> (+3,5 mm de techo libre; sin agujero de trimmer).</td>
      <td>LM2577: 43×21×13 mm<br>Perfboard: 30×27×20 mm</td>
    </tr>
    <tr>
      <td><b>6. Iris <code>SK23</code> + Cartucho B + Reflecta</b> <span class="badge">HECHO</span></td>
      <td><code>SK23</code> asimétrico <code>1,80 / 5,20 mm</code> (cara plana de <code>1,80</code> hacia condensadora). <b>Cartucho B reutilizable</b> con anillo de bayoneta para discos gobo planos <code>Ø 34,0 × 1,00 mm</code> (~0,8 g en PETG gris claro, boquilla <code>0,2 mm</code>). Rebaje <code>Ø 48×3 mm</code> en <code>Mod1B</code>.</td>
      <td>Cartucho: 11,2 mm<br>Gobos: Ø 34×1,0 mm<br>Rebaje: Ø 48×3,0 mm</td>
    </tr>
    <tr>
      <td><b>7. Tornillos <code>M3</code> y rosca <code>1/4"-20</code></b> <span class="badge badge-amber">PENDIENTE</span></td>
      <td><b>Comprar en ferretería:</b> <b><code>11× M3×8 mm</code></b> (coge 15–20), <b><code>1× M3×12 mm</code></b> (bloqueo PL) y <b><code>1× M3×20 mm</code></b> (bloqueo enfoque). Insertos de tu caja: <b><code>M3×3/4/5/6 × Ø 4,5 mm</code></b> (4 botes = 80 uds.; ~3 uds./bote).</td>
      <td>Cabeza M3: Allen / Phillips<br>1/4": ___ / ___×___ mm</td>
    </tr>
  </tbody>
</table>

<div class="callout-info avoid-break">
  <b>Recordatorio rápido de polaridad de la batería <code>NP-FZ100</code> (verificada por foto):</b><br>
  Mirando <b>desde arriba hacia dentro</b> de la ranura vertical con la <b>pared plana (panza) hacia ti</b> y la <b>pared biselada al fondo</b>:<br>
  <b>IZQUIERDA = <code>(−) GND</code></b> &nbsp;·&nbsp; <b>DERECHA = <code>(+) +7,2–8,4 V</code></b> &nbsp;(separación entre centros: <code>5,0 mm</code>). <i>¡Comprueba siempre con el multímetro antes de conectar el <code>ZK-5KX</code> y el <code>LM2577</code>!</i>
</div>

</body>
</html>
"""

def main():
    tmp_html = REPO_ROOT / "docs" / "references" / "_workshop_guide_tmp.html"
    tmp_html.write_text(HTML_CONTENT, encoding="utf-8")

    browsers = [
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((b for b in browsers if b.exists()), None)
    if browser is None:
        print("ERROR: Neither Edge nor Chrome found for headless PDF rendering.", file=sys.stderr)
        sys.exit(1)

    file_url = tmp_html.resolve().as_uri()
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--print-to-pdf-no-header",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUT_PDF.resolve()}",
        file_url,
    ]
    print(f"Rendering PDF with {browser.name}...")
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    try:
        tmp_html.unlink()
    except OSError:
        pass
    if res.returncode != 0 or not OUT_PDF.exists():
        print("STDOUT:", res.stdout)
        print("STDERR:", res.stderr)
        sys.exit(1)
    print(f"OK: Wrote {OUT_PDF} ({OUT_PDF.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
