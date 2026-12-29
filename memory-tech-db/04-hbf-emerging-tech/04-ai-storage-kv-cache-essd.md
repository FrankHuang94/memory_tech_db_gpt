# AI Storage Tier: KV-Cache Offload, Context Memory Storage, And Enterprise SSDs

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Enterprise SSDs have become the largest part of the NAND business. The top five brands sold $55.7 billion in 3Q26, up 48% in one quarter, which puts the category at about 60% of industry NAND revenue.[^S417][^S276]
- KV-cache offload is the new demand driver. NVIDIA now calls its platform CMX (formerly ICMS), and its reference pod supports up to 16TB of flash context per GPU, about 56 times the 288GB of HBM4 on a Rubin accelerator.[^S413][^S415][^S297]
- The price cycle has turned. TrendForce expects NAND contract prices to fall 0–5% in 1Q27 and all categories to decline from 2Q27, because Chinese cloud companies cut 2027 enterprise SSD orders by more than U.S. companies added.[^S419]
- Suppliers disagree with that view. Micron expects NAND in 2027–28 to stay as tight as in 2026, and Kioxia says its 2027 capacity is sold out.[^S271][^S286]
- The 100-million-IOPS drive needs PCIe 7.0 and a way around a 140–180W power estimate. The best public PCIe 6.0 proof of concept stands at 27 million.[^S416]
- QLC drives beat hard disks on rack density and power, not on price. Nearline hard drives are largely sold under long-term agreements, so shortage pushes some demand to QLC regardless.[^S418][^S421]

AI storage used to mean feeding training data to GPUs. Inference has added a second job: holding the working memory of the model between turns, sessions and agents. That job sits between DRAM and conventional storage, and it is being filled in 2026 mostly by ordinary enterprise SSDs arranged in new ways. This file covers that tier. Stacked NAND beside the processor is a separate and later product, described in [01-hbf-overview.md](01-hbf-overview.md).

## Why Inference Needs A Storage Tier

A language model stores a key and a value vector for every token it has read. This KV cache lets the model generate the next token without recomputing the whole conversation. Its size depends on the attention design. A model that keeps 69 KiB per token needs about 71GB for a one-million-token context, and one that keeps 128 KiB needs about 131GB.[^S406] A few such sessions fill the HBM of any accelerator.

Operators then have four choices: limit context, recompute the cache when the user returns, buy more HBM, or move the cache to a cheaper tier and bring it back. Agentic workloads push hard toward the last. An agent pauses while it calls tools, runs for many steps and often shares a long system prompt with thousands of other sessions, so the same cache is worth keeping.

Supplier forecasts put large numbers on this. Sandisk expects KV cache to be about one-third of AI data-center flash by the end of the decade, and estimates enterprise data-center flash demand of 1.2 zettabytes in 2030.[^S402][^S427] TechInsights data shown by Kioxia has total flash demand growing from 997 exabytes in 2025 to 1,807 in 2028, with data centers rising from 295 to 909 and inference growing 86% a year.[^S422] These are estimates from interested parties, made before the late-2026 price turn.

## KV-Cache Offload Economics

The case for flash rests on the price of alternatives. The table uses TrendForce prices and a 71GB context.

| Where the context sits | Media price basis | Cost to hold 71GB |
|---|---|---:|
| HBM4, 2026 | $2.05 per Gb, or $16.4 per GB.[^S297] | about $1,160 |
| HBM4, 2027 forecast | $3.00–5.50 per Gb, or $24–44 per GB.[^S297] | about $1,700–3,100 |
| TLC NAND, raw wafer spot | $9.236 per 512Gb, or $0.14 per GB.[^S292] | about $10 |

The flash figure is raw die at a depressed spot price. A finished enterprise drive adds a controller, DRAM, over-provisioning, assembly and margin, and contract prices differ from spot. Even at several times the raw cost, flash remains more than an order of magnitude cheaper than HBM.

Price is only the first test. Offload pays when three further conditions hold. The cache must be reused, or the write was wasted. Reading it back must take less time and energy than recomputing it. And the flash must survive the writes.

