# DRAM Scaling After 1c: 4F², Wafer Bonding And 3D DRAM

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- The industry has split. Samsung, SK hynix and CXMT are developing 4F² cells with vertical transistors, while Micron said in October 2026 that it will extend 6F², add wafer bonding at 1ε and go directly to 3D DRAM.[^S299][^S569]
- Wafer bonding is likely to reach production before 4F² does. The Elec reports that Samsung will bond D1b cells to a D1d periphery on the existing 6F² layout for HBM5, with line transfer targeted for the second half of 2027, and has left its 4F² product with a 2028 target.[^S565]
- CXMT set the most aggressive public date, a 4F² server DDR5 module by the end of 2026.[^S568] No independent confirmation of shipment was found by 28 December. Its technical evidence is a 32Gb, 9.2 Gb/s chip scheduled for ISSCC in February 2027.[^S561]
- 3D DRAM has moved from material stacks to devices. Samsung reported a 16-tier structure in June 2026, but no vendor has given a production date, and SK hynix's roadmap has pointed to about 2030.[^S036][^S562]
- Samsung plans to use High-NA EUV in DRAM volume production by 2028.[^S588] Micron places it at its first sub-10 nm-class node, after 1ε, without a date.[^S569]
- Equipment intensity rises on every route. Bonders, epitaxy, atomic-layer deposition and etch gain first, and lithography gains depend on which cell wins.

## Why 6F² Is Running Out

A DRAM cell needs one access transistor and one capacitor. The mainstream 6F² layout places each cell in a rectangle of 2F by 3F, where F is the minimum feature size. For most of the past decade vendors shrank F by one or two nanometers per node and accepted smaller gains each time. Four limits now arrive together.

**Capacitor.** The signal on the bitline depends on cell capacitance. A smaller footprint forces a taller, thinner capacitor, which is harder to etch, more likely to bend, and leaves less room for the dielectric. Samsung says cell capacitance has fallen sharply at its 11 nm-class node.[^S562]

**Sense margin.** Bitline capacitance does not fall as quickly as cell capacitance, so the voltage the sense amplifier must detect gets smaller while device mismatch grows.

**Access transistor.** The transistor must hold charge for tens of milliseconds and still switch quickly. Shorter channels leak more, and refresh intervals halve above 85 °C.[^S596] Samsung uses a gate oxide below 45 Å and a gate with two work functions to control leakage at 1c.[^S562]

**Periphery.** Peripheral transistors are made before the capacitors and must survive several hours at 550–600 °C, which rules out the best logic processes.[^S586] They also occupy die area that could hold cells.

Micron expects a mid-20s percent density gain at 1δ, its next node, and says DRAM is "nearing atomic limits" although several more planar nodes are possible.[^S299][^S569]

```mermaid
flowchart TB
    Now["6F² planar cell<br/>1c, 1γ, then 1d, 1δ"] --> Q{"What limits density?"}
    Q --> Per["Periphery area and heat budget"]
    Q --> Tr["Transistor footprint and litho pitch"]
    Q --> Cp["Capacitor pitch"]
    Per --> WB["Wafer bonding<br/>6F² cells, separate CMOS wafer"]
    Tr --> VC["4F² vertical transistor<br/>usually with wafer bonding"]
    Cp --> TD["3D DRAM<br/>horizontal cells in tiers"]
    Cp --> CL["Capacitor-less cells<br/>floating body, oxide 2T0C"]
    WB --> TD
    VC --> TD
```

## 4F² And The Vertical Transistor

A 4F² cell measures 2F by 2F. At the same feature size it is one-third smaller than a 6F² cell and in theory allows 50% more cells in the same area. The Elec cites a gain of about 30–50% for the same die area.[^S566] To fit the transistor under a 2F by 2F footprint, the channel is turned upright, the bitline runs beneath it, and the capacitor sits on top. Samsung calls this a vertical channel transistor (VCT), SK hynix a vertical gate (VG), and CXMT a vertical surrounded gate (VSG).[^S564][^S568]

