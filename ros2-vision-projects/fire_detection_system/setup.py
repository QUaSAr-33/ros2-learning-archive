from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'fire_detection_system'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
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
            'webcam_node = fire_detection_system.webcam_node:main',
            'fire_detection_node = fire_detection_system.fire_detection_node:main',
            'decision_node = fire_detection_system.decision_node:main',
            'arduino_serial_node = fire_detection_system.arduino_serial_node:main',
            'visualization_node = fire_detection_system.visualization_node:main',
        ],
    },
)