The third condition is harder than vendor material suggests. Across four production traces, one independent study found that writes to the flash tier outnumbered reads on every trace, because the hot, reused cache stays in DRAM or HBM and the cold remainder flows down.[^S407] That favors TLC over QLC for KV cache. It is also consistent with Sandisk's report of early customer discussions about SLC flash, where the motive is endurance and not speed.[^S402] It also gives software a large role: a policy that skips caches unlikely to be reused saves both wear and bandwidth.

Published gains come mostly from sellers. NVIDIA claims up to 5x the tokens per second and 5x the power efficiency of traditional storage for its context tier.[^S413] Sandisk cites about 3x the token throughput with 75% less energy for a system using SSDs, against one using volatile memory alone.[^S402] Neither has been independently reproduced in the sources used here.

## NVIDIA's Context Memory Platform

The name changed in 2026, and older material can confuse. NVIDIA previewed the Inference Context Memory Storage platform (ICMS, or ICMSP) at CES in January 2026.[^S415] In March it renamed the product **CMX**, for context memory storage. CMX is the first rack-scale implementation of **STX**, a reference architecture for AI storage built on a storage version of the BlueField-4 processor.[^S413][^S414] NVIDIA does not sell a finished appliance. Partners build it.

```mermaid
flowchart TB
    G1["G1: GPU HBM<br/>active KV cache"] --> G2["G2: host DRAM<br/>staging and buffering"]
    G2 --> G3["G3: local SSD<br/>warm KV, one node only"]
    G3 --> G35["G3.5: CMX<br/>Ethernet-attached flash shared by the pod"]
    G35 --> G4["G4: shared object and file storage<br/>durable, millisecond latency"]
    BF["BlueField-4 STX<br/>NVMe, encryption, KV I/O"] --- G35
    DY["Dynamo + NIXL + DOCA Memos<br/>placement and prestaging"] -. "controls" .-> G2
    DY -. "controls" .-> G35
```

The platform adds a tier called G3.5 between local SSDs and shared storage. It is Ethernet-attached flash shared by a whole pod and used only for KV cache. Because the cache can be recomputed, the tier does without the snapshots, replication and similar services of enterprise storage.[^S415] NVIDIA's Dynamo and NIXL software moves blocks back to host or GPU memory before decode needs them.[^S413]

The sizing matters for NAND demand. NVIDIA told Blocks & Files that each BlueField-4 fronts 150TB, that a storage rack holds 64 of them for 9.6PB, and that a pod of 1,152 Rubin GPUs can be given up to 16TB per GPU, or 18.4PB.[^S415] At the full 16TB, one million GPUs would need 16 exabytes. That is a little over 1% of 2026 flash demand on the TechInsights trend shown by Kioxia.[^S422] CMX is thus a meaningful addition to NAND demand but not, on its own, a reason for a shortage. The wider effect comes from local SSDs, vector stores and generated data around it.

Early adopters named by NVIDIA include CoreWeave, Crusoe, Lambda, Mistral AI, Nebius, Oracle and Vultr, and storage partners include Dell, DDN, HPE, IBM, NetApp, VAST Data and WEKA. Platforms were due from partners in the second half of 2026.[^S414] Volume deployments had not been confirmed in the sources used here by late December. CMX is also not the only route. Software such as Mooncake-style KV pools runs on standard servers and SSDs.[^S407]

## Enterprise SSD Classes

"AI SSD" now covers at least four different products.

| Class | Examples | Verified position, December 2026 | Best use |
|---|---|---|---|
| PCIe 6.0 TLC | Micron 9650, Samsung PM1763, Kioxia CM10 | Micron in mass production since February at about 28 GB/s and 5.5 million 4K read IOPS; Samsung since July with writes up to 21.9 GB/s; Kioxia sampling.[^S416] | KV cache, checkpoints, GPU-local storage |
| High-capacity QLC | Micron 6600 ION, Kioxia LC9, Samsung BM1773, Sandisk 256TB, SK hynix PS1101 | Micron 245TB shipping since May; Kioxia 245.76TB in mass production; others announced or without dates.[^S416][^S422] | Data lakes, vector stores, object storage |
| High-IOPS SLC-type | Kioxia GP1 / GP2, SK hynix AIN P, Micron high-IOPS class | GP1 shown at 10 million 512-byte IOPS; GP2 rated above 18 million with samples by end-2027; SK hynix proof of concept at 27 million.[^S416] | GPU-initiated small reads, vector search |
| CXL flash module | Kioxia XL1 with XL-FLASH | Under evaluation with hyperscalers.[^S412] | Memory expansion where latency is tolerable |