The layout can be read in a second way. For a given cell area, 4F² allows a feature size about 22% larger than 6F². As arithmetic, a 4F² cell drawn at 12 nm has the same area as a 6F² cell drawn at 9.8 nm. This matters most to a supplier without EUV, which is CXMT's position.[^S287]

The vertical cell introduces its own problems. The channel body is isolated from the substrate, so charge can accumulate and disturb the threshold voltage. Neighboring buried bitlines couple strongly. Contacts must be made from both sides, which usually requires thinning and bonding. SK hynix's VLSI 2026 paper adds bitline shielding, a shared back gate and die thinning to deal with these effects.[^S562] Samsung is reported to have moved its channel from silicon to indium gallium zinc oxide to reduce leakage, and to be still deciding on the wordline metal.[^S566]

### Vendor Positions

| Vendor | Architecture | Best public evidence | Date and source label |
|---|---|---|---|
| Samsung | VCT 4F², cells on periphery, hybrid copper bonding | 16Gb chip at ISSCC 2026; working die on its 10a process reported in March 2026.[^S563][^S566][^S568] | 2028 target for D0AV (press report, November). October reports had described no firm timeline.[^S565][^S568] |
| SK hynix | VG 4F², periphery on cells, fusion bonding with deep silicon vias | Electrical data at VLSI 2026; 16Gb DDR5 at ISSCC 2027.[^S561][^S562] | Reported for the 10b node, one step after Samsung's 10a (press report).[^S566][^S568] No company date. |
| CXMT | VSG, hybrid copper bonding | 32Gb DDR5 at 9.2 Gb/s, ISSCC 2027; earlier 8Gb array at IEDM 2023.[^S561][^S568] | Server RDIMM by end-2026 (company president, reported by Yicai). Korean reports expect only partial use of 4F² at first.[^S568] |
| YMTC | VCT 4F² LPDDR5 at 9,600 MT/s | Development project; no conference chip found | Fab 3 production only if it qualifies (prospectus, reported by Counterpoint).[^S288] |
| Micron | None | Reported to have researched it for two decades before stopping.[^S569] | Not on the roadmap (company statement).[^S299] |

## Micron's Decision To Skip 4F²

Scott DeBoer, Micron's president and chief technology and products officer, called the 4F² density advantage "a bit of a myth." His argument is that capacitor pitch sets DRAM density, so a smaller transistor underneath does not help if the capacitors cannot be packed more closely.[^S299] Each cell needs one capacitor. If the capacitor array is already at its minimum pitch, 4F² and 6F² cells of equal area store the same number of bits.

The counter-argument has three parts. First, a square grid at larger F relaxes patterning, which helps cost even at equal density. Second, vertical transistors free the substrate and pair naturally with a separate periphery wafer. Third, the vertical device and bonding skills carry over to 3D DRAM. SK hynix presented 4F² vertical gate and 3D DRAM as parts of one sub-10 nm roadmap in 2025.[^S568]

Both views can be right for different companies. Micron has the lead in the current 6F² node and can concentrate capital on one architecture change. CXMT lacks EUV and gains more from relaxed pitch. Samsung has hedged by separating bonding from 4F². The Futurum analysis that supports Micron's logic also states the risk plainly: if 4F² yields at economic cost, Micron has given up a node of density.[^S299]

## Wafer Bonding And Separate Periphery

Bonding separates two processes that have been forced to share one thermal budget. The cell wafer can use the high-temperature steps it needs. The CMOS wafer can use logic-class gates, junctions and epitaxy. The cell wafer gains area because decoders and sense amplifiers move off it.

Samsung's D0A is the most concrete example. The cells use the mature D1b process and the core and peripheral circuits use D1d. The product target is HBM5, and Samsung has kept a conventional single-wafer D1d for LPDDR.[^S565] The choice puts the extra cost into the product with the highest price per bit. Samsung has not officially confirmed the plan. Micron says only that 1ε will use wafer bonding and has not disclosed which structures it will join.[^S569]

