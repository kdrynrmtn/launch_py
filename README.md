# Iki Kaplumbaga Launch

Iki turtlesim simulasyonu `kt1` ve `kt2` namespace'lerinde baslatilir. Hizlar `hiz1` ve `hiz2` argumanlariyla ayarlanir. Parametreler `config/params.yaml` dosyasindan okunur.

## Calistirma

Paketi ROS 2 workspace icindeki `src` klasorune kopyalayin:

```bash
cd ~/ros2_ws/src
git clone https://github.com/KULLANICI_ADI/launch_py.git
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.0 hiz2:=0.5
```

## rqt_graph

```bash
rqt_graph
```

## Parametre kontrolu

```bash
ros2 param get /kt1/daire_param linear_x
ros2 param get /kt2/daire_param linear_x
```

## GitHub'a yukleme

GitHub'da `launch_py` adinda Public bir depo olusturun. Bu klasordeki dosyalari ZIP'ten cikartin ve depo ana dizinine yukleyin. ZIP dosyasini tek dosya olarak yuklemeyin; GitHub ZIP'i otomatik olarak proje dosyalarina acmaz.
