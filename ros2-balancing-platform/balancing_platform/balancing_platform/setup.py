import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'balancing_platform'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shah-azlan',
    maintainer_email='axlan.shah33@gmail.com',
    description='Vision-based balancing platform ROS2 pipeline.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'camera = balancing_platform.camera:main',
            'image = balancing_platform.image:main',
            'position = balancing_platform.position:main',
            'controller = balancing_platform.controller:main',
            'serial = balancing_platform.serial:main',
        ],
    },
)
