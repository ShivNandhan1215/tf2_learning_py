"""Setup configuration for the tf2_learning_py package."""

import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'tf2_learning_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
        (
            os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shivnandhan',
    maintainer_email='shivnandhan@todo.todo',
    description='ROS 2 TF2 learning and testing package',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'broadcaster = tf2_learning_py.broadcaster:main',
            'listener = tf2_learning_py.listener:main',
            'test_publisher = tf2_learning_py.test_publisher:main',
            'test_subscriber = tf2_learning_py.test_subscriber:main',
            'test_service_server = tf2_learning_py.test_service_server:main',
            'test_action_server = tf2_learning_py.test_action_server:main',
            'test_parameter_node = tf2_learning_py.test_parameter_node:main',
        ],
    },
)
