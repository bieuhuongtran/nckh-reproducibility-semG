import keras.utils

_original_multi_gpu_model = keras.utils.multi_gpu_model

def single_device_compat(model, *args, **kwargs):
    print("[R02_COMPAT_SHIM] multi_gpu_model -> original single-device model")
    return model

keras.utils.multi_gpu_model = single_device_compat
