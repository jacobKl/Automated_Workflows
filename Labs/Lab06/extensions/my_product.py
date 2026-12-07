import numpy as np
from eo_processing.products import ProductResult, normalized_difference


class NDTI:
    name = "ndti"
    version = "0.1.0"
    required_bands = ("red", "green", "swir16")
    output_roles = ("index", "water")
    primary_role = "index"
    nominal_range = (-1.0, 1.0)
    default_parameters = {"epsilon": 0.000001, "water_threshold": 0.0}

    def calculate(self, bands, valid, parameters, pixel_area_m2):
        index = normalized_difference(bands["red"], bands["green"], parameters["epsilon"])
        index = index.copy()
        index[~valid] = np.nan

        mndwi = normalized_difference(bands["green"], bands["swir16"], parameters["epsilon"])
        mndwi = mndwi.copy()
        mndwi[~valid] = np.nan

        observed = np.isfinite(index) & np.isfinite(mndwi)
        water = np.full(index.shape, np.nan, dtype="float32")
        water[observed] = (mndwi[observed] > parameters["water_threshold"]).astype("float32")
        water_mask = water == 1

        mean_ndti = float(np.mean(index[water_mask])) if np.any(water_mask) else None

        return ProductResult(
            {"index": index.astype("float32"), "water": water},
            {
                "mean_ndti": mean_ndti,
                "water_pixels": int(np.count_nonzero(water_mask)),
                "candidate_water_area_m2": float(np.count_nonzero(water_mask) * pixel_area_m2),
                "observed_area_m2": float(observed.sum() * pixel_area_m2),
                "water_threshold": float(parameters["water_threshold"]),
            },
        )


PRODUCT = NDTI()
