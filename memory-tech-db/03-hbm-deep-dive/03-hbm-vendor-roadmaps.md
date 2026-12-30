# HBM Vendor Roadmaps: SK hynix, Samsung, And Micron

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- SK hynix still leads HBM, but its lead has shrunk quickly. Counterpoint puts 3Q26 revenue share at SK hynix 44%, Samsung 35% and Micron 21%, against 56% and 23% for the two Korean suppliers a year earlier.[^S277] TrendForce forecasts that Samsung takes the revenue lead in 2027 with 40%, ahead of SK hynix at 32% and Micron at 23%.[^S295]
- All three suppliers have sold out 2027 HBM. Samsung says so at agreed target prices, Micron has fixed price and volume, and SK hynix has finished 2027 negotiations and describes DRAM and HBM volume as effectively sold out through 2029.[^S346][^S271][^S345]
- The 2027 supply increase comes from sites that already exist: SK hynix's M15X and the P&T6 conversion, Samsung's P4 and line conversions, and Micron's Tongluo fab and Singapore packaging plant.[^S345][^S355][^S348][^S271]
- New greenfield fabs matter mainly from 2028. Yongin's first cleanroom is scheduled for February 2027, Samsung P5 for the first half of 2028, Micron ID2 for late 2028 and Hiroshima for late 2028.[^S361][^S348][^S271][^S368]
- Base dies have joined wafers and packaging as a constraint. Samsung's memory division reportedly needs about 30,000 4nm-equivalent base-die wafers per month in 2027, double the 2026 level.[^S365]
- U.S. HBM production is a 2029–2031 story. SK hynix plans mass production in Indiana in the second half of 2029, and Micron chose Marcy, New York for a $25 billion packaging site starting around 2031.[^S350][^S271]

HBM supply is a three-layer problem: front-end DRAM wafers, stacking and package capacity, and customer-specific qualification. A vendor can announce bandwidth without enough stacking capacity, build a fab without enough packaging, or meet a standard while waiting for a named accelerator to qualify it. The relevant comparison is which supplier can convert wafer starts, base dies, stack assembly, test and customer allocation into qualified volume.

Public share estimates vary by method and period and should be read with their dates. For 2025, one report gave SK hynix 61%, Micron 21% and Samsung 17%, another put SK hynix at about 57%, and IDC data in SK hynix's registration statement gave it 63.2%.[^S023][^S067][^S273] The 2026 pattern is clearer than any single figure: Samsung recovered with HBM4, Micron held about a fifth of the market, and SK hynix ceded share even though TrendForce expects its HBM revenue to keep growing in 2027.[^S277][^S295]

```mermaid
gantt
    title HBM Capacity And Platform Timeline As Of December 2026
    dateFormat  YYYY-MM
    axisFormat  %Y
    section SK hynix
    M15X ramp to full capacity                 :done, sk1, 2026-02, 2026-12
    HBM4E 8-high mass production announced     :milestone, sk2, 2026-12, 0d
    P&T6 packaging conversion ramp             :sk3, 2026-06, 2027-06
    Yongin Y1 first cleanroom                  :milestone, sk4, 2027-02, 0d
    P&T7 packaging and test construction       :sk5, 2026-04, 2028-02
    Indiana packaging construction             :sk6, 2026-08, 2028-10
    Yongin Y2 construction to first cleanroom  :sk7, 2027-07, 2029-06
    Indiana HBM mass production                :milestone, sk8, 2029-07, 0d
    section Samsung
    HBM4 mass production starts                :milestone, ss1, 2026-02, 0d
    HBM4E samples to qualification             :ss2, 2026-05, 2027-03
    HBM4E ramp, first half to second half      :ss3, 2027-03, 2027-12
    Taylor Fab 1 operations                    :milestone, ss4, 2027-06, 0d
    P5 first cleanroom expected                :milestone, ss5, 2028-03, 0d
    Large-scale hybrid bonding window          :ss6, 2029-01, 2030-12
    section Micron
    Singapore HBM packaging first output       :milestone, mu1, 2027-01, 0d
    Idaho ID1 first wafers                     :milestone, mu2, 2027-06, 0d
    Tongluo product shipments                  :milestone, mu3, 2027-06, 0d
    Marcy pilot in leased cleanroom            :mu4, 2028-01, 2030-12
    Idaho ID2 cleanroom ready                  :milestone, mu5, 2028-11, 0d
    Hiroshima first output                     :milestone, mu6, 2028-11, 0d
    Clay NY first wafers                       :milestone, mu7, 2030-06, 0d
    Marcy HBM packaging production             :milestone, mu8, 2031-06, 0d
```