PCIe 6.0 drives are the volume story for 2026–27 because they fit existing servers and suit the bandwidth-heavy, write-heavy pattern of KV cache. Kioxia assigns TLC to context memory, SLC-type XL-FLASH to GPU memory extension and vector search, and QLC to the storage of generated data.[^S422]

QLC drives have clear limits. StorageReview measured Micron's 245TB drive near the top of its class on reads, but it is rated at 3.0 GB/s sequential write, 42,000 random-write IOPS and 0.075 drive writes per day at 4K. Checkpoint times worsened once the drive was no longer fresh.[^S418] Rebuild risk grows as well, since a drive twice as large takes twice as long to rebuild at the same speed.[^S416]

### Storage-Next And The 100-Million-IOPS Target

NVIDIA's Storage-Next initiative asks SSD makers for drives that GPUs can read directly in 512-byte pieces, without the CPU in the path. A GPU runs thousands of threads and can issue far more small requests than a server CPU, so IOPS become the limit instead of bandwidth. In November 2026 Kioxia and NVIDIA showed a proof of concept with 144 drives and about 1.1PB of flash in a GB200 NVL72 rack, read in 512-byte units through NVIDIA's SCADA software.[^S416]

The stated goal is 100 million IOPS per drive. At 512 bytes that is about 51 GB/s, beyond the roughly 31 GB/s of a PCIe 6.0 x4 link, so the target depends on PCIe 7.0. Phison's chief technology officer estimated that eight times the IOPS on existing NAND would draw 140–180W, which he called too much.[^S416] Reported dates have softened. In 2025 the target year was 2027; Kioxia's November 2026 statement gives no year, and its nearest dated product is an 18-million-IOPS drive sampling by the end of 2027. SK hynix's end-2027 goal dates from October 2025.[^S416]

### The Return Of Storage-Class Memory

Fast, low-density NAND is drawing interest again now that DRAM is scarce. Three signals point the same way. Kioxia is developing XL-FLASH products in both SSD and CXL forms.[^S422][^S412] Sandisk says customers are asking where NAND can replace DRAM, with SLC considered for its endurance, though no sales have resulted yet.[^S402] Micron describes a high-IOPS class of 25 to 100 million IOPS without a date.[^S416] The economic logic holds while DRAM is scarce. SLC stores a quarter of the bits per cell of QLC, so a DRAM price fall in 2028, which TrendForce regards as its base case, would test the category.[^S294]

## Controllers

NAND makers use in-house controllers for many flagship drives. The merchant market is open where cloud companies design their own SSDs or where NAND comes from several sources. Tom's Hardware counted four merchant suppliers with PCIe 6.0 enterprise SSD controllers in December 2026.[^S416]

| Supplier | PCIe 6.0 part | Status and vendor claims |
|---|---|---|
| FADU | Sierra FC6161 | Delivery scheduled for 2H 2026; up to 28.5 GB/s and 6.9 million IOPS |
| Marvell | Bravera SC6 | Due to begin sampling in 4Q26; no performance figures published |
| Phison | X3 | Samples expected by end-2026; shown only in its own Pascari reference designs |
| Silicon Motion | SM8466 | Taped out, sampling imminent; drives expected in late 2027 or early 2028 |

Microchip, long a supplier of enterprise SSD controllers, is not among the four.[^S416] The controller roadmap is also moving toward more work inside the drive: SK hynix is adding small custom cores to handle routine tasks, and Phison has shown a drive with a neural processor and 64GB of memory.[^S416] For Chinese drives, Counterpoint names Phison, DapuStor, Silicon Motion, DERA and T-Head as YMTC's likely controller partners.[^S288]

## Nearline HDD Versus QLC

The claim that QLC will replace nearline hard drives needs three separate tests.

**Density and power favor QLC.** Micron's comparison puts 720 drives of 245.76TB at 176.9PB per rack, against 31.7PB for the same number of 44TB hard drives, and 8.2TB per watt against about 4.4TB.[^S418]