SK hynix faces a sourcing question, because it has no in-house 300 mm logic line for the periphery wafer. In April it was reported to be weighing internal investment against outsourcing.[^S566] At IEDM 2026 it called for memory-specific high-k, replacement-gate and FinFET processes for the periphery.[^S442] If the periphery moves to foundries, part of DRAM's value moves with it.

Imec has shown where this could lead. Its proposal stacks several array-only die on a single CMOS die through sub-2 µm hybrid bonding, and its simulation of a 20-high stack gives 1.42 times the bit density and 3.66 times the energy efficiency of a conventional next-generation HBM.[^S442]

## 3D DRAM

3D DRAM lays the cell on its side and stacks it in tiers, as NAND did a decade earlier. The transistor and capacitor both run horizontally, so density grows with the number of tiers and the capacitor length no longer has to fit a shrinking footprint.

Samsung's VLSI 2026 paper reported the first 16-tier structure, with gate-all-around transistors, horizontal capacitors and a periphery wafer bonded to the back of the cell wafer.[^S562] Its IEDM paper lists the remaining problems: noise between facing bitlines, retention loss from low threshold voltage, gate-induced leakage and floating-body effects, overlay during bonding, and the effect of vias on transistor leakage.[^S442]

Tier count matters because a horizontal cell has a long footprint. As an illustration with assumed dimensions, a cell 500 nm long and 40 nm wide covers 20,000 nm², about 20 times a planar cell of 1,000 nm². It would need roughly 20 tiers to match planar density before counting staircase pads and isolation. A 16-tier demonstrator therefore proves integration and does not yet prove a density advantage.

The materials requirement is also severe. The leading approach grows alternating silicon and silicon-germanium layers by epitaxy and later removes the silicon-germanium. Imec and Ghent University grew 120 layers on a 300 mm wafer in 2025.[^S241] Reliability is another concern. A Georgia Tech model predicts that stacked cells would fail RowHammer and column-disturb tests at about 57,000 and 120,000 activations, within a normal refresh window.[^S442]

Micron lists two generations, 3D1 and 3D2, between its first and second sub-10 nm nodes and calls them a parallel path with no date.[^S569] The Elec reports that Samsung would move to 3D DRAM after three 4F² generations.[^S566]

## Capacitor-Less And Oxide-Channel Options

Removing the capacitor would remove the hardest module. Three approaches had new evidence in 2026.

- **Floating-body cell.** SK hynix stored charge in the body of its 4F² vertical-gate transistor and measured 170 seconds of retention at 85 °C. The flow is the same as its 1T1C vertical-gate process without the capacitor step, so it could serve as a later option on the same line.[^S442] The program abstract gives no array size, read margin or endurance.
- **NAND-like 3D cell.** NEO Semiconductor reported a 3D X-DRAM proof of concept in April with latency below 10 ns, retention above one second at 85 °C and endurance above 10¹⁴ cycles, built with 3D NAND-type processes at a Taiwanese research fab.[^S590] The release does not state the layer count, cell variant or yield. Array implementation is the next phase, and the business model is licensing.
- **Oxide-semiconductor 2T0C.** Imec's two-transistor cell uses an IGZO channel with extremely low leakage. Retention has improved from more than 400 seconds in 2020 to more than 4.5 hours, and the material can be deposited at low temperature above logic.[^S591] A VLSI 2026 paper showed four stacked tiers with three bits per cell.[^S562]

Oxide channels also appear in 1T1C cells. Kioxia taught its oxide-channel DRAM technology (OCTRAM) at IEDM 2026 as a route to both 4F² and 3D DRAM, and CXMT co-authored a paper on five-tier oxide transistors with a ten-year bias-stress lifetime.[^S442] The weakness of the material is drift under bias and exposure to hydrogen, which is why reliability dominates the literature.

These cells are more likely to appear first as embedded or buffer memory than as a replacement for commodity DRAM, because their read currents and process maturity are lower.

## High-NA EUV