Bars and milestones use the midpoint where a company has given only a half-year or a season. They are guidance as of late December 2026.

## Strategic Map

Three constraints are often blended in headlines. DRAM wafer capacity controls how many advanced dies can be made, so allocation to HBM tightens DDR, LPDDR and GDDR supply. Back-end capacity controls how many dies can be thinned, connected by TSV, stacked, molded or underfilled, tested and shipped. Platform qualification controls which cubes can go to NVIDIA, AMD, Broadcom, Google, Amazon, Microsoft or Meta.

This is why capacity headlines mislead. A greenfield fab may not affect HBM for two years. A packaging plant can add HBM output without adding wafer starts. A qualification win can redirect existing wafers. In March 2026 SK Group chairman Chey Tae-won said industry wafer supply lagged demand by more than 20% and that shortages could persist for four to five years, while warning that excessive focus on HBM could worsen conventional DRAM shortages.[^S067] By October SK hynix was guiding to demand exceeding supply through 2030.[^S269]

HBM's claim on wafers is growing. TrendForce puts HBM at about 23% of DRAM wafer input in 2026 and about 30% in 2027, when it supplies roughly 13% of bits.[^S297] Micron expects the wafers needed per HBM bit to rise from about three times standard DRAM at HBM3E to near four times at HBM4E and more than five times at HBM5.[^S271] Each generation therefore needs more capacity just to hold bit output steady.

The three suppliers also entered HBM4E with different technical choices. SK hynix pairs 1c DRAM with a 12nm base die and Advanced MR-MUF; Samsung pairs 1c DRAM with its own 4nm base die and TC-NCF; Micron moves to 1-gamma DRAM and an outside foundry for the base die.[^S282][^S344][^S347][^S271] The comparison of those choices, the move to 8-high and custom HBM are covered in [06-hbm4e-custom-hbm-base-die.md](06-hbm4e-custom-hbm-base-die.md).

### What Changed In The Second Half Of 2026

| Topic | Position in mid-2026 | Position in late December 2026 |
|---|---|---|
| HBM leadership | SK hynix far ahead; Samsung described as recovering from HBM3E delays.[^S023] | Nine-point gap in 3Q26 revenue share; TrendForce forecasts Samsung first in 2027.[^S277][^S295] |
| Leading HBM4E product | 12-high 48 GB samples from both Korean suppliers.[^S344][^S282] | First mass-production announcement is 8-high 32 GB; 12-high continues.[^S282] |
| Yongin first fab | Operation expected in May 2027.[^S064] | First cleanroom February 2027; second fab approved.[^S361] |
| Samsung Taylor | First phase targeted for the end of 2026.[^S070] | Operations to commence in 2027; tools and line-setup wafers going in.[^S270][^S346] |
| Micron U.S. HBM packaging | Associated with Idaho.[^S072] | Marcy, New York, about 2031, after a leased cleanroom from 2028.[^S271] |
| Micron Tongluo | Meaningful output in 2H27.[^S073] | Product shipments in mid-2027.[^S271][^S272] |
| Base dies | Vendor-internal design choice. | Foundry allocation with a reported shortage at Samsung and a reported TSMC 3nm request from NVIDIA.[^S365] |
| Hybrid bonding | Samsung had committed to it for HBM4 in 2025; both Korean suppliers kept it in development.[^S336] | Ruled out for HBM4E by SK hynix; Samsung volume seen around 2029–2030.[^S336][^S364] |

The common thread is that DRAM output dates held or moved earlier, while hybrid bonding and U.S. sites moved later.

