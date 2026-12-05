# blue_rectangle nodes

This small ROS2 package contains four nodes (Python):

- `blue_filter_node.py` — subscribes to `/camera/image_raw`, finds blue regions, and publishes a JSON list of rotated rectangles on `/blue_rectangles`.
- `largest_blue_node.py` — subscribes to `/blue_rectangles` and republishes the largest rectangle (by area) on `/largest_rectangle`.
- `coordinate_node.py` — subscribes to `/largest_rectangle`, tracks the rectangle angle, and publishes movement info (angle, delta, direction) on `/rectangle_movement`.
- `action_node.py` — subscribes to `/rectangle_movement` and sends the `direction:angle` string to a serial port using `serialwrite` (falls back to stdout if serial isn't available).

Topics and message format
- `/blue_rectangles` — `std_msgs/String`, payload is a JSON array of rect objects: `{cx, cy, w, h, angle, area}`
- `/largest_rectangle` — `std_msgs/String`, payload is a JSON object with the chosen rectangle
- `/rectangle_movement` — `std_msgs/String`, payload is JSON: `{angle, delta, direction}`

Running
1. Source your ROS2 workspace (e.g. `source /opt/ros/foxy/setup.bash` or your distro).
2. Install Python deps if needed (see `requirements.txt`).
3. Run nodes with `ros2 run` by making this a proper ROS2 package or run the Python files directly with ROS2 Python environment active.

Serial notes
- `action_node.py` uses parameters `serial_port` (default `/dev/ttyUSB0`) and `baudrate` (default `115200`).