High-NA EUV raises numerical aperture from 0.33 to 0.55 and can print in one exposure what now takes several. Samsung expects it to simplify the DRAM process and says it will be first to use it in DRAM volume production, by 2028.[^S588] ASML's management said in October that TSMC plans volume use in 2030, which makes memory an early adopter.[^S574] Micron assigns High-NA to its zeta node and new materials to the following eta node.[^S569]

The interaction with cell architecture is often missed. High-NA helps most when lateral pitch keeps shrinking, which favors extended 6F². A 4F² cell relaxes the pitch for one or two generations, and 3D DRAM relaxes it further. Vendors that succeed with vertical architectures may therefore use fewer High-NA layers than a planar roadmap would imply. Micron has secured DUV and EUV supply from ASML through the end of the decade and plans more EUV at 1δ, which is consistent with its planar path.[^S271]

## Equipment Implications

| Module | Bonded 6F² | 4F² vertical transistor | 3D DRAM |
|---|---|---|---|
| Lithography | Unchanged for cells | Relaxed pitch, more overlay-critical steps | Fewer critical layers per bit |
| Etch | Added via and thinning steps | High-aspect-ratio pillar etch | Deep trench and selective lateral recess |
| ALD and atomic-layer etch | Similar | Conformal gate stack around pillars | Highest use, inside long horizontal cavities |
| Epitaxy | Peripheral source/drain.[^S589] | Same, plus channel options | Thick multilayer stacks, a new high-volume step |
| Bonding and CMP | One wafer bond per device wafer | Usually one, plus thinning | One bond, high overlay demand |
| Metrology | Bond voids and overlay | Buried bitline and pillar profile | Tier-by-tier defects that are optically hidden |

Tool makers have begun to position for this. Applied Materials launched a DRAM epitaxy system in June 2026.[^S589] ASML shipped an overlay system specified for the 1d node in the third quarter.[^S574] SEMI expects DRAM equipment spending to rise from $46.1 billion in 2026 to $78.8 billion in 2028, but most of that is capacity for 1c, 1γ and 1d-class wafers.[^S280][^S281] Export rules could also shape the contest: the bill passed by Congress in December covers hybrid bonders and immersion DUV tools for China, the two tool classes on which CXMT's and YMTC's 4F² plans depend.[^S289]

## Timeline By Vendor

```mermaid
timeline
    title DRAM architecture milestones and targets
    2026 : Samsung 4F² 16Gb paper and 16-tier 3D DRAM device
         : Micron drops 4F²
         : CXMT 4F² module target, not confirmed
    2027 : ISSCC chips from CXMT and SK hynix
         : Micron 1δ ramp in second half
         : Samsung D1d and bonded D0A line transfer (reported)
    2028 : Samsung 4F² target (reported)
         : Samsung High-NA EUV in DRAM
    2029-2030 : HBM5 volume window (analyst)
              : SK hynix 3D DRAM roadmap window
    No date : Micron 1ε bonding, High-NA node, 3D1 and 3D2
```

| Window | Vendor | Milestone | Source label |
|---|---|---|---|
| End-2026 | CXMT | First 4F² server DDR5 RDIMM | Company statement; delivery not verified.[^S568] |
| February 2027 | CXMT, SK hynix | Vertical-gate DDR5 chips at ISSCC | Conference program.[^S561] |
| 2H27 | Micron | 1δ ramp, 6F², more EUV | Company guidance.[^S271][^S299] |
| 2H27 | Samsung | D1d (LPDDR) and D0A (HBM5) transferred to production lines | Press report, unconfirmed.[^S565] |
| Late 2026 or 2027 onward | YMTC | 4F² LPDDR5 at Fab 3 if qualified | Prospectus via analyst and press.[^S287][^S288] |
| 2028 | Samsung | 4F² D0AV; High-NA EUV in DRAM volume production | Press report for the first, company statement for the second.[^S565][^S588] |
| After Samsung's first 4F² node | SK hynix | 4F² VG at 10b | Press report.[^S566] |
| 2029–2030 | Industry | Full-scale hybrid bonding with HBM5 | Counterpoint forecast.[^S336] |
| About 2030 | SK hynix | 3D DRAM | Company roadmap, 2025.[^S036] |
| Undated | Micron | 1ε wafer bonding, zeta High-NA, 3D1 and 3D2 | Company roadmap.[^S569] |