## Capacity Stack: What Has To Scale

HBM expansion has six layers, and a dollar of capex does not buy the same thing in each.

1. **Advanced DRAM wafers.** HBM4 and HBM4E need leading nodes with good speed, leakage and repair characteristics. A new fab adds supply only after cleanroom completion, tool move-in, process qualification, yield ramp and customer validation. HBM dies are also larger than standard DRAM dies, and Samsung expects HBM4E and HBM5 to add die area and metal layers again.[^S346]
2. **TSV and die preparation.** Dies are thinned, vias formed and filled, and keep-out zones managed. SK hynix's 16-high HBM4 thins core dies to below 50 µm.[^S336] Yield loss here is multiplicative, because one bad die or connection can ruin a stack.
3. **Base dies.** Until HBM4 this was a minor input. With logic-process base dies it is a foundry allocation, and shorter stacks raise the number needed for the same DRAM output.[^S345][^S365]
4. **Stacking and packaging.** P&T6, P&T7, Indiana, Micron Singapore and Marcy belong here. They do not add wafer starts, but can be the limiting step when wafers exist and finished cubes do not.
5. **High-speed test and known-good-die logistics.** Stacks are tested at die, stack, package and often customer-board level. Test time rises with interface width, height, error management and thermal screening, and custom base dies add functions that a generic memory flow cannot screen.
6. **Customer allocation.** HBM is reserved years ahead. SK hynix has long-term agreements with 14 customers covering more than half of its 2027 and 2028 capacity.[^S269] Micron reports 29 take-or-pay agreements with about $172 billion of remaining obligations at minimum prices, across all memory products.[^S300]

## Vendor Comparison By Bottleneck

| Bottleneck | SK hynix | Samsung | Micron |
|---|---|---|---|
| HBM revenue share, 3Q26 (Counterpoint) | 44%.[^S277] | 35%.[^S277] | 21%.[^S277] |
| 2027 share forecast (TrendForce) | 32%, from 45% in 2026.[^S295] | 40%, from 34%.[^S295] | 23%, from 21%.[^S295] |
| Near-term DRAM wafers | M15X at full capacity by year-end 2026.[^S269] | P4 third cleanroom opened October 2026; line conversions.[^S348] | Tongluo shipments from mid-2027; ID1 first wafers mid-2027.[^S271][^S272] |
| Next DRAM wafers | Yongin Y1 from February 2027; Y2 from June 2029.[^S361] | P5 first cleanroom expected 1H28.[^S348] | ID2 cleanroom late 2028; Hiroshima output late 2028; Clay 2030.[^S271][^S368] |
| Packaging and test | P&T6 ramp in 1H27; P&T7 late 2027 to early 2028; Indiana 2H29.[^S355][^S350] | In-house; hybrid-bonding line of about 50 tools planned at Pyeongtaek.[^S364] | Singapore early 2027; Marcy about 2031.[^S368][^S271] |
| Base die | 12nm for standard HBM4E; 3nm reportedly for custom.[^S282][^S353] | Own 4nm; reported shortage; 2nm for HBM5.[^S344][^S365][^S062] | In-house for HBM4; outside foundry from HBM4E.[^S353] |
| 2027 commitments | Negotiations finalized.[^S345] | Sold out.[^S346] | Sold out, price and volume fixed.[^S271] |
| Main exposure | Lower HBM4 pricing under its NVIDIA arrangement.[^S295] | Turning HBM4E and custom samples into volume while base dies are short. | Many simultaneous sites; later U.S. packaging. |

Each advantage maps to a different bottleneck. SK hynix has the deepest production record and the most explicit near-term capacity. Samsung has the most available wafer base and an in-house foundry. Micron has the broadest geography and a fixed 2027 book.

The same information arranged by year shows why supply stays tight through 2027 and why 2028 is the year to stress-test:

