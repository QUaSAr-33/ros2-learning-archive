import os
import sys
from glob import glob
from setuptools import find_packages, setup

package_name = 'blue_rectangle'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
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
            'camera_node = blue_rectangle.camera_node:main',
            'blue_filter_node = blue_rectangle.blue_filter_node:main',
            'largest_blue_node = blue_rectangle.largest_blue_node:main',
            'coordinate_node = blue_rectangle.coordinate_node:main',
            'action_node = blue_rectangle.action_node:main',
        ],
    },
)