**Purchase price favors HDD.** WD sold 248 exabytes for $4.4 billion in the September quarter, or about $18 per terabyte across its whole mix.[^S420] Raw TLC die at December spot prices works out at about $144 per terabyte.[^S292] QLC is cheaper than TLC per bit, but the gap is still several-fold before the controller and assembly are added.

**Availability is mixed.** Seagate says the vast majority of its nearline supply is allocated under long-term agreements through calendar 2028.[^S421] WD reports demand visibility from its top seven customers to 2030–31 and a 28% rise in price per terabyte over the year.[^S420] A cloud company short of hard drives may take QLC at a premium because the alternative is not storing the data.

The conclusion is that substitution is real but driven by power, floor space and shortage. It should speed up if NAND contract prices fall through 2027 while HDD prices rise. It would slow if HAMR drives ramp on schedule, since WD expects volume shipments in the first half of 2027.[^S420]

## Suppliers, Share And Mix

```mermaid
pie showData
    title Enterprise SSD revenue, top five brands, 3Q26 (US$ billion)
    "Samsung" : 19.2
    "SK hynix + Solidigm" : 13.5
    "Micron" : 11.6
    "Kioxia" : 6.6
    "Sandisk" : 4.8
```

| Supplier | 3Q26 eSSD share and growth | Data-center mix of NAND business | Position |
|---|---|---|---|
| Samsung | Nearly 32%; +34% QoQ.[^S417] | Expects eSSDs above 60% of 2026 NAND revenue.[^S404] | PCIe 6.0 in volume; QLC SSD shipments planned to more than double in 2H26.[^S404] |
| SK hynix + Solidigm | 22.4%; +56% QoQ.[^S417] | SSDs about 70% of NAND revenue in 2Q26.[^S404] | Solidigm leads in very large QLC; 375-layer eSSDs due early 2027.[^S417][^S284] |
| Micron | 19.3%; +66% QoQ.[^S417] | Data-center SSDs above 75% of NAND revenue, nearly $13 billion in the November quarter.[^S271] | First with PCIe 6.0; left the Chinese server market early.[^S416][^S417] |
| Kioxia | 11%; +42% QoQ.[^S417] | Data center and enterprise in the mid-60% range of SSD and storage revenue.[^S286] | Range runs from XL-FLASH to 245TB QLC.[^S416] |
| Sandisk | 8%; +61% QoQ.[^S417] | Datacenter $4.8 billion of $11.0 billion revenue.[^S402] | QLC now ramping; half of FY2027 bits under contract.[^S427] |
| YMTC | Not in the top five | Server revenue near zero in 2024, projected near 39% by 2028.[^S288] | Third in bit shipments, fifth in revenue at 13%; on the U.S. Entity List.[^S302][^S287] |

Dividing Samsung's 3Q26 NAND revenue by its share gives an industry total of about $100 billion, and the five brands' eSSD shares imply an eSSD market of about $60 billion.[^S276][^S417] That is the basis for the 60% figure above.

Mix has mattered more than output. Micron holds a smaller share of total NAND than of enterprise SSDs, and YMTC the reverse. YMTC's bit shipments grew 49.8% from a year earlier, against 1.5% for Samsung.[^S302] If YMTC qualifies at Chinese cloud companies just as those companies cut orders, foreign suppliers lose that market twice.

## The 2027 Price Reversal

TrendForce changed its view on 19 November 2026. It cut its 4Q26 contract forecast to a rise of 8–13%, projected a fall of 0–5% in 1Q27, and expects every category to decline from 2Q27 with larger drops as the year goes on. It sees 2027 bit supply growing 25–30%, faster than demand, and NAND capital spending rising 26.7% to $29.9 billion.[^S419] Spot prices moved first: the 512Gb TLC wafer fell from a high of $22 to $9.236 by 21 December, with early signs of a floor.[^S292]

The trigger is Chinese cloud demand. TrendForce cites GPU shortages, high inventories and competition over token prices, and says the cut in orders exceeds the increase from U.S. companies.[^S419] It also points to U.S. limits on data-center construction in Southeast Asia and on leasing computing power.[^S417] A BIS interim rule on remote access was issued in November, and Congress has since passed a broader export-control bill.[^S289] Fewer available GPUs mean fewer SSDs to serve them.

