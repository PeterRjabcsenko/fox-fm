_FW_LIBS="$(python -c 'import os, nvidia.cublas, nvidia.cudnn; print(os.path.dirname(nvidia.cublas.__path__[0]) + "/cublas/lib:" + os.path.dirname(nvidia.cudnn.__path__[0]) + "/cudnn/lib")' 2>/dev/null)"
if [ -n "$_FW_LIBS" ]; then
    export LD_LIBRARY_PATH="${_FW_LIBS}${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
unset _FW_LIBS