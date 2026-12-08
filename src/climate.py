

import pandas as pd

from src.s3_storage import read_climate_data_from_s3


def load_co2_data():
    df = read_climate_data_from_s3()

    df = df[df["indicator"] == "co2"].copy()

    df = df[["month", "value"]].copy()

    df.rename(
        columns={"value": "co2_ppm"},
        inplace=True
    )

    return df


def load_temperature_data():
    df = read_climate_data_from_s3()

    df = df[df["indicator"] == "temp"].copy()

    df = df[["month", "value"]].copy()

    df.rename(
        columns={"value": "temperature"},
        inplace=True
    )

    return df


def get_climate_data():
    co2 = load_co2_data()
    temperature = load_temperature_data()

    combined = pd.merge(
        co2,
        temperature,
        on="month",
        how="inner"
    )

    return combined


def get_climate_statistics():
    df = get_climate_data()

    return {
        "records_analyzed": int(len(df)),
        "average_co2_ppm": round(float(df["co2_ppm"].mean()), 2),
        "average_temperature": round(float(df["temperature"].mean()), 2),
        "minimum_temperature": round(float(df["temperature"].min()), 2),
        "maximum_temperature": round(float(df["temperature"].max()), 2)
    }