## Assessment

The following is a judgment based on the evidence above and not a vendor forecast.

- **Most likely path.** Extended 6F² carries the bulk of DRAM bits through 2029. Bonded-periphery DRAM enters through HBM5, where price supports a second wafer.
- **4F² in volume before 2028 is unlikely outside China.** Published chips show function and speed, and none reports yield. CXMT has the strongest incentive to ship early at low yield because it cannot use EUV.
- **3D DRAM before 2030 is unlikely.** The gap between 16 tiers and a density-positive part, together with multilayer epitaxy cost, suggests several more years.
- **Supply effect.** Each route adds wafers, steps or both per bit in its first generation. Density gains should not be converted directly into bit-supply growth, especially while HBM takes a rising share of wafers.[^S271][^S297]

## Risks

- **Bond yield.** Losses on two wafers and the bond multiply. A 20% die-per-wafer gain disappears if combined yield falls by about 17%.
- **Cost timing.** TrendForce's base case has conventional DRAM contract prices falling from the first quarter of 2028, when several new architectures are due.[^S294] A weaker market would favor the cheapest qualified node.
- **Reliability.** Floating-body effects, oxide-channel drift and new disturbance modes need field-length data.
- **Name inflation.** Labels such as D0A, 10a and 1ε are not comparable across vendors, and "3D DRAM" is used in the press for bonded-periphery DRAM that has only one cell layer.
- **Policy.** Limits on bonders, immersion tools or servicing could delay CXMT and YMTC. Patents could affect all bonded designs.

## Watchlist

- Independent teardown of a CXMT 4F² module, including whether the full array uses the vertical cell.
- Yield or retention statistics in the February 2027 ISSCC papers.
- Whether Samsung confirms D0A for HBM5 samples.
- Micron's G11 NAND bonding yield in the second half of 2027, as a lead indicator for 1ε.[^S299]
- A 3D DRAM array of 32 or more tiers with working periphery.
- The first High-NA layer in a DRAM production flow, and which layer it is.
- Epitaxy, hybrid-bonder and atomic-layer-etch orders that customers identify as DRAM.

Related files: [08-manufacturing-process/01-dram-process-flow.md](../08-manufacturing-process/01-dram-process-flow.md) for the current process sequence, [02-hybrid-bonding-advanced-packaging.md](02-hybrid-bonding-advanced-packaging.md) for bonding, and [01-academic-industry-research.md](01-academic-industry-research.md) for the conference papers.

## Sources

[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S241]: Next-generation 3D DRAM approaches reality as scientists achieve 120-layer stack using advanced deposition techniques, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/next-generation-3d-dram-approaches-reality-as-scientists-achieve-120-layer-stack-using-advanced-deposition-techniques
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S564]: Huawei, CXMT Challenge Samsung and SK hynix at ISSCC, The Elec, published 2026-11-25, https://www.thelec.net/news/articleView.html?idxno=15909
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S586]: A technology platform for thermally stable DRAM peripheral transistors, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/technology-platform-thermally-stable-dram-peripheral-transistors
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S590]: NEO Semiconductor Demonstrates 3D X-DRAM Proof-of-Concept, Secures Strategic Investment to Advance AI Memory, NEO Semiconductor via PR Newswire, published 2026-04-23, https://www.prnewswire.com/il/news-releases/neo-semiconductor-demonstrates-3d-x-dram-proof-of-concept-secures-strategic-investment-to-advance-ai-memory-302751895.html
[^S591]: Disrupting the DRAM roadmap with capacitor-less IGZO-DRAM technology, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/disrupting-dram-roadmap-capacitor-less-igzo-dram-technology
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
