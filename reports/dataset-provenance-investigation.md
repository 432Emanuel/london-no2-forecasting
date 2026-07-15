# Dataset Provenance Investigation

Access date for external sources: 2026-07-15

## 1. Executive Summary

Status: probable, not fully confirmed.

The strongest evidence points to the local CSV being a **derived subset built from London Air Quality Network data**, most likely obtained through the **LondonAir / ERG API** and then filtered locally to five selected stations.

Most likely source chain:

1. London Air Quality Network data published through LondonAir
2. API operated by the Environmental Research Group (ERG), now under Imperial College London
3. Local extraction of monitoring data for five stations
4. Local reshaping into a wide hourly table with one row per site-timestamp and pollutant columns such as `no2_level`, `pm10_level`, `pm25_level`, `o3_level`, `so2_level`, and `co_level`

The best-supported licence evidence found during this investigation is the **Open Government Licence**:

- LondonAir API page says users must agree to the Open Government Licence
- ERG API documentation states the API is subject to the Open Government Licence and provides attribution wording
- comparable borough-level LAQN datasets on data.gov.uk explicitly say they are downloaded from the London Air API and are licensed under the Open Government Licence

However, the exact acquisition script or exact original download URL for this specific local CSV was **not found** in the bootcamp project. Because of that gap, the safest repository approach remains:

- **Option 3: data should not be included, but documented download or rebuild instructions can be provided**

That is safer than publishing this exact local CSV unchanged, even though the underlying source data is very likely open-licensed.

## 2. Local Evidence Reviewed

Local files reviewed for provenance clues:

- `Data/london_air_quality_2010_2023_top5_sites.csv`
- `TIME_SERIES_PROJECT_AUDIT.md`
- `Notebooks/data_exploration.ipynb`
- `Notebooks/test/london_air_quality_sarimax_forecast.ipynb`
- `Notebooks/test/london_air_quality_prophet_forecast.ipynb`
- `Notebooks/test/london_air_quality_challenge.ipynb`
- `Notebooks/test/5_challenge_solution.ipynb`
- `Notebooks/test/4_moving_average_london_air.ipynb`
- `Notebooks/test/6_ARIMA_london_air_quality_tuned.ipynb`
- `Notebooks/1_understanding_time_series.ipynb`
- `Notebooks/10_prophet_parameters_and_cross_validation.ipynb`

Most relevant local findings:

- the CSV filename itself is `london_air_quality_2010_2023_top5_sites.csv`
- the canonical notebooks treat the file as already prepared source data and do not document where it came from
- `Notebooks/1_understanding_time_series.ipynb` includes a challenge instruction to “Download the London Air Quality CSV”, but no provider is named
- several teaching notebooks contain `LAQN` and `ERG` references in their saved JSON, indicating the course context was aware of London Air / ERG data sources
- no script, README, or notebook cell was found that reconstructs the CSV from an external endpoint
- no local licence text, attribution text, or source citation was found beside the generic notebook references above

Selection clues found locally:

- the five included stations are exactly the five stations present in the CSV
- row counts by site are:
  - `KC1` `Kensington and Chelsea - North Ken`: `121,807`
  - `MY1` `Westminster - Marylebone Road`: `121,115`
  - `EA6` `Ealing - Hanger Lane Gyratory`: `119,951`
  - `RI2` `Richmond Upon Thames - Barnes Wetlands`: `119,858`
  - `BL0` `Camden - Bloomsbury`: `117,954`

This supports the interpretation that “top5_sites” may mean the five sites with the largest retained row counts in the local extract, but no local evidence proves the exact selection rule.

## 3. CSV Schema and Characteristics

Exact column names:

- `datetime`
- `LocalAuthorityCode`
- `LocalAuthorityName`
- `SiteCode`
- `SiteName`
- `SiteType`
- `Latitude`
- `Longitude`
- `co_level`
- `no2_level`
- `o3_level`
- `pm10_level`
- `pm25_level`
- `so2_level`

Observed characteristics:

- exact row count: `600,685`
- timestamp format: `YYYY-MM-DD HH:MM:SS`
- local time span: `2010-01-01 00:00:00` to `2023-12-30 23:00:00`
- one row appears to represent one hourly timestamp for one site
- site metadata is repeated on each row
- pollutant values are stored in wide format across multiple pollutant columns

Station metadata in the local CSV:

| SiteCode | SiteName | SiteType | Latitude | Longitude | LocalAuthorityCode | LocalAuthorityName |
|---|---|---|---:|---:|---:|---|
| BL0 | Camden - Bloomsbury | Urban Background | 51.522287 | -0.125848 | 6 | Camden |
| EA6 | Ealing - Hanger Lane Gyratory | Roadside | 51.530850 | -0.292488 | 9 | Ealing |
| KC1 | Kensington and Chelsea - North Ken | Urban Background | 51.521047 | -0.213492 | 20 | Kensington and Chelsea |
| MY1 | Westminster - Marylebone Road | Kerbside | 51.522540 | -0.154590 | 33 | Westminster |
| RI2 | Richmond Upon Thames - Barnes Wetlands | Suburban | 51.476168 | -0.230427 | 27 | Richmond |

Missing-value pattern:

- `no2_level` has relatively high coverage compared with the other pollutants
- `co_level`, `pm25_level`, and `so2_level` are much sparser
- this matches the pattern of multi-species monitoring sites where different analysers were not available continuously at all sites

Schema resemblance:

- the table strongly resembles a local reshaping of LAQN monitoring data because it combines:
  - stable site codes
  - stable site names
  - local authority labels
  - site type labels
  - hourly measurements
  - multiple pollutant columns in a single wide row

This resemblance is strong evidence, but not proof by itself.

## 4. Candidate Data Sources

Candidate sources considered:

1. LondonAir / London Air Quality Network API
2. LondonAir manual data download pages
3. Borough open-data mirrors of LondonAir API output
4. DEFRA UK-AIR site pages
5. London Datastore
6. OpenAQ
7. Breathe London

## 5. Most Likely Source

Most likely source: **LondonAir / London Air Quality Network data provided by ERG through the LondonAir API**.

Most likely provider at the time of reuse:

- Environmental Research Group (ERG)
- currently presented under Imperial College London in the current LondonAir and ERG API documentation

Historical note:

- some older borough documents refer to ERG at King’s College London
- the current official LondonAir and API documentation now cite Imperial College London
- this appears to reflect institutional history rather than a data-content discrepancy

## 6. Evidence Supporting the Attribution

### Local evidence

- the project uses a file named `london_air_quality_2010_2023_top5_sites.csv`
- teaching notebooks in the same module contain `LAQN` / `ERG` references
- station codes such as `BL0`, `EA6`, `KC1`, `MY1`, and `RI2` match LondonAir / UK-AIR site identifiers
- pollutant coverage and site metadata structure look like LAQN monitoring data

### External primary evidence

1. **London Air Quality Network API**  
   Organisation: LondonAir / ERG / Imperial College London  
   URL: `https://www.londonair.org.uk/Londonair/API/`  
   Relevant point: LondonAir states that structured air-quality data are available through its API and that users should agree to the Open Government Licence.

2. **ERG API Documentation PDF**  
   Organisation: Environmental Research Group  
   URL: `https://api.erg.ic.ac.uk/AirQuality/Information/Documentation/pdf`  
   Relevant points:
   - the API provides London air-quality monitoring data
   - the API is subject to the Open Government Licence version 2 in that document
   - the “Data” endpoint can return time-series measurements in XML, JSON, or CSV
   - the data can be returned in **wide format**, where each datetime has one row and values appear across columns
   - monitoring feeds include `SiteCode`, `SiteName`, and `SiteType`

3. **data.gov.uk Camden LAQN dataset page**  
   Organisation: London Borough of Camden  
   URL: `https://www.data.gov.uk/dataset/d5d4b8b4-80dc-4ec2-9473-35bfa3818bb0/london-air-quality-network-camden`  
   Relevant point: the summary explicitly says the borough dataset is “downloaded via their API” and filtered to Camden sensors, with licence listed as Open Government Licence.

Together, these sources make the LondonAir/ERG API attribution highly plausible.

## 7. Alternative Sources Considered

### London Datastore

Not the best fit.

- search results showed general air-quality and emissions datasets
- no strong evidence was found that the local CSV came directly from a London Datastore bulk file
- the local schema matches monitoring data, not emissions inventory or modelled grid products

### DEFRA UK-AIR

Useful for station verification, but unlikely to be the direct source of the local CSV.

- UK-AIR exposes site-information pages and links back to LondonAir for local London monitoring data
- the local CSV looks more like operational network data than a direct UK-AIR export

### OpenAQ

Unlikely.

- no local evidence pointed to OpenAQ
- the site codes and local authority naming align more naturally with LondonAir / UK-AIR

### Breathe London

Unlikely.

- Breathe London is a different monitoring programme and sensor network
- the five stations in the CSV are longstanding LondonAir / UK-AIR sites

## 8. Monitoring-Site Verification

Authoritative site verification was found for all five stations.

### BL0 — Camden - Bloomsbury

Source:

- LondonAir site page  
  `https://londonair.org.uk/london/asp/publicdetails.asp?details=location&region=0&site=BL0`

