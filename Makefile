export CYCLONEDDS_HOME=D:\\sourcecode\\robotics\\cyclonedds\\install

sim:
	python sim_main.py --device cpu  --enable_cameras  --task  Isaac-PickPlace-Cylinder-G129-Dex1-Joint    --enable_dex1_dds --robot_type g129

.PHONY: sim