| Year | Front-end additions relevant to HBM | Back-end additions relevant to HBM |
|---|---|---|
| 2026 | M15X to full capacity; Samsung P4 third cleanroom and 1c conversion.[^S269][^S348] | Existing lines; P&T6 conversion under way.[^S355] |
| 2027 | Yongin Y1 first cleanroom; ID1 first wafers; Tongluo shipments.[^S361][^S271] | Micron Singapore early in the year; P&T6 full operation in 1H27; first P&T7 section late in the year.[^S368][^S355] |
| 2028 | P5 first cleanroom; Yongin Y1 volume; Hiroshima first output late in the year.[^S348][^S064][^S368] | P&T7 wafer-level packaging; Indiana cleanroom; Micron leased cleanroom in New York.[^S355][^S350][^S271] |
| 2029–2031 | Yongin Y2; ID2 output; Clay first wafers in 2030.[^S361][^S271] | Indiana mass production; Marcy around 2031; hybrid-bonding volume at Samsung.[^S350][^S271][^S364] |

## SK hynix: Leader Defending Share

SK hynix built its lead by continuing to invest through the 2023 downturn, while Samsung's HBM3E delays cost it NVIDIA momentum.[^S023] The lead now rests on scale and reliability more than exclusivity. The company began full-scale HBM4 shipments in 3Q26 and expected HBM4 to pass HBM3E in volume and revenue in 4Q26.[^S269] It says HBM4 yield exceeded its plan and that customer requests are more than double what it can supply.[^S345]

Two factors explain why share is falling anyway. Samsung, which had struggled to qualify HBM3E at NVIDIA, shipped HBM4 in volume, and Micron joined in the second half.[^S277] TrendForce also attributes slightly lower HBM4 pricing at SK hynix to its long-standing arrangements with NVIDIA, which limits revenue growth in 2027 even as volume expands.[^S295] January 2026 reporting put its allocation of NVIDIA's Vera Rubin HBM orders at around 70%.[^S336] A multi-year supply and co-development agreement with NVIDIA is part of the letters of intent the two groups signed in July 2026. The headline value of more than $500 billion also covers AI data centers and should not be read as HBM backlog.[^S366]

### Cheongju: M15X, P&T6 And P&T7

M15X is the main source of incremental HBM DRAM in 2026 and 2027. Wafer production was scheduled to begin in February 2026, and the company planned to reach full capacity by year-end.[^S068][^S269] It cited that ramp, together with 1c conversion, for a guided mid-20% sequential rise in DRAM bit shipments in 4Q26.[^S345]

The back end is catching up in two steps. P&T6, converted from the former M8 plant, is reported to reach full-scale operation in the first half of 2027 and could add more than 20,000 wafers per month of HBM processing at full capacity.[^S355] P&T7 is the larger project, a KRW 19 trillion packaging and test plant started in April 2026 with completion targeted for the end of 2027.[^S065] The Bell reports that its wafer-test section is due in October 2027 and its wafer-level packaging lines in February 2028.[^S355] If P&T7 slips, wafers from M15X and Yongin cannot be converted into cubes at the planned rate.

M17 should no longer be counted as HBM capacity. The July 2026 plan described a KRW 100 trillion Cheongju program that mixed NAND and HBM packaging.[^S064] The board's August approval defines M17 as a NAND fab, with KRW 19.1 trillion committed, construction from February 2027 and a first cleanroom in December 2028.[^S361]

### Yongin

Yongin is the long-duration DRAM site, with a KRW 600 trillion program and a four-fab buildout pulled forward to 2033 from 2045.[^S064] The first fab, Y1, targets its first cleanroom in February 2027; the July plan had put the start of operations in May 2027.[^S361][^S064] A DRAM fab typically takes a year to eighteen months to ramp, so market impact falls in 2028 and 2029.[^S064]

The second fab, Y2, was approved in August 2026 at KRW 35.2 trillion for HBM and next-generation DRAM. Construction starts in July 2027 and the first cleanroom opens in June 2029.[^S361] SK hynix says it is accelerating shells but will open cleanrooms in phases and match equipment to demand.[^S345] That gives it an option: buildings are committed, while most tool spending can still be delayed if the cycle turns.

### Indiana

