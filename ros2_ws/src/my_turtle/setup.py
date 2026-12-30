from setuptools import find_packages, setup

package_name = 'my_turtle'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/demo_launch.py']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='raycodeit',
    maintainer_email='372819845+raycodeit@users.noreply.github.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'circle = my_turtle.circle:main',
            'wall_guard = my_turtle.wall_guard:main',
            'pen_client = my_turtle.pen_client:main',
            'reset_counter = my_turtle.reset_counter:main',
            'drive_server = my_turtle.drive_server:main',
            'drive_box_client = my_turtle.drive_box_client:main', 
            'qos_listener = my_turtle.qos_listener:main',
            'starvation = my_turtle.starvation:main',
            'frame_publisher = my_turtle.frame_publisher:main',
        ],
    },
)
