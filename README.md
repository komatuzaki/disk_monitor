# disk_monitor

Ubuntu 24.04 / ROS 2 Jazzy で動作する、ルートディレクトリ (`/`) のディスク使用率を監視してトピック配信するパッケージです。

## 動作環境
- Ubuntu 24.04 LTS
- ROS 2 Jazzy Jalisco

## ビルド方法
```bash
cd ~/ros2_ws
colcon build --packages-select disk_monitor
source ~/ros2_ws/install/setup.bash
```

## 使い方

### ノードの起動
```bash
ros2 run disk_monitor disk_usage_publisher
```
1秒ごとにディスク使用率（`%`）をログ出力し、トピック `/disk_usage` に配信します。終了するときは `Ctrl + C` を押します。

### トピックの確認（別ターミナル）
```bash
source ~/ros2_ws/install/setup.bash
ros2 topic echo /disk_usage
```

## ライセンス
BSD-3-Clause
