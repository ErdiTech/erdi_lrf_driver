from glob import glob

from setuptools import find_packages, setup

package_name = 'erdi_lrf_driver'

setup(
    name=package_name,
    version='0.3.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    # The ERDI serial codec is vendored (erdi_lrf_driver/_erdi_lrf, mirrored
    # from erdi-lrf by tools/sync_codec.py), so the only runtime dependency is
    # pyserial (rosdep key: python3-serial).
    install_requires=['setuptools', 'pyserial'],
    zip_safe=True,
    maintainer='ERDI Technology',
    maintainer_email='tommy@erdimail.com',
    description='ROS 2 driver for ERDI UART laser rangefinder modules.',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'erdi_lrf_node = erdi_lrf_driver.erdi_lrf_node:main',
            # alias kept for users of the former ErdiTech/erdi-lrf-drivers package
            'range_node = erdi_lrf_driver.erdi_lrf_node:main',
        ],
    },
)