Verified:

- site name: `Camden - Bloomsbury`
- coordinates: `51.522287`, `-0.125848`
- address: Russell Square Gardens, Bloomsbury

### EA6 — Ealing - Hanger Lane Gyratory

Source:

- UK-AIR site page  
  `https://uk-air.defra.gov.uk/networks/site-info?provider=london&uka_id=EA6`

Verified:

- site name: `Ealing - Hanger Lane Gyratory`
- code: `EA6`
- coordinates: `51.530850`, `-0.292488`
- environment type: `Urban Traffic`
- measured pollutants include hourly nitrogen dioxide and PM10

### KC1 — Kensington and Chelsea - North Ken

Source:

- UK-AIR site page  
  `https://uk-air.defra.gov.uk/networks/site-info?site_id=KC1`

Verified:

- site identity corresponds to North Kensington / North Ken
- code used externally: `KC1`
- coordinates: `51.521050`, `-0.213419`
- environment type: `Urban Background`
- the site is part of the London Air Quality Network
- the site is owned and funded by the London Borough of Kensington and Chelsea

### MY1 — Westminster - Marylebone Road

Source:

- UK-AIR site page  
  `https://uk-air.defra.gov.uk/networks/site-info?site_id=MY1`

Verified:

- site identity corresponds to Marylebone Road
- code used externally: `MY1`
- coordinates: `51.522530`, `-0.154611`
- environment type: `Urban Traffic`

### RI2 — Richmond Upon Thames - Barnes Wetlands

Sources:

- UK-AIR site page  
  `https://uk-air.defra.gov.uk/networks/site-info?provider=london&uka_id=RI2`
- LondonAir site page  
  `https://www.londonair.org.uk/london/asp/publicdetails.asp?MapType=Google&details=general&la_id=24&mapview=all&network=other&region=0&site=RI2`

Verified:

- site name: `Richmond Upon Thames - Barnes Wetlands`
- code: `RI2`
- coordinates: `51.476168`, `-0.230427`
- classification: suburban / suburban background
- monitoring dates on LondonAir: from `29 Mar 2001` to present

### Discrepancies

There are classification wording differences across sources:

- local CSV:
  - `EA6` = `Roadside`
  - `MY1` = `Kerbside`
  - `RI2` = `Suburban`
- external sources:
  - `EA6` and `MY1` appear as `Urban Traffic` on UK-AIR
  - `RI2` appears as `Suburban Background` on UK-AIR and `Suburban` on LondonAir

These differences are not evidence of different sites. They are best interpreted as different site-environment taxonomies across systems.

## 9. Pollutant Units

### Explicitly documented by the provider

LondonAir graph and data pages show these units:

- `Carbon Monoxide (CO)`: `mg/m3`
- `Nitrogen Dioxide (NO2)`: `ug/m3`
- `Ozone (O3)`: `ug/m3`
- `PM10`: `ug/m3`
- `PM2.5`: `ug/m3`
- `Sulphur Dioxide (SO2)`: `ug/m3`

Relevant source examples:

- LondonAir graph pages list pollutant names with units
- LondonAir statistics pages use `ug/m3` and `mg/m3` objective units consistent with those displays

### Inferred from conventions

- `co_level` values such as `0.2` are consistent with `mg/m3`
- `no2_level` values such as `54.8` are consistent with `ug/m3`

### Remaining uncertainty

- the local CSV does not itself embed unit metadata
- although the provider documentation is strong, this local CSV contains renamed columns like `no2_level` rather than original provider field names, so the units are verified by source-system convention rather than by local file metadata

## 10. Likely Data-Preparation History

Most likely history:

1. LondonAir monitoring data were queried for a set of sites and dates
2. site metadata such as code, name, type, latitude, longitude, and local authority were retained
3. multiple pollutants were reshaped into a wide hourly table
4. the result was stored locally as `london_air_quality_2010_2023_top5_sites.csv`

Why this is likely:

- ERG API documentation explicitly describes a **Data** endpoint that can return time-series measurements
- the same documentation explicitly says the API can return **wide format** output
- the local CSV has one row per site-hour and multiple pollutant columns, exactly the kind of structure expected from a wide-format transformation
- the borough Camden LAQN dataset page explicitly states that borough LAQN data are downloaded from the London Air API and filtered

What could not be reconstructed:

- the exact original endpoint URL used
- whether the source was raw API JSON, API CSV, or a borough open-data mirror
- whether the local `top5` subset was selected by row count, completeness, convenience, or manual choice before export
- whether the local authority code values were preserved directly from the source or added in a later merge

## 11. Licence and Terms of Use

### Confirmed licence evidence

