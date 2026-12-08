from setuptools import find_packages, setup
import os
import sys
from glob import glob

package_name = 'gesture_servo'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
data_files=[
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    (os.path.join('share', package_name, 'launch'), ['launch/gesture_servo_launch.py']),  # add this line
],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shah-azlan',
    maintainer_email='axlan.shah33@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera=gesture_servo.camera_node:main',
            'node1=gesture_servo.red_filter_node:main',
            'node2=gesture_servo.centroid_node:main',
            'node3=gesture_servo.action_node:main',
        ],
    },
)
