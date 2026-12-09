# ROS 2 Jazzy – Python Testing Package

## Overview

This repository contains a ROS 2 Jazzy Python package developed for learning and practicing ROS 2 testing concepts.

The package demonstrates Python nodes, ROS 2 communication, action servers, and automated testing.

## Environment

- **Operating System:** Ubuntu 24.04 LTS
- **ROS 2 Distribution:** Jazzy
- **Programming Language:** Python
- **Build System:** Colcon
- **Testing Frameworks:** Pytest and ROS 2 launch_testing

## Package Structure

```text
tf2_learning_py/
├── launch/
├── resource/
├── test/
├── tf2_learning_py/
├── .gitignore
├── package.xml
├── pytest.ini
├── setup.cfg
└── setup.py
```

## Installation

Source ROS 2 Jazzy:

```bash
source /opt/ros/jazzy/setup.bash
```

Clone the repository:

```bash
cd ~/ros2_learning_ws/src
git clone https://github.com/ShivNandhan1215/tf2_learning_py.git
```

Install dependencies:

```bash
cd ~/ros2_learning_ws
rosdep install --from-paths src --ignore-src -r -y
```

## Build

```bash
cd ~/ros2_learning_ws
colcon build --packages-select tf2_learning_py
```

Source the workspace:

```bash
source install/setup.bash
```

## Run Tests

Run package tests:

```bash
colcon test --packages-select tf2_learning_py
```

View detailed test results:

```bash
colcon test-result --verbose
```

## Learning Objectives

- ROS 2 Python package development
- ROS 2 nodes and communication
- Action server implementation
- Pytest-based testing
- Launch testing and integration testing
- Code quality checks

## Author

**Shivnandhan**

GitHub: [ShivNandhan1215](https://github.com/ShivNandhan1215)

## License

License information has not yet been added.