SK hynix broke ground on its West Lafayette packaging plant on August 27, 2026. The cleanroom is due in October 2028 and HBM mass production in the second half of 2029, using DRAM wafers shipped from Korea.[^S350] The investment is about $3.87 billion, supported by up to $458 million in CHIPS grants and $570 million in loans.[^S350][^S273] It provides a U.S. finishing step for American customers and does not change wafer supply.

### HBM4E And Beyond

The December 27 announcement of 8-high HBM4E mass production gave SK hynix the first production claim of the generation.[^S282] Observers read the output as customer samples, and the company had earlier guided to full-scale HBM4E production in 2027.[^S347] It is keeping MR-MUF for HBM4E and says hybrid bonding will not be ready for that generation.[^S336]

## Samsung: Recovery Turning Into Expansion

A year ago Samsung's HBM business was a requalification story. It is now the growth leader. HBM4 sales more than tripled quarter on quarter in 3Q26 and reached 60% of its HBM sales, and management said HBM share had caught up with its overall DRAM share ahead of plan.[^S346] Its DRAM share in the quarter was 37.8%.[^S274]

### HBM4 And HBM4E Product Roadmap

Samsung began HBM4 mass production and commercial shipment on February 12, 2026, with 1c DRAM, a 4nm base die, 11.7 Gb/s operation and up to 3.3 TB/s per stack.[^S152] Starting on its newest DRAM and logic nodes was a risk that paid off. The company says stable yields came without a redesign.[^S152] In June NVIDIA said all three suppliers had passed HBM4 certification for Vera Rubin.[^S023]

HBM4E followed quickly. Samsung shipped 12-high 48 GB samples in May 2026 at 14 Gb/s, scalable to 16 Gb/s, and plans 8-high 32 GB and 16-high 64 GB versions.[^S344] Company guidance is mass production in 1H27 and volume in 2H27; Seoul Economic Daily reports a March start.[^S346][^S348] Hankyung reported that NVIDIA qualification of the 12-high part finished in late September, which Samsung would not confirm.[^S348] The commercial question is whether customers still want the 12-high version in volume when several are evaluating 8-high.

Industry estimates cited in the Korean press have Samsung's HBM wafer input rising from about 180,000 per month in 2026 to about 250,000 in 2027, with HBM4-family parts going from about 40% to 80% of its HBM shipments.[^S365] Another estimate puts HBM DRAM capacity near 200,000 wafers per month in 4Q26, rising to 300,000 in 2028.[^S348] The two differ in definition and neither is a company figure.

### Pyeongtaek P4 And P5

P4 supplies the near-term increase. Samsung opened the third cleanroom there in October 2026 to add DRAM capacity for HBM.[^S348] P5 is the next step: its first cleanroom is under construction, with operation expected in the first half of 2028.[^S348] That is consistent with March 2026 reporting that placed P5 online by 2028.[^S067] Samsung also reportedly plans to dedicate part of P5 to base-die manufacturing, which was not in the original plan.[^S365]

Hybrid bonding is being installed ahead of need. Samsung is preparing a line of about 50 die-to-wafer bonders at Pyeongtaek with Besi as preferred supplier, though the order was not final in July and large-scale production is expected in 2029 or 2030.[^S364]

### Foundry, Taylor And The Base-Die Constraint

Samsung's structural argument is that one company can make DRAM dies, base dies and packages. HBM4 supported it: 4nm base-die sales were one driver of foundry revenue growth in 3Q26.[^S346] The same success has created a shortage. Memory-division demand is projected to double to about 30,000 4nm-equivalent wafers per month in 2027, and Samsung is considering capacity at Giheung, P5 and Taylor's second fab.[^S365]

Taylor should not be counted as near-term HBM capacity. The first fab has begun cleanroom operation, tool installation and wafer input for line setup, and is due to start operating in 2027.[^S346][^S270] That is later than the end-2026 target reiterated in April.[^S070] The second fab is tentatively linked to HBM5 base dies, which places it near the end of the decade.[^S365]

Custom HBM tests how far integration extends. Samsung plans custom samples in 2027 and is reported to be developing one for Meta on a 2nm base die.[^S152][^S365] For NVIDIA's NVHBM, however, it has reportedly been asked to use TSMC's 3nm process, with its own 2nm as a fallback.[^S365]

