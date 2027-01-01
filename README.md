# fox-fm
Fox FM

### RUN

```bash
python -m fox_ears.main
```

### ENVIRONMENT

```bash
conda create -n fox_fm python=3.14.4

pip install:
    openwakeword==0.4.0
    sounddevice==0.5.5
    numpy==2.4.4
    pip-tools==7.7.0

conda install -c conda-forge portaudio=19.7.0
```

### ENV VAR EXPORT SCRIPT

##### for windows

to export required env vars:

run_before_running_application_on_windows.txt

to verify:

check_if_before_script_worked.txt

##### for linux

run the

env-fw-cuda.sh

script
WARNING: this is not tested yet