1. LondonAir API page tells users to agree to the Open Government Licence.
2. ERG API documentation says the API is subject to the Open Government Licence version 2 and provides an attribution example.
3. data.gov.uk LAQN borough datasets list the licence as Open Government Licence.
4. UK-AIR pages and data.gov.uk pages themselves are under Open Government Licence unless otherwise stated, but that applies to those pages, not automatically to every third-party dataset linked from them.

### Most relevant interpretation

The strongest direct licence evidence for the underlying monitoring data comes from the LondonAir / ERG API documentation and the borough open-data pages built from that API.

## 12. Raw Data Redistribution

Assessment: not safe to treat the current local CSV as confirmed redistributable raw data.

Reasoning:

- the underlying source data are very likely open-licensed
- but the exact route by which this specific local CSV was assembled is not documented
- the file is not a provider-original file with provider metadata preserved
- the project currently cannot show the exact source URL, exact extraction method, or exact transformation chain

Therefore the safest answer for this exact local file is:

- do **not** include this local CSV in a public GitHub repository yet

## 13. Derived Data Redistribution

Assessment: probably permissible if rebuilt from documented LondonAir / ERG API data under OGL and properly attributed, but not yet fully documented for this local CSV.

Reasoning:

- OGL explicitly permits copying, publishing, distributing, adapting, and commercial/non-commercial reuse, subject to attribution
- that would generally support publication of a filtered or transformed dataset if the underlying information is indeed covered by OGL and no excluded third-party rights apply

But for this project:

- the current local CSV should still be treated cautiously because the exact derivation path is undocumented

## 14. Attribution Requirements

Yes, attribution is required if the data are reused under the Open Government Licence.

Two relevant attribution forms were found:

1. ERG API documentation example:

- information obtained from ERG, using data from the London Air Quality Network, licensed under the Open Government Licence

2. OGL default fallback:

- “Contains public sector information licensed under the Open Government Licence v3.0.”

For this project, the more specific attribution is preferable if the dataset is rebuilt from LondonAir / ERG.

## 15. Risks and Uncertainties

- no local script proves exactly how the CSV was produced
- no local source URL is preserved
- no provider-original metadata file accompanies the CSV
- it is unclear whether any borough mirror export was involved before local reshaping
- OGL version evidence differs slightly across sources:
  - ERG API documentation references OGL v2
  - data.gov.uk pages reference OGL v3
- there may be historical institutional changes between ERG at King’s College London and ERG at Imperial College London

These uncertainties do not undermine the likely LondonAir attribution, but they do justify a cautious publication stance.

## 16. Recommended Repository Approach

Recommended classification: **3. data should not be included, but download instructions can be provided**

Why this is the safest option:

- provenance is highly likely, but not fully reconstructed
- licensing is likely open, but the exact local file is not a documented provider-original artifact
- the repository can safely publish code, documentation, derived metrics, and reproducible rebuild instructions without shipping the local CSV itself

If the project is later updated with a documented rebuild script from LondonAir / ERG API endpoints, the team can reconsider whether a transformed dataset should be included.

## 17. Recommended Attribution Text

Recommended attribution for future documented reuse:

> This project uses air-quality information obtained from the Environmental Research Group (ERG), Imperial College London, using data from the London Air Quality Network (LondonAir). Source information is licensed under the Open Government Licence. This project contains local transformations and filtering applied for analysis.

If a shorter fallback is needed:

> Contains public sector information licensed under the Open Government Licence v3.0.

## 18. Changes Made to Repository Documentation

This investigation led to the following documentation changes in the clean repository candidate:

- `README.md`
- `data/README.md`
- `LICENSE_NOTICE.md`
- `PUBLICATION_CLEANUP_REPORT.md`
- added this report: `reports/dataset-provenance-investigation.md`

## 19. Remaining Questions

- what exact LondonAir / ERG endpoint or download produced the initial local extract?
- was the subset created directly from the API or through borough mirror datasets?
- does the source provider publish an explicit policy for redistribution of transformed extracts separate from the generic OGL statement?
- what exact rule was used to define “top5_sites”?

## 20. Final Confidence Assessment

- original provider of the underlying monitoring data: **probable**
- original dataset/API family: **probable**
- route by which the local CSV was created: **possible to probable**
- pollutant units: **confirmed at provider display/documentation level**
- licensing of the likely source data: **probable to confirmed**
- right to redistribute this exact local CSV unchanged: **uncertain**
- safe public repository approach: **confirmed**

Overall confidence: **probable** that the dataset is derived from LondonAir / ERG LAQN data under OGL terms, but **not confirmed** for this exact local CSV artifact because the acquisition and transformation chain is incomplete.
