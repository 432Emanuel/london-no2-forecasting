# Data Directory

Expected filename:

- `london_air_quality_2010_2023_top5_sites.csv`

Required columns:

- `datetime`
- `SiteName`
- `no2_level`

Expected monitoring sites:

- `Camden - Bloomsbury`
- `Ealing - Hanger Lane Gyratory`
- `Kensington and Chelsea - North Ken`
- `Richmond Upon Thames - Barnes Wetlands`
- `Westminster - Marylebone Road`

Most likely provenance:

- London Air Quality Network data published through LondonAir
- API operated by the Environmental Research Group (ERG)

Current status:

- the underlying source is very likely LondonAir / ERG data
- Open Government Licence evidence was found for the source API and comparable borough-level LAQN datasets
- however, the exact extraction route for this local CSV has not been fully reconstructed

For that reason, the dataset itself is still **not included** in this repository candidate.

To run the notebooks locally, place the CSV in this `data/` directory or provide its local path manually when adapting the notebook setup. The file should only be placed locally by someone who already has lawful access to it.

The clean notebooks also support a local override through:

- `LONDON_NO2_DATA_PATH`

Verified provider-side units:

- `co_level`: `mg/m3`
- `no2_level`: `ug/m3`
- `o3_level`: `ug/m3`
- `pm10_level`: `ug/m3`
- `pm25_level`: `ug/m3`
- `so2_level`: `ug/m3`

Source and licensing details still require final manual verification before any public data redistribution.
