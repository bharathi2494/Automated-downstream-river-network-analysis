import geopandas as gpd
import networkx as nx
import pandas as pd
from shapely.geometry import Point, LineString
from shapely.ops import substring


def trace_downstream(latitude, longitude, distance_km):

    # 1. HYDRORIVERS FILE
    river_file = "hydroriver_south.shp"

    # 2. READ RIVER LAYER
    rivers = gpd.read_file(river_file)
    print("HydroRIVERS loaded")

    rivers["HYRIV_ID"] = rivers["HYRIV_ID"].astype(int)
    rivers["NEXT_DOWN"] = rivers["NEXT_DOWN"].astype(int)

    # 3. CONVERT TO METRES
    rivers = rivers.to_crs("EPSG:32643")

    # 4. CREATE INPUT POINT
    point = Point(longitude, latitude)  # Create a geographic point from the input longitude and latitude

    point = gpd.GeoSeries([point], crs="EPSG:4326")  # Convert the point to a GeoSeries and assign WGS84 coordinate system (EPSG:4326)

    point = point.to_crs("EPSG:32643").iloc[0]  # Convert the point to metres and get the actual point

    # 5. FIND NEAREST RIVER
    rivers["distance"] = rivers.geometry.distance(point) # Calculate the distance from the input point to each river segment

    nearest = rivers.loc[rivers["distance"].idxmin()]

    print("Nearest river found")

    # 6. GET RIVER ID
    start_river_id = int(nearest["HYRIV_ID"])

    print("Starting river:", start_river_id)

    # 7. FIND START POINT ON RIVER
    start_point = nearest.geometry.interpolate(
        nearest.geometry.project(point)
    )

    # 8. CREATE NETWORK
    network = nx.DiGraph()

    for index, row in rivers.iterrows():

        river_id = int(row["HYRIV_ID"])
        next_id = int(row["NEXT_DOWN"])

        if next_id != 0:

            network.add_edge(
                river_id,
                next_id
            )

    print("Network created")

    # 9. TRACE DOWNSTREAM
    distance = distance_km * 1000

    lines = []

    current_id = start_river_id

    first_river = True

    while distance > 0:

        river = rivers[rivers["HYRIV_ID"] == current_id].iloc[0]

        line = river.geometry
        length = line.length

        # First river
        if first_river:
            start = line.project(start_point)
            available = length - start

            if distance <= available:

                part = substring(line, start, start + distance)
                lines.append(part)
                distance = 0

            else:

                part = substring(line, start, length)
                lines.append(part)
                distance = distance - available
                first_river = False

        # Next rivers
        else:

            if distance <= length:
                part = substring(line, 0, distance)

                lines.append(part)
                distance = 0

            else:
                lines.append(line)
                distance = distance - length

        # Find downstream river
        next_river = list(network.successors(current_id))

        if len(next_river) == 0:
            print("No more downstream river")

            break

        current_id = next_river[0]
        print("Moving to river:", current_id)

    # 10. CREATE FINAL LINE
    coordinates = []

    for line in lines:
        coordinates.extend(list(line.coords))

    final_line = LineString(coordinates)

    # 11. GET END COORDINATES
    end_point = Point(final_line.coords[-1])

    end_point = gpd.GeoSeries([end_point], crs="EPSG:32643")

    end_point = end_point.to_crs("EPSG:4326").iloc[0]

    end_lat = end_point.y
    end_lon = end_point.x

    # 12. CREATE OUTPUT LAYER
    output = gpd.GeoDataFrame(
        {
            "input_lat": [latitude],
            "input_lon": [longitude],
            "distance_km": [distance_km],
            "end_lat": [end_lat],
            "end_lon": [end_lon]
        },
        geometry=[final_line],
        crs="EPSG:32643"
    )

    output = output.to_crs("EPSG:4326")

    output.to_file(
        "downstream_trace.gpkg",
        layer="trace",
        driver="GPKG"
    )

    # 13. CREATE EXCEL
    data = pd.DataFrame({
        "Input Latitude": [latitude],
        "Input Longitude": [longitude],
        "Distance (km)": [distance_km],
        "End Latitude": [end_lat],
        "End Longitude": [end_lon]
    })

    data.to_excel("downstream_trace.xlsx", index=False)

    print("Finished!")
    return output

trace_downstream(19.451471, 81.869042, 6)