## Micron: Full 2027 Book, Broad Construction Program

Micron's HBM share has held near 21% in 2026 while the market expanded.[^S277] It expects industry HBM revenue to triple in 2027 to nearly $200 billion and is sold out for the year.[^S271] TrendForce places its price quotes at the higher end of the market range.[^S295]

### Product Position

Micron's volume HBM4 is a 36 GB 12-high part at more than 2.8 TB/s, built on 1-beta DRAM and designed for Vera Rubin, with 48 GB 16-high samples also shipped.[^S159][^S158] HBM4 should pass HBM3E in Micron's bits in early 2027.[^S271] HBM4E is sampling to multiple customers with 1-gamma, 32 Gb dies and an outside foundry base die, at up to 16 Gb/s.[^S271]

Custom work is the notable change since mid-2026. Micron is developing NVHBM with NVIDIA and has signed a first custom HBM5 program with another large customer.[^S271] These programs take several years of joint engineering, and they give a third-ranked supplier an entry point that depends less on past share.

### Asia: Tongluo, Singapore And Hiroshima

Asia delivers first. Micron closed the $1.8 billion Tongluo purchase in March 2026 and expects meaningful product shipments in mid-2027, earlier than the second-half 2027 date given at signing.[^S272][^S073] The site came with a 300,000-square-foot cleanroom and no production tools.[^S076]

The Singapore HBM packaging plant is the direct near-term HBM lever, with initial output in early 2027 and cleanroom preparation ahead of plan in September.[^S368] The separate Singapore NAND fab starts output in the second half of 2028 and should not be counted toward HBM.[^S368]

Hiroshima has moved from plan to construction. Micron broke ground on the DRAM expansion in the summer of 2026 and expects initial output in late 2028.[^S368] Earlier reporting valued the project at $9.6 billion.[^S067] It serves HBM4E and HBM5 rather than 2027 demand.

### United States: Idaho And New York

Idaho is the first U.S. wafer increment. Tools began moving into ID1 in the quarter to December 3, 2026, with first wafers in mid-2027.[^S271] ID2 deserves closer reading: in September Micron guided to wafer output in late 2028, and in December it guided to cleanroom readiness in late 2028.[^S368][^S271] Cleanroom readiness normally precedes output by several quarters, so the later wording implies ID2 supply in 2029.

The New York plan now has two sites. Clay, the wafer fab, targets first wafers in 2030.[^S271] Marcy is the new advanced-packaging site: a $25 billion investment that will support HBM, vHBM and edge inference memory from about 2031, with development in a leased Wolfspeed cleanroom from 2028.[^S271] This settles the location of the U.S. packaging commitment, which 2025 reporting had associated with Idaho.[^S072]

The geographic spread helps customers that want supply resilience and U.S. content. It also means more than half a dozen simultaneous projects while equipment lead times lengthen, which Micron itself flags.[^S271] Capital spending was guided to about $24 billion for the first half of fiscal 2027.[^S272]

## Contracts And Capital Discipline

The financing of this build-out differs from past DRAM cycles because customers carry part of the risk. SK hynix's agreements typically run five years, move price inside an agreed band and include safeguards such as deposits.[^S269][^S345] Micron's agreements are take-or-pay with $41 billion of customer financial commitments.[^S300] Samsung's HBM volume for 2027 is sold at agreed prices.[^S346]

Those terms change how capacity announcements should be read. SK hynix expects 2027 capital spending to rise significantly to equip Yongin and extend 1c DRAM, while committing about KRW 100 trillion to shareholder returns for 2026.[^S345][^S269] A supplier that can do both is funding expansion from contracted cash flow. The test comes in 2028 and beyond, when volumes outside the agreements meet new wafer capacity. SK hynix intends to keep agreement coverage near half of capacity, which leaves the other half exposed to market prices.[^S345]

HBM margins also need context. HBM earned less than conventional DRAM in 2026: one brokerage estimate puts it at 8.4% of SK hynix's operating profit and another at 7% of Samsung's.[^S360] The same estimates have SK hynix's HBM profit more than tripling in 2027 to 16.4% of the total.[^S360] Supplier share gains in 2027 therefore carry more earnings weight than they did in 2026.

