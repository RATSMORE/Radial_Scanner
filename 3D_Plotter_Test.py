"""
This script uses the matplotlib library to produce a 3D scatterplot of various points

A series of cylindrical coordinates representing dummy scan data will be produced, and then converted into cartesian for plotting
The desired outcome is a point cloud

"""

import matplotlib.pyplot as plt
import numpy as np

angle_resolution = 50 # how many different angles we scan at in a singel rotation
height_resolution = 5 # how many different height position layers
max_height = 10

angles = np.linspace(0, 360, angle_resolution,endpoint=False)
heights = np.linspace(0,max_height,height_resolution)

r_default = 1 # constant r radius should produce a ring

plt.figure(figsize=(4, 4))
plt.subplots_adjust(left=0.06)
ax = plt.axes(projection='3d')




for height_val in heights: # produce a 2d slice scan for each elevation
    points = np.zeros((3,angle_resolution)) # create/reset a 3 column by angle resolution row array
    points[0] = r_default
    points[1] = angles
    points[2] = height_val

    points_cart = np.zeros((3, angle_resolution)) # convert to cartesian coordinates
    points_cart[0] = points[0] * np.cos(np.deg2rad(points[1]))
    points_cart[1] = points[0] * np.sin(np.deg2rad(points[1]))
    points_cart[2] = points[2]
    ax.scatter(points_cart[0], points_cart[1], points_cart[2], c='b', marker='o')



plt.savefig("Scan.png",)
plt.show()