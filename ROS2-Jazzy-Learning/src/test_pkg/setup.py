from setuptools import find_packages, setup

package_name = 'test_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/talker_listener_launch.py']),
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
            'minimal_publisher = test_pkg.minimal_publisher:main',
            'minimal_subscriber = test_pkg.minimal_subscriber:main',
        ],
    },
)