Suppliers accept part of this. Micron said export licensing, data-center regulation and weak consumer markets have a more pronounced effect on near-term NAND demand than on DRAM, but it left its data-center NAND projection about unchanged through 2028.[^S271] Sandisk expects data-center bit demand to grow about 40% in 2027 and to exceed 55% of the market.[^S402] Kioxia expects market bit growth in the low 20% range.[^S286] Set against 25–30% supply growth, even the supplier forecasts imply a looser market unless supply undershoots.

Contracts change who bears the risk. Sandisk has agreements with eight customers for about half of FY2027 bits and two-thirds of FY2028 bits, with minimum financial guarantees.[^S427] Kioxia says multi-year agreements cover well over half of its 2028 shipments.[^S286] These protect volume and part of price. Uncontracted output, module makers and consumer drives will take the first losses, and contract renewals in 2028–29 will show whether customers still value assured supply.

## Watchlist

- **4Q26 and 1Q27 eSSD revenue.** TrendForce expects a marked slowdown in 4Q26 after the 48% jump.[^S417]
- **Contract prices for TLC and QLC eSSDs** reported separately from consumer NAND. A split between the two would support the supplier view.
- **CMX shipments.** A named cloud company reporting deployed petabytes and measured reuse rates.
- **Chinese inventory.** TrendForce names destocking at Chinese cloud companies and rules on overseas GPU access as the main swing factors.[^S419]
- **YMTC qualification** at Chinese hyperscalers, and the ramp of its third fab.
- **PCIe 7.0 and high-IOPS samples.** First dated product at or above 25 million IOPS, with power stated.
- **512TB drives.** Samsung and Sandisk were both reported in 2025 to be planning them for 2027, with no newer dates.[^S416]
- **HDD price per terabyte and HAMR volume,** which set the ceiling for QLC substitution.
- **Contract behavior.** Any customer renegotiating, deferring or paying to exit a long-term NAND agreement.

## Bottom Line

The AI storage tier is real, shipping and already the majority of NAND revenue. Its growth no longer guarantees price strength, because supply is responding and one of the two main buying regions has pulled back. For 2027 the better question is which suppliers have the enterprise mix, controller depth and contracts to hold margins while the average NAND price falls. Micron, Samsung and Solidigm lead on current product and mix. Sandisk and Kioxia have disclosed contract cover reaching deep into 2028. YMTC is the main uncertainty on supply.

Supplier detail for the Kioxia and Sandisk partnership is in [04-kioxia-sandisk-wd-profile.md](../06-competitive-landscape/04-kioxia-sandisk-wd-profile.md), and tier-by-tier comparison is in [03-hbf-vs-hbm-vs-cxl.md](03-hbf-vs-hbm-vs-cxl.md).

## Sources

[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S404]: NAND's 2026 Playbook: Samsung, SK hynix Chase Upgrades and SSD Mix Over Volume, TrendForce News, published 2026-07-31, https://www.trendforce.com/news/2026/07/31/news-nands-2026-playbook-samsung-sk-hynix-chase-upgrades-and-ssd-mix-over-volume/
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S414]: NVIDIA Launches BlueField-4 STX Storage Architecture With Broad Industry Adoption, NVIDIA Newsroom, published 2026-03-16, https://nvidianews.nvidia.com/news/nvidia-launches-bluefield-4-stx-storage-architecture-with-broad-industry-adoption
[^S415]: Nvidia's basic context memory extension infrastructure, Blocks & Files, published 2026-01-12, https://www.blocksandfiles.com/2026/01/12/nvidias-basic-context-memory-extension-infrastructure/4090541
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S418]: Micron 6600 ION 245TB SSD Review: A Quarter Petabyte Per Drive Bay, StorageReview, published 2026-06-02, https://www.storagereview.com/review/micron-6600-ion-245tb-ssd-review-a-quarter-petabyte-per-drive-bay
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S420]: WDC (WDC) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-22, https://www.fool.com/earnings/call-transcripts/2026/10/22/wdc-wdc-q1-2027-earnings-call-transcript/
[^S421]: Seagate (STX) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/seagate-stx-q1-2027-earnings-call-transcript/
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
