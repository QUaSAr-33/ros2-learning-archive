import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'vision_basics'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shah-azlan',
    maintainer_email='axlan.shah33@gmail.com',
    description='Vision basics image viewer pipeline.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'camera_node = vision_basics.camera_node:main',
            'image_viewer = vision_basics.image_viewer:main',
        ],
    },
)
