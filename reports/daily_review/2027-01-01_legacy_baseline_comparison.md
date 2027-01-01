# Legacy Candidates vs Simple Selectors

Cost 0.3% round trip for every selector. Same dates, same candidate pool. Differences use a 5-date block bootstrap. Research comparison only.

## t1_top10 (dates 72, skipped 0, mean pool 916.3333333333334)

| Selector | Mean daily net return | Mean daily success rate |
|---|---:|---:|
| model | -0.5609% | 40.28% |
| random | -0.3886% | 40.05% |
| momentum | -0.9028% | 40.00% |
| low_vol | -0.4954% | 25.97% |
| pool | -0.3891% | 39.93% |

| Model minus | Mean | Lower 95 | Upper 95 |
|---|---:|---:|---:|
| random | -0.1724% | -0.4702% | 0.1283% |
| momentum | 0.3419% | -0.2191% | 0.9916% |
| low_vol | -0.0656% | -0.3686% | 0.2409% |
| pool | -0.1718% | -0.4672% | 0.1217% |

## t1_top20 (dates 72, skipped 0, mean pool 916.3333333333334)

| Selector | Mean daily net return | Mean daily success rate |
|---|---:|---:|
| model | -0.4027% | 41.39% |
| random | -0.3839% | 40.03% |
| momentum | -1.0494% | 37.99% |
| low_vol | -0.4897% | 28.26% |
| pool | -0.3891% | 39.93% |

| Model minus | Mean | Lower 95 | Upper 95 |
|---|---:|---:|---:|
| random | -0.0189% | -0.2899% | 0.2183% |
| momentum | 0.6466% | 0.1890% | 1.1295% |
| low_vol | 0.0870% | -0.1095% | 0.2713% |
| pool | -0.0136% | -0.2847% | 0.2225% |

## t5_top10 (dates 69, skipped 0, mean pool 898.9420289855072)

| Selector | Mean daily net return | Mean daily success rate |
|---|---:|---:|
| model | -1.0337% | 39.71% |
| random | -0.6560% | 39.65% |
| momentum | -1.8428% | 38.84% |
| low_vol | -0.9387% | 31.01% |
| pool | -0.6876% | 39.59% |

| Model minus | Mean | Lower 95 | Upper 95 |
|---|---:|---:|---:|
| random | -0.3778% | -1.5147% | 0.6727% |
| momentum | 0.8091% | -1.2327% | 2.7084% |
| low_vol | -0.0950% | -1.2981% | 1.1300% |
| pool | -0.3461% | -1.4522% | 0.6818% |

## t5_top20 (dates 69, skipped 0, mean pool 898.9420289855072)

| Selector | Mean daily net return | Mean daily success rate |
|---|---:|---:|
| model | -0.6790% | 39.86% |
| random | -0.6337% | 39.59% |
| momentum | -2.3702% | 37.10% |
| low_vol | -0.7698% | 34.06% |
| pool | -0.6876% | 39.59% |

| Model minus | Mean | Lower 95 | Upper 95 |
|---|---:|---:|---:|
| random | -0.0452% | -1.1856% | 0.9290% |
| momentum | 1.6912% | 0.1140% | 3.2273% |
| low_vol | 0.0908% | -0.9396% | 1.1581% |
| pool | 0.0087% | -1.1048% | 0.9641% |
