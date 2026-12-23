# syntax=docker/dockerfile:1
FROM osrf/ros:lyrical-desktop

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl gdb git nano openbox sudo xterm \
    novnc websockify tigervnc-standalone-server tigervnc-common

# A normal user who can run sudo, as the lessons expect
RUN id ubuntu >/dev/null 2>&1 || useradd -m -u 1000 -s /bin/bash ubuntu
RUN echo 'ubuntu ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/ubuntu \
  && chmod 440 /etc/sudoers.d/ubuntu

# Load ROS 2, and your workspace once it is built, in every terminal
RUN cat >> /home/ubuntu/.bashrc <<'EOF'
source /opt/ros/lyrical/setup.bash
[ -f ~/ros2_ws/install/setup.bash ] && source ~/ros2_ws/install/setup.bash
EOF

# Open the desktop straight from the forwarded port
RUN echo '<meta http-equiv="refresh" content="0;url=vnc.html?autoconnect=true&resize=remote">' \
  > /usr/share/novnc/index.html

# Runs once: put the workspace inside the repository, so it shows in the
# editor's file list and can be saved with git
COPY --chmod=755 <<'EOF' /usr/local/bin/course-setup
#!/bin/bash
set -e
ws="$PWD/ros2_ws"
# Codespaces made before this change keep the workspace they already have
if [ -n "$(ls -A /workspaces/ros2_ws/src 2>/dev/null)" ]; then ws=/workspaces/ros2_ws; fi
mkdir -p "$ws/src"
[ -f "$ws/.gitignore" ] || printf 'build/\ninstall/\nlog/\n' > "$ws/.gitignore"
ln -sfn "$ws" ~/ros2_ws
sudo apt-get update || true
rosdep update || true
EOF

# Runs at every start: a small desktop, viewed in a browser tab on port 6080
COPY --chmod=755 <<'EOF' /usr/local/bin/course-desktop
#!/bin/bash
pgrep -x Xtigervnc >/dev/null || rm -f /tmp/.X1-lock /tmp/.X11-unix/X1
start() { setsid nohup "$@" >>/tmp/course-desktop.log 2>&1 </dev/null & }
pgrep -x Xtigervnc >/dev/null || start Xtigervnc :1 -geometry 1280x800 -depth 24 -localhost -SecurityTypes None
for _ in $(seq 50); do [ -S /tmp/.X11-unix/X1 ] && break; sleep 0.1; done
pgrep -x openbox >/dev/null || DISPLAY=:1 start openbox
pgrep -f 'websockify.*6080' >/dev/null || start websockify --web /usr/share/novnc 6080 localhost:5901
sleep 1
EOF
