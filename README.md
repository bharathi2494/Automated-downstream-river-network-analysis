# Automated Downstream River Network Analysis Using Python

## Project Overview

This project focuses on automating downstream river network analysis using Python and geospatial libraries. The script traces downstream river networks by connecting river segments using `HydroRIVERS` IDs and `NextDown` IDs.

It calculates the downstream river distance based on a user-defined distance and generates output geospatial data for further analysis and visualization in QGIS.

## Project Objectives

- Read and process river network shapefiles.
- Connect river segments using HydroRIVERS ID and NextDown ID.
- Build a downstream river network using NetworkX.
- Trace downstream river segments from a selected river ID.
- Calculate the cumulative downstream distance.
- Extract river geometries based on a specified distance.
- Generate output shapefiles for spatial analysis.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| GeoPandas | Reading and processing geospatial datasets |
| NetworkX | Connecting river segments and tracing downstream networks |
| Pandas | Data manipulation and analysis |
| Shapely | Geometric operations and distance calculations |
| QGIS | Visualizing and validating spatial outputs |

## Project Workflow

1. **Read Input Data:** Load the river network shapefile using GeoPandas.
2. **Process River Attributes:** Extract river IDs and downstream IDs.
3. **Build Network:** Use NetworkX to establish connections between river segments based on HydroRIVERS ID and NextDown ID.
4. **Trace Downstream Network:** Identify and connect downstream river segments from the selected starting river ID.
5. **Calculate Distance:** Calculate the cumulative distance along the downstream river network.
6. **Extract Geometry:** Select river geometries within the specified downstream distance.
7. **Generate Output:** Export the processed river network as a new shapefile for visualization in QGIS.

## Input Data

The project uses river network data in Shapefile format.

Required shapefile components include:

- `.shp` – Stores river geometries.
- `.shx` – Stores geometry index information.
- `.dbf` – Stores attribute information.
- `.prj` – Stores coordinate reference system information.
- `.cpg` – Stores character encoding information.

The input dataset should contain the river ID and downstream ID attributes required to establish network connections.

## Python Libraries

Install the required libraries using:

```bash
pip install geopandas networkx pandas shapely
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/bharathi2494/Automated-downstream-river-network-analysis.git
```

### 2. Navigate to the Project Folder

```bash
cd Automated-downstream-river-network-analysis
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install geopandas networkx pandas shapely
```

### 5. Run the Python Script

```bash
python trace_dist.py
```

## Output

The script generates processed downstream river network data based on the selected starting river ID and specified distance.

The generated output can be opened and visualized in QGIS for further spatial analysis and validation.

## Applications

- Downstream river network tracing.
- River connectivity analysis.
- Hydrological network analysis.
- Geospatial data processing.
- Distance-based river network extraction.

## Author

**Bharathi**