## 2027 Outlook

Demand and price assumptions for 2027 are unusually consistent with each other. TrendForce expects HBM bit shipments to grow 50–60% and blended price to rise 121%.[^S349][^S297] Multiplied together they imply revenue growth of about 3.3 to 3.5 times, close to Micron's expectation that the market triples.[^S271] Because volumes and prices are largely contracted, the uncertainty in 2027 lies in execution and mix more than in demand.

| Supplier | What must go right in 2027 | What would change the forecast |
|---|---|---|
| SK hynix | P&T6 ramps in 1H27; HBM4 yield holds; HBM4E converts to volume in 2H27. | Better pricing on non-NVIDIA volume would lift revenue share; a delay in Rubin Ultra would hurt most here. |
| Samsung | HBM4E mass production by mid-year; base-die supply doubles; HBM3E continues for Google. | A base-die shortfall caps cubes even if DRAM is available. |
| Micron | Singapore output early in the year; HBM4 crossover; HBM4E volume late in the year. | Faster Singapore ramp raises supply; any foundry delay on base dies slows HBM4E. |

Stack height is the main mix variable. If more customers settle on 8-high, each supplier ships more cubes for the same DRAM output and needs more base dies, bonding passes and test time. SK hynix says it has planned for that load.[^S345] Samsung is the most exposed on base dies, because its shortage was forecast before any broad move to 8-high.[^S365] Micron's reliance on an outside foundry from HBM4E means its exposure is to a supplier's allocation.[^S353] TrendForce expects 8-high to sell at a 10–20% per-gigabit premium over 12-high in 2027, which offsets part of the added cost.[^S297]

Risks sit outside the HBM contracts. TrendForce cut its 2027 AI server shipment forecast to 28–29% growth.[^S296] It also expects conventional DRAM contract prices to flatten in 2H27 and fall from 1Q28, with a bear case from 4Q27.[^S294] That matters for HBM because 2028 terms will be negotiated during 2027. Customer mix is changing too: Omdia estimates NVIDIA's share of HBM demand falling from 71% in 2025 to 57% in 2026 and 43% in 2027, as Google, AMD and other buyers grow.[^S362] Broader demand reduces dependence on one platform and multiplies the number of qualifications each supplier must pass.

## Comparative Read-Through

Timing remains the investable point. Announced capacity between now and the end of 2027 is mostly conversion, tool fill and packaging. Large new wafer volume arrives in 2028 and 2029, when TrendForce's base case has conventional prices falling.[^S294] SK hynix and Samsung have both said they will finish cleanrooms early and fit tools to demand.[^S345][^S346] That approach lowers the risk of overbuilding, and it also means supply can respond faster in the next cycle than it did in this one.

HBM capex continues to tighten conventional DRAM. April 2026 reporting already described suppliers moving capacity and engineering toward AI memory at the expense of other products.[^S077] Higher trade ratios extend the effect, and Micron expects HBM growth to hold back DRAM bit supply in both 2027 and 2028.[^S271]

Infrastructure is the slower constraint. Micron's Singapore NAND project alone could need 400 to 500 power transformers against 100 to 150 for a typical fab.[^S078] Power, water, skilled trades and tool-installation crews can delay fabs whose equipment is already ordered.

## Watch Items

**SK hynix**
- First Yongin cleanroom in February 2027 and the pace of tool move-in after it.
- P&T6 output in 1H27 and the P&T7 completion sequence.
- Commercial HBM4E shipments and the 8-high versus 12-high mix.
- Pricing on non-NVIDIA HBM4, which determines whether revenue share falls as far as TrendForce expects.

**Samsung**
- HBM4E mass production against the reported March 2027 date and the official 1H27 window.
- Base-die capacity additions at Giheung and P5.
- A named custom-HBM customer and the foundry used for it.
- P5 cleanroom readiness in 1H28 and whether the hybrid-bonder order is finalized.

