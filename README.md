# disk_monitor

Ubuntu 24.04 / ROS 2 Jazzy で動作する、ルートディレクトリ (`/`) のディスク使用率を監視してトピック配信するパッケージです。

## 動作環境
* Ubuntu 24.04 LTS
* ROS 2 Jazzy Jalisco

## ノードとトピック

### `disk_usage_publisher`
1 秒ごとにルートディレクトリ (`/`) のディスク使用率 (%) を取得し、ログ出力およびトピック配信を行います。

| 種別 | トピック名 | メッセージ型 | 内容 |
| :--- | :--- | :--- | :--- |
| Publish | `/disk_usage` | `std_msgs/msg/Float32` | ディスク使用率 (%) |

## ビルド方法

```bash
$ cd ~/ros2_ws
$ colcon build --packages-select disk_monitor
$ source ~/ros2_ws/install/setup.bash
```

## 使い方

### ノードの起動

```bash
$ ros2 run disk_monitor disk_usage_publisher
```

終了するときは `Ctrl + C` を押します。

### トピックの確認（別ターミナル）

```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /disk_usage
```

## ライセンス
* このソフトウェアパッケージは、3 条項 BSD ライセンスの下、再頒布および使用が許可されます。
* © 2026 komatuzaki
