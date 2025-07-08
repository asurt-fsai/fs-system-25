import numpy as np
import matplotlib.pyplot as plt
from src.full_pipeline.full_pipeline import PathPlanner
#from src.utils.math_utils import angleFrom2dVector, unit2dVectorFromAngle, rotate
from src.utils.cone_types import ConeTypes
from src.full_pipeline.full_pipeline import ParametersState


# Inputs needed
cones_left = np.array((1,2))










for i, c in enumerate(ConeTypes):
    print(c, f"= {i}")

cones_by_type = [np.zeros((0, 2)) for _ in range(5)]
cones_by_type[ConeTypes.left] = cones_left
cones_by_type[ConeTypes.right] = cones_right
cones_by_type[ConeTypes.UNKNOWN] = cones_unknown

my_params = ParametersState
pathPlanner = PathPlanner(my_params)

path = pathPlanner.calculatePathInGlobalFrame(
    cones=cones_by_type,
    vehiclePosition=car_position,
    vehicleDirection=car_direction_angle,
)

path