**Micron**
- First output from the Singapore HBM plant in early 2027.
- ID1 first wafers in mid-2027 and any further change in ID2 wording.
- NVHBM milestones and the identity of the custom HBM5 customer.
- Tongluo qualification for customer shipments.

**Policy**
- Export-control legislation passed by Congress in December 2026 includes thermocompression bonders, TSV tools and hybrid bonders in its equipment scope. It had not been confirmed as law at the evidence cut-off.[^S289][^S290] The HBM lines described here are in Korea, Taiwan, Japan, Singapore and the United States, so the direct effect falls on Chinese HBM entrants and on tool vendors.
- The 2026 annual U.S. licenses covering tool shipments to Samsung's and SK hynix's China fabs were granted for one year; disruption there would tighten conventional DRAM and NAND and compete for the same engineering resources.[^S265]

## Sources

[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S065]: SK hynix announces nearly $13 billion AI packaging facility, PC Gamer, published 2026-01-13, https://www.pcgamer.com/hardware/memory/in-a-bid-to-meet-the-memory-supply-crisis-head-on-sk-hynix-announces-it-will-invest-nearly-usd13-billion-into-fresh-ai-packaging-facility/
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S067]: SK Group chairman says memory chip shortage will last until 2030, Tom's Hardware, published 2026-03-18, https://www.tomshardware.com/pc-components/dram/sk-group-chairman-says-memory-chip-shortage-will-last-until-2030
[^S068]: SK hynix accelerates 2027 fab plans and starts M15X wafer production, PC Gamer, published 2026-01/02, exact day not captured in accessed search result, https://www.pcgamer.com/hardware/memory/to-meet-tremendous-and-humongous-demand-from-ai-customers-sk-hynix-accelerates-2027-fab-plans-by-three-months-with-an-even-fresher-fab-beginning-wafer-production-next-month/
[^S070]: Samsung inches closer to opening $17B Taylor, Texas chip factory, MySA, published 2026-04-30, https://www.mysanantonio.com/business/article/samsung-chip-factory-taylor-texas-22232085.php
[^S072]: Micron says New York fabs remain on revised timeline and accelerates Idaho, Tom's Hardware, published 2025-11-11, https://www.tomshardware.com/pc-components/dram/microns-new-york-chipmaking-fabs-by-five-years-but-accelerates-second-fab-in-idaho-and-reallocates-chips-act-funding
[^S073]: Micron to buy Taiwanese chip fab for $1.8 billion, Investor's Business Daily, published 2026-01-20, https://www.investors.com/news/technology/micron-to-buy-taiwanese-chip-fab-1-8-billion-ai-demand-dram/
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S078]: Micron's $24 billion Singapore fab could need 500 transformers, Tom's Hardware, published 2026-03-25, https://www.tomshardware.com/pc-components/dram/microns-24-billion-singapore-fab-could-need-500-transformers
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S348]: Samsung reportedly fast-tracks 48GB HBM4E to March 2027, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/samsung-reportedly-fast-tracks-48gb-hbm4e-to-march-2027-second-straight-head-start-over-sk-hynix-despite-nvidias-reported-rubin-ultra-cuts
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S350]: 'Made in USA' HBM: SK hynix to Start Output in 2029, Seoul Economic Daily, published 2026-08-28, https://en.sedaily.com/international/2026/08/28/made-in-usa-hbm-sk-hynix-to-start-output-in-2029
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S355]: SK hynix Reportedly Plans New HBM4 Equipment Orders, with P&T6 in Focus Despite NVIDIA Uncertainty, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-sk-hynix-reportedly-plans-new-hbm4-equipment-orders-with-pt6-in-focus-despite-nvidia-uncertainty/
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S361]: SK hynix to Invest 54.3 Trillion Won in New Semiconductor Fabs, The Elec, published 2026-08-10, https://www.thelec.net/news/articleView.html?idxno=12918
[^S362]: Nvidia's Grip on AI Memory Is Set to Slip From 71% to 43% (Omdia data), 24/7 Wall St. via Yahoo Finance, published 2026-12-28, https://finance.yahoo.com/technology/ai/articles/nvidia-grip-ai-memory-set-130304358.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
